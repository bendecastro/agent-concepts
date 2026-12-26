#!/usr/bin/env python3
"""Lint the agents workspace for mechanical drift.

Checks are intentionally conservative: this script catches objective problems
(missing files, broken links, stale index entries, dangling deploy symlinks) and
leaves judgment calls to the agent/user.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path

import body_freshness
import host_paths
import install_packs
import kernel_package
import pi_package
import plugin_manifests
import release_check
import public_skills
import relationships


ROOT = Path(__file__).resolve().parents[1]
REQUIRED_ROOT_FILES = ["AGENTS.md", "index.md", ".bc-agent/log.md", "README.md", "docs/guides/bootstrap.md", "docs/guides/harnesses.md"]

# CONCEPT.md frontmatter. The test rule used to be honor-system prose spread
# across 43 files in ~10 phrasings, so "what is untested" could not be answered
# without reading all of them. These four keys are the single home for that
# state; index.md and the --status board read from here.
STATUS_KEYS = {
    "test_kind": {"pressure", "accuracy", "none"},
    "test_status": {"pass", "partial", "fail", "not-run"},
}
DATE_OR = re.compile(r"^(\d{4}-\d{2}-\d{2})$")
KNOWN_DEPLOY_DIRS = [
    Path.home() / ".agents" / "skills",
    Path.home() / ".claude" / "skills",
    Path.home() / ".pi" / "agent" / "skills",
]
PRIVATE_CONCEPTS = Path(os.environ.get("XDG_CONFIG_HOME") or Path.home() / ".config") / "agent-concepts" / "concepts"


def link_checkout(link: Path) -> Path | None:
    """The checkout a deploy link deploys from, or None for private-concept and other links.

    The deploy folder may sit behind a symlink and relative targets are written from its real
    path, so resolve the parent; the checkout is then resolved too, so a link through another
    path to a checkout (as the deploy script's `is_own_link` accepts) counts as that checkout.
    """
    target = Path(os.path.normpath(link.parent.resolve() / os.readlink(link)))
    if target.name != "body" or target.parent.parent.name != "concepts":
        return None
    if target.parent.parent.resolve() == PRIVATE_CONCEPTS.resolve():
        return None
    return target.parent.parent.parent.resolve()


def other_checkout(link: Path) -> Path | None:
    """The link's checkout when it is not the tree under test (an offloaded gate, a worktree)."""
    checkout = link_checkout(link)
    return checkout if checkout is not None and checkout != ROOT.resolve() else None


@dataclass
class Issue:
    severity: str
    message: str


def rel(path: Path) -> str:
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return path.read_text(errors="replace")


def strip_fenced_code(text: str) -> str:
    return re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)


def strip_inline_code(text: str) -> str:
    return re.sub(r"`[^`]*`", "", text)


def markdown_links(text: str) -> list[str]:
    # Strip inline code only outside link brackets, so [`path`](path) is still checked.
    text = re.sub(r"\[[^\]]*\]|`[^`]*`", lambda m: m.group(0) if m.group(0).startswith("[") else "", strip_fenced_code(text))
    return re.findall(r"\[[^\]]+\]\(([^)]+)\)", text)


def link_target_exists(base: Path, link: str) -> bool:
    if re.match(r"^[a-z]+://", link) or link.startswith("mailto:"):
        return True
    target = link.split("#", 1)[0]
    if not target:
        return True
    return (base / target).resolve().exists()


def concept_names_from_index(index: str) -> set[str]:
    names: set[str] = set()
    in_concepts = False
    for line in index.splitlines():
        if line.startswith("## "):
            in_concepts = line.strip().lower() == "## concepts"
            continue
        if in_concepts:
            m = re.search(r"\]\(concepts/([^/]+)/CONCEPT\.md\)", line)
            if m:
                names.add(m.group(1))
    return names


def raw_entries_from_index(index: str) -> set[str]:
    entries: set[str] = set()
    in_raw = False
    for line in index.splitlines():
        if line.startswith("## "):
            in_raw = line.strip().lower() in {"## raw", "## research"}
            continue
        if in_raw:
            m = re.search(r"\]\(docs/research/raw/([^)]+)\)", line)
            if m:
                entries.add(m.group(1).rstrip("/"))
    return entries


def parse_frontmatter(text: str) -> dict[str, str] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    fields: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ":" not in line or line.lstrip().startswith("#"):
            continue
        key, _, value = line.partition(":")
        fields[key.strip()] = value.split("#", 1)[0].strip()
    return fields


def concept_status(name: str) -> dict[str, str] | None:
    concept = ROOT / "concepts" / name / "CONCEPT.md"
    return parse_frontmatter(read(concept)) if concept.is_file() else None


def lint_root(issues: list[Issue]) -> None:
    for name in REQUIRED_ROOT_FILES:
        if not (ROOT / name).is_file():
            issues.append(Issue("ERROR", f"missing root file: {name}"))
    if (ROOT / "build").exists():
        issues.append(Issue("WARN", "build/ exists; AGENTS.md says not to create it until derived outputs are needed"))


def workspace_markdown() -> list[Path]:
    """Markdown files under ROOT, minus anything git ignores (local clutter such as handoff notes).
    Outside a git checkout every file is scanned."""
    files = sorted(ROOT.rglob("*.md"))
    try:
        ignored = subprocess.run(["git", "-C", str(ROOT), "check-ignore", "--stdin", "-z"],
                                 input="\0".join(str(f.relative_to(ROOT)) for f in files).encode(),
                                 capture_output=True)
    except FileNotFoundError:
        return files
    if ignored.returncode not in (0, 1):  # 128: not a git checkout
        return files
    skip = {ROOT / name for name in ignored.stdout.decode().split("\0") if name}
    return [f for f in files if f not in skip]


DATED = re.compile(r"\d{4}-\d{2}-\d{2}")


def historical_record(md: Path) -> bool:
    """A file whose paths and links were true when written and are never rewritten."""
    parts = md.relative_to(ROOT).parts
    # Raw sources are immutable; log.md is the append-only journal.
    if "raw" in parts or md.name == "log.md":
        return True
    # Finished and dropped work items.
    if parts[:2] in {("work", "3-done"), ("work", "4-dropped")}:
        return True
    # Dated research: captured evidence quotes other trees; dated studies cite the tree of their day.
    if parts[:2] == ("docs", "research") and ("evidence" in parts[2:-1] or DATED.match(parts[2] if len(parts) > 3 else "")):
        return True
    # Recorded test results in a concept's tests/ folder (results-<date>.md, results/, pressure-results-<date>.md).
    if parts[0] == "concepts" and len(parts) > 3 and parts[2] == "tests" and any("results" in p for p in parts[3:]):
        return True
    return False


OPEN_WORK_FOLDERS = {("work", folder) for folder in ("1-planned", "1-shelved", "1-drafts", "1-ready", "2-active")}


def split_outcome_section(text: str) -> tuple[str, str]:
    """(text outside ## Outcome, text of ## Outcome up to the next ## heading)."""
    rest, outcome, in_outcome = [], [], False
    for line in text.splitlines(keepends=True):
        if line.startswith("## "):
            in_outcome = line.strip() == "## Outcome"
        (outcome if in_outcome else rest).append(line)
    return "".join(rest), "".join(outcome)


def lint_links(issues: list[Issue]) -> None:
    # An open item's Outcome links are written for work/3-done/<YYYY-MM>/, where it will live once done.
    done_month = ROOT / "work" / "3-done" / date.today().strftime("%Y-%m")
    for md in workspace_markdown():
        if historical_record(md):
            continue
        text = read(md)
        outcome = ""
        if md.relative_to(ROOT).parts[:2] in OPEN_WORK_FOLDERS:
            text, outcome = split_outcome_section(text)
        for link in markdown_links(text):
            if not link_target_exists(md.parent, link):
                issues.append(Issue("ERROR", f"broken markdown link in {rel(md)}: {link}"))
        for link in markdown_links(outcome):
            if not (link_target_exists(md.parent, link) or link_target_exists(done_month, link)):
                issues.append(Issue("ERROR", f"broken markdown link in {rel(md)}: {link}"))


# Repo-relative references are routinely written as inline code rather than
# markdown links (provenance bullets, test steps). Those were invisible to
# lint_links, which only understands [text](target) — 74 of them silently broke
# during the 2026-08 extraction. Only prefixes that unambiguously mean
# "repo-relative path" are checked, so external paths like `~/.claude/skills`
# and bare filenames are left alone.
# Generic "docs/" is deliberately absent: concepts like bc-codebase-docs discuss
# docs/ trees in other repositories, so the prefix is not unambiguously
# repo-relative. These specific workspace subtrees are unambiguous.
INLINE_PATH_PREFIXES = ("concepts/", "scripts/", "policies/", "docs/guides/", "docs/examples/", "docs/research/raw/")
INLINE_CODE = re.compile(r"`([^`\n]+)`")
LINE_SUFFIX = re.compile(r":\d+(?:-\d+)?$")


def lint_inline_paths(issues: list[Issue]) -> None:
    for md in workspace_markdown():
        if historical_record(md):
            continue
        for match in INLINE_CODE.findall(read(md)):
            ref = match.strip().split()[0] if match.strip() else ""
            ref = ref.rstrip(".,;:)")
            if not ref.startswith(INLINE_PATH_PREFIXES):
                continue
            if "*" in ref or "<" in ref:  # globs and placeholders are not literal paths
                continue
            # `file:12` and `file:12-14` point at lines of a file; resolve the file.
            target = LINE_SUFFIX.sub("", ref.split("#")[0])
            if not (ROOT / target).exists():
                issues.append(Issue("ERROR", f"broken inline path in {rel(md)}: {ref}"))


# Installers copy each skill's body alone, so a link from one concept's body
# into another concept's folder breaks on install. Name the other skill instead.
RELATIVE_INLINE_PATH = re.compile(r"`(\.\.?/[^`\s]+)`")


def lint_cross_concept_links(issues: list[Issue], root: Path | None = None) -> None:
    root = root or ROOT
    concepts = (root / "concepts").resolve()
    for md in sorted((root / "concepts").glob("*/body/**/*.md")):
        owner = md.relative_to(root / "concepts").parts[0]
        text = read(md)
        refs = markdown_links(text) + RELATIVE_INLINE_PATH.findall(strip_fenced_code(text))
        for ref in refs:
            target = ref.split("#", 1)[0]
            if not target or re.match(r"^[a-z]+:", target) or target.startswith(("/", "~")):
                continue
            resolved = (md.parent / target).resolve()
            try:
                into = resolved.relative_to(concepts).parts
            except ValueError:
                continue
            if into and into[0] != owner:
                issues.append(Issue(
                    "ERROR",
                    f"cross-concept link in {md.relative_to(root)}: {ref} "
                    "(installers copy each skill alone; name the skill instead)",
                ))


# A user can install one skill without the kernel, and no install includes a checkout.
STANDALONE_ALLOW = re.compile(r"(?:<!--|#)\s*standalone-allow:\s*(?!-->)\S")
CHECKOUT_PATH = re.compile(r"""(?:\$AGENT_CONCEPTS|\$\{AGENT_CONCEPTS\}|<agent-concepts>)["']?/""")
OPTIONAL_CHECKOUT = re.compile(r"\$\{AGENT_CONCEPTS:\+[^}]*\}")


def lint_standalone_skills(issues: list[Issue], root: Path | None = None) -> None:
    """Flag public skill bodies that point at the kernel or need a repository checkout."""
    root = root or ROOT
    kernel = root / "concepts/agent-kernel/body/AGENT-KERNEL.md"
    sections = re.findall(r"^## (.+?)\s*$", read(kernel), re.M) if kernel.is_file() else []
    # ceiling: a section counts only straight after the word "kernel" on one line; add other word orders if they recur.
    pointer = re.compile("|".join(["agent-kernel", *(rf"\bkernel(?:['’]s)? {re.escape(s)}\b" for s in sections)]))
    for name in public_skills.public_skills(root):
        for path in sorted((root / "concepts" / name / "body").rglob("*")):
            if not path.is_file() or "__pycache__" in path.parts:
                continue
            text = read(path)
            relative = path.relative_to(root)
            prose = text
            if path.suffix == ".md":
                prose = re.sub(r"<!--.*?-->", lambda m: "\n" * m.group().count("\n"), text, flags=re.S)
            for number, (line, visible) in enumerate(zip(text.split("\n"), prose.split("\n")), 1):
                if STANDALONE_ALLOW.search(line):
                    continue
                where = f"{relative}:{number}"
                if match := pointer.search(visible):
                    issues.append(Issue("ERROR", f"{where}: points at the kernel ({match.group()!r}), which the user may "
                                                 "not have; write the rule out, or add <!-- standalone-allow: reason -->"))
                if CHECKOUT_PATH.search(OPTIONAL_CHECKOUT.sub("", line)):
                    issues.append(Issue("ERROR", f"{where}: needs a repository checkout; use <skill-dir> or the sibling "
                                                 "lookup, or add <!-- standalone-allow: reason -->"))


def lint_concepts(issues: list[Issue], index: str) -> None:
    concept_dirs = {p.name for p in (ROOT / "concepts").iterdir() if p.is_dir()} if (ROOT / "concepts").exists() else set()
    indexed = concept_names_from_index(index)

    for missing in sorted(concept_dirs - indexed):
        issues.append(Issue("ERROR", f"concept directory not listed in index.md: concepts/{missing}/"))
    for stale in sorted(indexed - concept_dirs):
        issues.append(Issue("ERROR", f"index.md lists missing concept: {stale}"))

    for name in sorted(concept_dirs):
        cdir = ROOT / "concepts" / name
        concept = cdir / "CONCEPT.md"
        body_dir = cdir / "body"
        tests = cdir / "tests"
        if not concept.is_file():
            issues.append(Issue("ERROR", f"{rel(cdir)} missing CONCEPT.md"))
            continue
        text = read(concept)
        if "## Provenance" not in text:
            issues.append(Issue("ERROR", f"{rel(concept)} missing ## Provenance"))
        if "## Tests" not in text:
            issues.append(Issue("WARN", f"{rel(concept)} missing ## Tests"))
        if not body_dir.is_dir() or not any(body_dir.glob("*.md")):
            issues.append(Issue("ERROR", f"{rel(cdir)} missing markdown body file"))
        if not tests.is_dir() or not any(tests.glob("*.md")):
            issues.append(Issue("WARN", f"{rel(cdir)} has no markdown tests"))


def lint_skill_documentation(issues: list[Issue]) -> None:
    readme = ROOT / "README.md"
    readme_text = strip_fenced_code(read(readme)) if readme.is_file() else ""
    skill_table = re.search(r"^### The skills, stage by stage[ \t]*\n(.*?)(?=^## |\Z)", readme_text, re.M | re.S)
    readme_links = {
        link.split("#", 1)[0].removeprefix("./")
        for row in (skill_table[1].splitlines() if skill_table else [])
        if re.match(r"^[ \t]*\|.*\|", row)
        for link in markdown_links(row)
    }

    workflows = ROOT / "docs/guides/workflows.md"
    workflows_text = strip_fenced_code(read(workflows)) if workflows.is_file() else ""
    workflow_heading_words = {
        word for heading in re.findall(r"^###[ \t]+(.+)$", workflows_text, re.M)
        for word in re.findall(r"[\w-]+", heading)
    }

    for name in public_skills.public_skills(ROOT):
        skill = f"concepts/{name}/body/SKILL.md"
        if skill not in readme_links:
            issues.append(Issue("ERROR", f"{name}: missing skill table row in README.md"))
        fields = parse_frontmatter(read(ROOT / skill)) or {}
        if fields.get("disable-model-invocation") == "true" and name not in workflow_heading_words:
            issues.append(Issue("ERROR", f"{name}: missing ### heading in docs/guides/workflows.md"))


def lint_status(issues: list[Issue]) -> None:
    concepts_dir = ROOT / "concepts"
    if not concepts_dir.exists():
        return
    # `deployed:` records the owner's deployment. A home with no concept deployed at all (a
    # stranger's fresh checkout, a CI runner) has nothing to compare it with, so the symlink check
    # applies only once this home has deployed at least one concept.
    concept_names = [p.name for p in concepts_dir.iterdir() if p.is_dir()]
    home_has_deploys = any((d / name).exists() for d in KNOWN_DEPLOY_DIRS for name in concept_names)
    # When every checkout link deploys from another checkout, a missing link says nothing about this tree.
    checkouts = {link_checkout(link) for d in KNOWN_DEPLOY_DIRS if d.exists() for link in d.iterdir() if link.is_symlink()}
    checkouts.discard(None)
    deploys_elsewhere = bool(checkouts) and ROOT.resolve() not in checkouts
    not_checked_here = []
    for cdir in sorted(p for p in concepts_dir.iterdir() if p.is_dir()):
        concept = cdir / "CONCEPT.md"
        if not concept.is_file():
            continue
        fields = parse_frontmatter(read(concept))
        if fields is None:
            issues.append(Issue("ERROR", f"{rel(concept)} has no status frontmatter"))
            continue
        for key, allowed in STATUS_KEYS.items():
            value = fields.get(key)
            if value is None:
                issues.append(Issue("ERROR", f"{rel(concept)} frontmatter missing {key}"))
            elif value not in allowed:
                issues.append(Issue("ERROR", f"{rel(concept)} {key}={value!r} not one of {sorted(allowed)}"))
        for key, sentinels in (("tested", ("never",)), ("deployed", ("no", "yes"))):
            value = fields.get(key)
            if value is None:
                issues.append(Issue("ERROR", f"{rel(concept)} frontmatter missing {key}"))
            elif value not in sentinels and not DATE_OR.match(value):
                allowed = " or ".join(repr(s) for s in sentinels)
                issues.append(Issue("ERROR", f"{rel(concept)} {key}={value!r} must be YYYY-MM-DD or {allowed}"))

        # The test rule, mechanically. Deploying something never run is exactly
        # the drift the rule exists to prevent, and prose could not surface it.
        deployed = fields.get("deployed", "no")
        test_status = fields.get("test_status", "not-run")
        if deployed != "no":
            if fields.get("tested") == "never" or test_status == "not-run":
                issues.append(Issue("ERROR", f"test rule: {cdir.name} is deployed ({deployed}) but never run"))
            elif test_status == "fail":
                issues.append(Issue("ERROR", f"test rule: {cdir.name} is deployed ({deployed}) with a failing test"))
        if test_status == "partial":
            issues.append(Issue("WARN", f"{cdir.name}: passes with a known gap (see its ## Tests section)"))

        # Disk is authoritative for deployment. deploy-local-skills.py globs every
        # */body/SKILL.md, so a concept ships whether or not its prose says so --
        # which is how 19 CONCEPT.md files came to claim "not deployed yet" while
        # live. Concepts without a body/SKILL.md (agent-kernel) deploy as harness
        # deltas instead and are not symlink-checkable.
        if home_has_deploys and (cdir / "body" / "SKILL.md").is_file():
            live = any((d / cdir.name).exists() for d in KNOWN_DEPLOY_DIRS)
            if live and deployed == "no":
                issues.append(Issue("ERROR", f"{cdir.name}: deployed:no but a deploy symlink is live"))
            elif not live and deployed != "no":
                if deploys_elsewhere:
                    not_checked_here.append(cdir.name)
                else:
                    issues.append(Issue("ERROR", f"{cdir.name}: deployed:{deployed} but no deploy symlink exists"))
    if not_checked_here:
        issues.append(Issue("WARN", f"deploy links not checked here: they deploy from another checkout, the tree "
                                    f"under test is {ROOT}: {', '.join(not_checked_here)}"))


RANK = {"fail": 0, "not-run": 1, "partial": 2, "pass": 3}
STATUS_DOC = ROOT / "docs" / "status.md"
GENERATED_HEADER = "<!-- GENERATED by `scripts/lint.py --write-status` — do not edit by hand. -->"


def all_status() -> list[tuple[str, dict[str, str]]]:
    concepts_dir = ROOT / "concepts"
    if not concepts_dir.exists():
        return []
    out = []
    for cdir in sorted(p for p in concepts_dir.iterdir() if p.is_dir()):
        if (cdir / "CONCEPT.md").is_file():
            out.append((cdir.name, concept_status(cdir.name) or {}))
    return out


def render_status_doc() -> str:
    entries = all_status()

    def link(name: str) -> str:
        return f"[{name}](../concepts/{name}/CONCEPT.md)"

    untested, gaps, undeployed, healthy = [], [], [], []
    for name, f in entries:
        deployed = f.get("deployed", "no")
        status = f.get("test_status", "")
        never_run = f.get("tested") == "never" or status == "not-run"
        if deployed != "no" and (never_run or status == "fail"):
            untested.append((name, f))
        elif status == "partial":
            gaps.append((name, f))
        elif deployed == "no":
            undeployed.append((name, f))
        else:
            healthy.append((name, f))

    lines = [
        GENERATED_HEADER,
        "",
        "# Status",
        "",
        f"{len(entries)} concepts. {len(untested)} need testing, {len(undeployed)} not deployed, "
        f"{len(gaps)} deployed with a known gap.",
        "",
        "Source of truth is the frontmatter in each `CONCEPT.md`. Regenerate this page with",
        "`python3 scripts/lint.py --write-status`; `python3 scripts/lint.py` fails if it is stale.",
        "",
    ]

    lines += [f"## Needs testing ({len(untested)})", ""]
    if untested:
        lines += [
            "Live in your agents right now with no run recorded. Each one violates the test",
            "rule, so `lint.py` exits non-zero until it is tested or undeployed.",
            "",
            "| concept | kind | test status | deployed |",
            "|---|---|---|---|",
        ]
        lines += [
            f"| {link(n)} | {f.get('test_kind','?')} | {f.get('test_status','?')} | {f.get('deployed','?')} |"
            for n, f in untested
        ]
    else:
        lines.append("Nothing. Every deployed concept has a recorded run.")
    lines.append("")

    lines += [f"## Not deployed ({len(undeployed)})", ""]
    if undeployed:
        lines += ["| concept | kind | test status | tested |", "|---|---|---|---|"]
        lines += [
            f"| {link(n)} | {f.get('test_kind','?')} | {f.get('test_status','?')} | {f.get('tested','?')} |"
            for n, f in undeployed
        ]
    else:
        lines.append("Nothing. Every concept is deployed.")
    lines.append("")

    lines += [f"## Deployed with a known gap ({len(gaps)})", ""]
    if gaps:
        lines += [
            "`partial` means at least one check failed or was never run.",
            "See the concept's `## Tests` section for details.",
            "",
            "| concept | kind | tested | deployed |",
            "|---|---|---|---|",
        ]
        lines += [
            f"| {link(n)} | {f.get('test_kind','?')} | {f.get('tested','?')} | {f.get('deployed','?')} |"
            for n, f in gaps
        ]
    else:
        lines.append("None.")
    lines.append("")

    lines += [
        f"## Passing and deployed ({len(healthy)})",
        "",
        ", ".join(link(n) for n, _ in healthy) if healthy else "None.",
        "",
    ]
    return "\n".join(lines)


def lint_status_doc(issues: list[Issue]) -> None:
    if not STATUS_DOC.is_file():
        issues.append(Issue("ERROR", "missing docs/status.md; run scripts/lint.py --write-status"))
        return
    if read(STATUS_DOC) != render_status_doc():
        issues.append(Issue("ERROR", "docs/status.md is stale; run scripts/lint.py --write-status"))


MOMENT_OWNERS = {
    "at project setup": "bc-setup-project",
    "during setup": "bc-setup-project",
    "before planning": "bc-draft-to-ready",
    "when planning": "bc-draft-to-ready",
    "during a drain": "bc-ready-to-done",
    "while draining": "bc-ready-to-done",
}
# ceiling: literal, single-line phrases only; add recurring variants as the corpus evolves.
MOMENT_PHRASE = re.compile(r"\b(?ai:" + "|".join(map(re.escape, MOMENT_OWNERS)) + r")\b")
TRIGGER_ALLOW = re.compile(r"<!--\s*trigger-allow:\s*(.*?)-->")


def lint_moment_triggers(issues: list[Issue], edges: list[relationships.Edge]) -> None:
    triggers = {(edge.owner, edge.target) for edge in edges if edge.relation in {"hands_off", "loads"}}
    for concept, fields in all_status():
        if fields.get("deployed", "no") == "no":
            continue
        for md in sorted((ROOT / "concepts" / concept / "body").rglob("*.md")):
            if not md.is_file():
                continue
            for number, line in enumerate(read(md).splitlines(), 1):
                if any(reason.strip() for reason in TRIGGER_ALLOW.findall(line)):
                    continue
                for match in MOMENT_PHRASE.finditer(line):
                    phrase = match.group()
                    owner = MOMENT_OWNERS[phrase.lower()]
                    if owner == concept or (owner, concept) in triggers:
                        continue
                    issues.append(Issue(
                        "WARN", f"{rel(md)}:{number}: moment trigger {phrase!r} needs a hands_off or loads edge "
                        f"from {owner} to {concept} in concepts/relationships.json",
                    ))


def lint_relationships(issues: list[Issue]) -> None:
    edges, load_errors = relationships.load_graph(ROOT)
    for error in load_errors:
        issues.append(Issue("ERROR", f"relationship graph: {error}"))
    if load_errors:
        return

    validation_errors = relationships.validate_graph(ROOT, edges)
    for error in validation_errors:
        issues.append(Issue("ERROR", f"relationship graph: {error}"))
    if validation_errors:
        return

    for error in relationships.check_views(ROOT, edges):
        issues.append(Issue("ERROR", f"relationship graph: {error}"))
    lint_moment_triggers(issues, edges)


# Owner's UTF-8 byte budget for the always-loaded kernel; see agent-kernel CONCEPT.md.
MAX_KERNEL_BYTES = 18_577


def lint_kernel_budget(issues: list[Issue], root: Path | None = None) -> None:
    """Count the kernel's raw bytes, including every byte of each line ending."""
    path = (root or ROOT) / "concepts/agent-kernel/body/AGENT-KERNEL.md"
    count = len(path.read_bytes())
    if count > MAX_KERNEL_BYTES:
        issues.append(Issue("ERROR", f"concepts/agent-kernel/body/AGENT-KERNEL.md has {count} bytes, "
                                     f"over the budget of {MAX_KERNEL_BYTES} bytes; shorten or delete text first. "
                                     "Raising the budget requires the owner's consent and test results in "
                                     "concepts/agent-kernel/CONCEPT.md showing that the added text improves behaviour."))


def lint_kernel_package(issues: list[Issue]) -> None:
    for error in kernel_package.check_staged_kernel(ROOT):
        issues.append(Issue("ERROR", f"agent kernel package: {error}"))


def lint_pi_package(issues: list[Issue]) -> None:
    for error in pi_package.check_manifest(ROOT):
        issues.append(Issue("ERROR", f"pi package: {error}"))

def lint_plugin_manifests(issues: list[Issue]) -> None:
    for error in plugin_manifests.check_manifests(ROOT):
        issues.append(Issue("ERROR", f"plugin manifests: {error}"))


def lint_release_versions(issues: list[Issue]) -> None:
    for error in release_check.version_problems(ROOT):
        issues.append(Issue("ERROR", f"release versions: {error}"))


def lint_body_freshness(issues: list[Issue], root: Path | None = None) -> None:
    # A warning here and a release_check.py error: evidence can still be supplied before release.
    for problem in body_freshness.problems(root or ROOT):
        issues.append(Issue("WARN", problem))


def lint_public_skills(issues: list[Issue]) -> None:
    for error in (public_skills.check_list(ROOT) + public_skills.unlisted_load_references(ROOT)
                  + public_skills.unprefixed_names(ROOT)):
        issues.append(Issue("ERROR", f"public skills: {error}"))
    for error in install_packs.check_doc(ROOT):
        issues.append(Issue("ERROR", f"install packs: {error}"))


def lint_work_item_audiences(issues: list[Issue]) -> None:
    listing = ROOT / public_skills.LIST_PATH
    names = set(json.loads(read(listing))["skills"]) if listing.is_file() else set()
    for stage in ("1-ready", "2-active"):
        folder = ROOT / "work" / stage
        for item in sorted([*folder.glob("*.md"), *folder.glob("*/plan.md")]):
            if not item.is_file():
                continue
            text = read(item)
            if re.search(r"^Who else runs this:", text, re.M):
                continue
            if re.search(r"(?<![\w-])concepts/[\w.-]", text) or names.intersection(re.findall(r"[\w-]+", text)):
                issues.append(Issue("WARN", f"{rel(item)}: missing Who else runs this:"))


def print_status_board() -> int:
    concepts_dir = ROOT / "concepts"
    rows = []
    for cdir in sorted(p for p in concepts_dir.iterdir() if p.is_dir()):
        fields = concept_status(cdir.name) or {}
        rows.append((
            RANK.get(fields.get("test_status", ""), -1),
            fields.get("deployed", "?") != "no",
            cdir.name,
            fields.get("test_kind", "?"),
            fields.get("test_status", "MISSING"),
            fields.get("tested", "?"),
            fields.get("deployed", "?"),
        ))
    rows.sort()
    width = max((len(r[2]) for r in rows), default=10)
    print(f"{'concept':<{width}}  {'kind':<8} {'status':<8} {'tested':<10} deployed")
    print("-" * (width + 40))
    for _, _, name, kind, status, tested, deployed in rows:
        print(f"{name:<{width}}  {kind:<8} {status:<8} {tested:<10} {deployed}")
    needs = [r[2] for r in rows if r[0] != RANK["pass"]]
    print()
    print(f"{len(rows)} concepts; {len(needs)} need attention" + (f": {', '.join(needs)}" if needs else ""))
    return 0


def lint_raw(issues: list[Issue], index: str) -> None:
    # Upstream material is cited, not redistributed, so docs/research/raw/ingested/
    # holds only SOURCE.md notes. The registry of what was ingested is
    # CITATIONS.md; index.md provides navigation links but is not the source
    # registry.
    raw_root = ROOT / "docs" / "research" / "raw"
    if not raw_root.exists():
        return

    def children(d: Path) -> set[str]:
        return {c.name for c in d.iterdir() if not c.name.startswith(".")}

    citations = raw_root / "ingested" / "CITATIONS.md"
    if not citations.is_file():
        issues.append(Issue("ERROR", "missing source registry: docs/research/raw/ingested/CITATIONS.md"))
        return
    cited = read(citations)

    ingested_dir = raw_root / "ingested"
    ingested = children(ingested_dir) - {"CITATIONS.md"} if ingested_dir.is_dir() else set()
    for name in sorted(ingested):
        if name not in cited:
            issues.append(Issue("WARN", f"ingested source missing from CITATIONS.md: {name}"))

    # Every cited directory should still carry the SOURCE.md describing what was taken.
    for name in sorted(ingested):
        d = ingested_dir / name
        if d.is_dir() and not (d / "SOURCE.md").is_file():
            issues.append(Issue("WARN", f"docs/research/raw/ingested/{name} has no SOURCE.md"))

    # docs/research/raw/ top level remains the to-ingest inbox; those still belong in index.md.
    inbox = children(raw_root) - {"ingested"}
    indexed_inbox = {e.split("/", 1)[0] for e in raw_entries_from_index(index)}
    for missing in sorted(inbox - indexed_inbox):
        issues.append(Issue("WARN", f"raw inbox source not listed in index.md: docs/research/raw/{missing}"))


def lint_policies(issues: list[Issue]) -> None:
    # The real policy is user-owned and lives outside the repo
    # (~/.config/agent-concepts/publish.yaml), so it is deliberately not linted here:
    # it is the user's data, and its contents are none of this repo's business.
    # What must not regress is the *shape* of the example, because that is what a
    # new user copies. Naming specific repositories here is what previously made
    # the linter reject anyone else's policy.
    policy = ROOT / "policies" / "publish.example.yaml"
    if not policy.is_file():
        issues.append(Issue("ERROR", "missing policy template: policies/publish.example.yaml"))
        return
    text = read(policy)
    required_fragments = [
        "version: 1",
        "default: deny",
        "only_agent_authored_changes",
        "never_include_unrelated_user_changes: true",
        "SELF-AMENDMENT IMMUNITY",  # the safety property must stay documented
    ]
    for fragment in required_fragments:
        if fragment not in text:
            issues.append(Issue("ERROR", f"policy template missing required fragment: {fragment}"))
    if re.search(r"default:\s*allow\b", text):
        issues.append(Issue("ERROR", "policy template must not default to allow"))
    if (ROOT / "policies" / "publish.yaml").exists():
        issues.append(Issue("ERROR", "policies/publish.yaml is present in the repo; a real "
                                     "policy belongs in ~/.config/agent-concepts/"))
    try:
        import yaml  # noqa: PLC0415

        yaml.safe_load(text)
    except ImportError:
        issues.append(Issue("WARN", "PyYAML unavailable; publish policy not parse-checked"))
    except Exception as exc:  # malformed YAML silently becomes "no rules match"
        issues.append(Issue("ERROR", f"publish policy is not valid YAML: {exc}"))


def lint_deploy_symlinks(issues: list[Issue]) -> None:
    concepts_root = (ROOT / "concepts").resolve()
    for deploy_dir in KNOWN_DEPLOY_DIRS:
        if not deploy_dir.exists():
            continue
        elsewhere: dict[Path, int] = {}
        for link in deploy_dir.iterdir():
            if not link.is_symlink():
                continue
            if checkout := other_checkout(link):
                # These links resolve against another checkout's concepts, so this tree cannot judge them.
                elsewhere[checkout] = elsewhere.get(checkout, 0) + 1
                continue
            raw = os.readlink(link)
            target = (link.parent / raw).resolve()
            if not target.exists():
                # A synced skills folder can hold links into another machine's system packages
                # (for example /usr/share/<distro>/...); they resolve there, so only warn here.
                if os.path.isabs(raw) and not target.is_relative_to(Path.home().resolve()):
                    issues.append(Issue("WARN", f"deploy symlink points outside the home folder and is missing on this machine: {link} -> {raw}"))
                else:
                    issues.append(Issue("ERROR", f"dangling deploy symlink: {link} -> {raw}"))
                continue
            try:
                target.relative_to(concepts_root)
            except ValueError:
                # Only warn for skills whose name matches a local concept; other skills may be unrelated.
                if (ROOT / "concepts" / link.name).exists():
                    issues.append(Issue("WARN", f"deploy symlink for local concept points outside concepts/: {link} -> {raw}"))
        if elsewhere:
            checkouts = ", ".join(str(c) for c in sorted(elsewhere))
            issues.append(Issue("WARN", f"{deploy_dir}: {sum(elsewhere.values())} deploy links not checked here: "
                                        f"they deploy from {checkouts}, the tree under test is {ROOT}"))


def display(path: Path) -> str:
    home = Path.home()
    return str(Path("~") / path.relative_to(home)) if path.is_relative_to(home) else str(path)


REPEATED_TEXT_MIN_WORDS = 40
REPEATED_TEXT_THRESHOLD = 0.8


_FENCE = re.compile(r"^[ \t]*(?:>[ \t]?)*[ \t]*(`{3,}|~{3,})(.*)$")
_COPY_OF = re.compile(r"<!--\s*copy-of:(.*?)-->", re.S)
_COPY_REF = re.compile(r"([\w-]+)#(\S+)")
_REPEATED_ALLOW = re.compile(r"<!--\s*repeated-text-allow:(.*?)-->", re.S)
_ALLOW_REF = re.compile(r"([\w-]+)\s+(?:—|-)\s+(\S.*)", re.S)


def _body_blocks(text: str):
    """Sort a concept body's lines into blocks, in one pass.

    Yields (line, kind, content) with kind heading, marker, or paragraph. Fenced code (also inside
    `>` quotes) and standalone HTML comments other than copy-of markers yield nothing. A heading,
    marker or comment line ends the paragraph before it; so does a blank line.
    """
    lines = text.split("\n")
    fence = ""
    paragraph, start = [], 0
    index = 0

    def flush():
        nonlocal paragraph
        block = (start, "paragraph", "\n".join(paragraph)) if paragraph else None
        paragraph = []
        return block

    while index < len(lines):
        line = lines[index]
        number = index + 1
        index += 1
        fence_match = _FENCE.match(line)
        if fence:
            if fence_match and fence_match[1][0] == fence[0] and len(fence_match[1]) >= len(fence) \
                    and not fence_match[2].strip():
                fence = ""
            continue
        if fence_match:
            if block := flush():
                yield block
            fence = fence_match[1]
            continue
        if line.lstrip().startswith("<!--"):
            if block := flush():
                yield block
            comment = [line]
            while "-->" not in comment[-1] and index < len(lines):
                comment.append(lines[index])
                index += 1
            joined = "\n".join(comment)
            marker = _COPY_OF.fullmatch(joined.strip())
            allow = _REPEATED_ALLOW.fullmatch(joined.strip())
            if marker:
                yield number, "marker", marker[1].strip()
            elif allow:
                yield number, "allow", allow[1].strip()
            continue
        if relationships._ATX_HEADING.fullmatch(line):
            if block := flush():
                yield block
            yield number, "heading", line
            continue
        if not line.strip():
            if block := flush():
                yield block
            continue
        if not paragraph:
            start = number
        paragraph.append(line)
    if block := flush():
        yield block


def lint_repeated_text(issues: list[Issue], root: Path) -> None:
    paragraphs = []
    headings = {}
    ambiguous = set()
    copies = []
    allows = {}
    for path in sorted((root / "concepts").glob("*/body/**/*.md")):
        relative_path = path.relative_to(root)
        concept = relative_path.parts[1]
        text = read(path)
        text = re.sub(r"\A---[^\n]*\n.*?^---[ \t]*$", lambda m: "\n" * m.group().count("\n"), text, flags=re.M | re.S)
        if re.match(r"\s*<!--\s*generated\b", text, re.I):
            continue
        heading = None
        section = None
        marker = None
        allow = None
        for line, kind, block in _body_blocks(text):
            location = f"{relative_path}:{line}"
            if kind == "heading":
                title = re.sub(r"[ \t]+#+[ \t]*$", "", relationships._ATX_HEADING.fullmatch(block)[1])
                heading = (concept, relationships._heading_slug(title))
                if heading in headings:
                    ambiguous.add(heading)
                headings[heading] = []
                section = heading
                continue
            if kind == "allow":
                match = _ALLOW_REF.fullmatch(block)
                if not match:
                    issues.append(Issue("ERROR", f"repeated-text-allow malformed at {location}: {block!r}; "
                                        "write <!-- repeated-text-allow: <other-concept> — <reason> -->"))
                elif allow:
                    issues.append(Issue("ERROR", f"repeated-text-allow at {location} while another is pending at {allow[1]}"))
                else:
                    allow = (match[1], location)
                continue
            if kind == "marker":
                match = _COPY_REF.fullmatch(block)
                if not match:
                    issues.append(Issue("ERROR", f"copy-of malformed at {location}: {block!r}; "
                                        "write <!-- copy-of: <concept>#<heading-anchor> -->"))
                elif marker:
                    issues.append(Issue("ERROR", f"copy-of marker at {location} while another is pending at {marker_location}"))
                else:
                    marker = match.groups()
                    marker_location = location
                continue
            words = re.findall(r"\w+", block.lower())
            normalized = " ".join(block.split())
            if section is not None:
                headings[section].append((location, normalized))
            heading = None
            if allow:
                allows[location] = [*allow, False]
                allow = None
            if marker:
                copies.append((marker_location, location, normalized, marker))
            if len(words) >= REPEATED_TEXT_MIN_WORDS:
                trigrams = set(zip(words, words[1:], words[2:]))
                paragraphs.append((concept, location, words, trigrams))
            marker = None
        if marker:
            issues.append(Issue("ERROR", f"copy-of has no paragraph: {marker_location} -> {marker[0]}#{marker[1]}"))
        if allow:
            issues.append(Issue("ERROR", f"repeated-text-allow has no paragraph: {allow[1]} -> {allow[0]}"))
    resolved = {}
    # The source is any paragraph between the anchor heading and the next heading.
    for marker_location, location, normalized, marker in copies:
        section_paragraphs = headings.get(marker)
        others = [p for p in section_paragraphs or [] if p[0] != location]
        match = next((p for p in others if p[1] == normalized), None)
        if marker in ambiguous:
            issues.append(Issue("ERROR", f"copy-of ambiguous source: {marker_location} -> {marker[0]}#{marker[1]}"))
        elif not section_paragraphs:
            issues.append(Issue("ERROR", f"copy-of missing source: {marker_location} -> {marker[0]}#{marker[1]}"))
        elif not others:
            issues.append(Issue("ERROR", f"copy-of points at itself: {marker_location} -> {marker[0]}#{marker[1]}"))
        elif not match:
            issues.append(Issue("ERROR", f"copy-of mismatch: {marker_location} and {others[0][0]}#{marker[1]}"))
        else:
            resolved[location] = match[0]
    # Each posting lists earlier paragraphs that contain the shingle at least once.
    trigrams_index = defaultdict(list)
    spans_index = defaultdict(list)
    sizes = [len(trigrams) for _, _, _, trigrams in paragraphs]
    for i, (concept, path, words, trigrams) in enumerate(paragraphs):
        size = sizes[i]
        shared = Counter()
        for trigram in trigrams:
            posting = trigrams_index[trigram]
            for j in posting:
                other_size = sizes[j]
                if min(size, other_size) >= REPEATED_TEXT_THRESHOLD * max(size, other_size):
                    shared[j] += 1
            posting.append(i)

        # An exact minimum-length word window is enough to identify span candidates.
        span_matches = set()
        width = REPEATED_TEXT_MIN_WORDS
        windows = {tuple(words[k:k + width]) for k in range(len(words) - width + 1)}
        for window in windows:
            posting = spans_index[window]
            span_matches.update(posting)
            posting.append(i)

        source = resolved.get(path)
        for j in sorted(shared.keys() | span_matches):
            other_concept, other, other_words, _ = paragraphs[j]
            if concept == other_concept:
                continue
            other_source = resolved.get(other)
            if source == other or other_source == path or (source is not None and source == other_source):
                continue
            allowed = [a for a, c in ((allows.get(path), other_concept), (allows.get(other), concept)) if a and a[0] == c]
            if allowed:
                for a in allowed:
                    a[2] = True
                continue
            overlap = shared[j] / max(size, sizes[j])
            if overlap >= REPEATED_TEXT_THRESHOLD:
                detail = f"{overlap:.0%} overlap"
            elif j in span_matches:
                span = SequenceMatcher(None, other_words, words, autojunk=False).find_longest_match().size
                detail = f"{span}-word shared span"
            else:
                continue
            issues.append(Issue("ERROR", f"repeated text: {other} and {path}: {detail}"))
    for concept, marker_location, used in allows.values():
        if not used:
            issues.append(Issue("ERROR", f"repeated-text-allow at {marker_location} names {concept}, "
                                "which shares no repeated text with that paragraph"))


def lint_kernel_copies(issues: list[Issue]) -> None:
    """Check optional machine-local copies without making them repo errors."""
    config = Path.home() / ".config/agent-concepts/kernel-copies.json"

    try:
        data = json.loads(config.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return
    except (OSError, ValueError) as exc:
        issues.append(Issue("WARN", f"kernel copies: cannot read {display(config)}: {exc}"))
        return
    if not isinstance(data, dict) or not isinstance(data.get("copies"), list):
        issues.append(Issue("WARN", f"kernel copies: {display(config)} must contain a copies list"))
        return
    for entry in data["copies"]:
        if not isinstance(entry, dict) or not all(
            isinstance(entry.get(key), str) and entry[key] for key in ("name", "source", "runtime")
        ):
            issues.append(Issue("WARN", f"kernel copies: invalid entry in {display(config)}"))
            continue
        source = Path(entry["source"]).expanduser()
        runtime = Path(entry["runtime"]).expanduser()
        label = f"kernel copy {entry['name']}: {display(source)} -> {display(runtime)}"
        try:
            differs = source.read_bytes() != runtime.read_bytes()
        except OSError as exc:
            issues.append(Issue("WARN", f"{label}: missing or unreadable file ({exc.strerror}); "
                                "re-copy source to runtime"))
            continue
        if differs:
            issues.append(Issue("WARN", f"{label}: bytes differ; re-copy source to runtime"))


def lint_personal_terms(issues: list[Issue], root: Path | None = None, *,
                        required: bool = False, staged_only: bool = False) -> None:
    """Flag owner-personal terms from an optional private denylist in tracked files.

    The denylist lives outside the repo because the list itself is personal;
    strangers have none, so an absent file skips the check. Messages name only
    the matched text, never the list.
    """
    root = root or ROOT
    config = Path(os.environ.get("AGENT_CONCEPTS_PERSONAL_TERMS")
                  or Path.home() / ".config/agent-concepts/personal-terms.txt").expanduser()
    try:
        lines = config.read_text(encoding="utf-8").splitlines()
    except FileNotFoundError:
        if required:
            issues.append(Issue("ERROR", f"personal terms: list missing at {display(config)}; use --no-personal-terms to opt out"))
        return
    except (OSError, UnicodeError) as exc:
        issues.append(Issue("WARN", f"personal terms: cannot read {display(config)}: {exc}"))
        return
    alternatives = []
    literals = []
    fallback_terms = []
    for line in lines:
        term = line.strip()
        if not term or term.startswith("#"):
            continue
        if term.startswith("re:"):
            try:
                re.compile(term[3:])  # alone first: the group below would balance `foo)(bar`
                if re.fullmatch(f"(?:{term[3:]})", "", re.IGNORECASE):
                    issues.append(Issue("WARN", f"personal terms: regex matches empty text in {display(config)}"))
                    continue
            except (re.error, OverflowError) as exc:
                issues.append(Issue("WARN", f"personal terms: invalid regex in {display(config)}: {exc}"))
                continue
            alternatives.append(term[3:])
            fallback_terms.append(term[3:])
        else:
            alternatives.append(re.escape(term))
            if term.isascii():
                literals.append(term.lower().encode())
            else:
                fallback_terms.append(re.escape(term))
    if not alternatives:
        if required:
            issues.append(Issue("ERROR", f"personal terms: no usable terms in {display(config)}; "
                                "use --no-personal-terms to opt out"))
        return

    def compile_terms(terms):
        return re.compile(r"(?<!\w)(?:" + "|".join(terms) + r")(?!\w)", re.IGNORECASE)

    try:
        pattern = compile_terms(alternatives)
        fallback = compile_terms(fallback_terms) if literals and fallback_terms else None
    except re.error as exc:
        issues.append(Issue("WARN", f"personal terms: invalid regex in {display(config)}: {exc}"))
        return

    def git(*args):
        return subprocess.run(["git", "-C", str(root), *args], capture_output=True, check=True).stdout

    blobs = {}
    try:
        if required:
            # The release check scans the staged snapshot (what the next commit takes), read from git,
            # so symlinks are scanned as their stored text and submodule links are skipped.
            changed = sorted(filter(None, git("diff", "--name-only", "--ignore-submodules=dirty", "-z").decode().split("\0")))
            if changed:
                issues.append(Issue("ERROR", "personal terms: tracked files differ from the staged snapshot "
                                    f"({', '.join(changed)}); stage or restore them before the release check"))
            for entry in filter(None, git("ls-files", "-s", "-z").decode().split("\0")):
                info, name = entry.split("\t", 1)
                mode, sha, _stage = info.split()
                if mode != "160000":
                    blobs[name] = sha
            tracked = sorted(blobs)
        elif staged_only:
            names = git("diff", "--cached", "--name-only", "--diff-filter=ACMRT", "--ignore-submodules=all", "-z")
            tracked = os.fsdecode(names).split("\0")
        else:
            tracked = git("ls-files", "-z").decode().split("\0")
    except (subprocess.CalledProcessError, FileNotFoundError):
        issues.append(Issue("WARN", "personal terms: cannot list tracked files with git"))
        return
    for name in filter(None, tracked):
        parts = Path(name).parts
        if (parts[:3] == ("docs", "research", "raw")
                or (parts[:2] == ("docs", "research") and len(parts) > 3 and parts[3] == "evidence")
                or parts[:4] == ("concepts", "agent-kernel", "tests", "pressure-concurrent-sessions")):
            continue
        mixed_results = {
            "concepts/agent-kernel/tests/codex-smoke-2026-06-12.md",
            "concepts/agent-kernel/tests/pressure-full-suite-owner.md",
        }
        severity = "WARN" if (len(parts) > 3 and parts[0] == "concepts" and parts[2] == "body") or name in mixed_results else "ERROR"
        try:
            if required or staged_only:
                data = git("cat-file", "blob", blobs.get(name, f":{name}"))
            else:
                data = (root / name).read_bytes()
        except (OSError, subprocess.CalledProcessError):
            if required or staged_only:
                issues.append(Issue("ERROR", f"personal terms: cannot read tracked file {name} from git"))
            continue
        if b"\0" in data:
            continue
        content = data.decode("utf-8", errors="replace")
        scan = pattern
        # IGNORECASE also matches these non-ASCII letters against ASCII. Don't filter them out.
        if literals and not any(c in content for c in "\u0130\u0131\u017f\u212a"):
            folded = data.lower()
            if not any(term in folded for term in literals):
                if fallback is None:
                    continue
                scan = fallback
        for number, text in enumerate(content.splitlines(), 1):
            for match in scan.finditer(text):
                issues.append(Issue(severity, f"personal term in {name}:{number}: {match.group(0)!r}"))


def lint_skill_copies(issues: list[Issue]) -> None:
    """Warn when configured project-local skill copies differ from canon."""
    config = Path.home() / ".config/agent-concepts/skill-copies.json"
    try:
        data = json.loads(config.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return
    except (OSError, ValueError) as exc:
        issues.append(Issue("WARN", f"skill copies: cannot read {display(config)}: {exc}"))
        return
    def valid_repo(repo):
        if isinstance(repo, str):
            return bool(repo)
        return (isinstance(repo, dict) and isinstance(repo.get("path"), str)
                and bool(repo["path"]) and isinstance(repo.get("intentional", []), list)
                and all(isinstance(name, str) and name for name in repo.get("intentional", [])))

    if (not isinstance(data, dict) or not isinstance(data.get("repos"), list)
            or not all(valid_repo(repo) for repo in data["repos"])):
        issues.append(Issue("WARN", f"skill copies: {display(config)} must contain a repos list "
                            "of paths or {path, intentional: [names]} entries"))
        return

    def debris(name):
        return (name == ".DS_Store" or
                (name.startswith(".syncthing.") and name.endswith(".tmp")) or
                ".sync-conflict-" in name)

    def files(root: Path) -> dict[Path, bytes]:
        result = {}
        def onerror(exc: OSError) -> None:
            raise exc
        for directory, dirs, names in os.walk(root, onerror=onerror):
            dirs[:] = [name for name in dirs if name != "__pycache__" and not debris(name)]
            for name in names:
                if not name.endswith(".pyc") and not debris(name):
                    path = Path(directory) / name
                    result[path.relative_to(root)] = path.read_bytes()
        return result

    for repo in data["repos"]:
        intentional = repo.get("intentional", []) if isinstance(repo, dict) else []
        path = repo["path"] if isinstance(repo, dict) else repo
        skills = Path(path).expanduser() / ".agents/skills"
        if not skills.is_dir():
            issues.append(Issue("WARN", f"skill copies: missing directory {display(skills)}"))
            continue
        try:
            for copy in sorted(skills.iterdir()):
                if copy.name in intentional:
                    continue
                canon = Path.home() / ".config/agent-concepts/concepts" / copy.name / "body"
                if not canon.is_dir():
                    canon = ROOT / "concepts" / copy.name / "body"
                if copy.is_symlink() or not copy.is_dir() or not canon.is_dir():
                    continue
                local_files, canonical_files = files(copy), files(canon)
                count = sum(local_files.get(path) != canonical_files.get(path)
                            for path in local_files.keys() | canonical_files.keys())
                if count:
                    issues.append(Issue("WARN", f"skill copy {copy.name}: {display(copy)} differs from "
                                        f"{display(canon)} ({count} files differ/missing/extra); "
                                        "refresh it from canon or list it as intentional in skill-copies.json"))
        except OSError as exc:
            issues.append(Issue("WARN", f"skill copies: cannot inspect {display(skills)}: {exc}"))


def lint_host_paths(issues: list[Issue]) -> None:
    tracked = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-z"], capture_output=True)
    if tracked.returncode:  # The portability check also runs lint on an archive without .git.
        return
    paths = (ROOT / name for name in os.fsdecode(tracked.stdout).split("\0") if name)
    for occurrence in host_paths.occurrences(ROOT, paths):
        issues.append(Issue("ERROR", f"host path in {occurrence}"))


def lint_scaffold_copies(issues: list[Issue], root: Path | None = None) -> None:
    """Flag this repository's `.bc-agent/scripts/` files that differ from the shipped scaffold copy.

    Why: a scaffold script change that leaves the repository's own copy behind used to be
    caught only by the full test suite.
    """
    root = root or ROOT
    local = root / ".bc-agent" / "scripts"
    shipped = root / "concepts" / "bc-setup-project" / "body"
    if not local.is_dir():
        return
    for path in sorted(local.iterdir()):
        source = shipped / path.name
        if path.is_file() and source.is_file() and path.read_bytes() != source.read_bytes():
            issues.append(Issue("ERROR", f".bc-agent/scripts/{path.name} differs from "
                                f"concepts/bc-setup-project/body/{path.name}; copy the shipped file over"))


def lint_conflict_markers(issues: list[Issue], root: Path | None = None) -> None:
    """Flag merge-conflict marker lines committed into tracked text files.

    `=======` counts only inside an open `<<<<<<<` block, so Markdown Setext underlines pass.
    """
    root = root or ROOT
    try:
        tracked = subprocess.run(["git", "-C", str(root), "ls-files", "-z"],
                                 capture_output=True, check=True).stdout.decode().split("\0")
    except (subprocess.CalledProcessError, FileNotFoundError):
        issues.append(Issue("WARN", "conflict markers: cannot list tracked files with git"))
        return
    for name in filter(None, tracked):
        parts = Path(name).parts
        # Raw sources and evidence captures are immutable; they may quote markers verbatim.
        if parts[:3] == ("docs", "research", "raw") or (
                parts[:2] == ("docs", "research") and "evidence" in parts[2:-1]):
            continue
        path = root / name
        if path.is_symlink() or not path.is_file():
            continue
        try:
            data = path.read_bytes()
        except OSError:
            continue
        if b"\0" in data:
            continue
        try:
            text = data.decode("utf-8")
        except UnicodeDecodeError:
            continue
        in_block = False
        for number, line in enumerate(text.splitlines(), 1):
            if line.startswith("<<<<<<<"):
                in_block = True
            elif line.startswith(">>>>>>>"):
                in_block = False
            elif not (in_block and line.strip() == "======="):
                continue
            issues.append(Issue("ERROR", f"merge-conflict marker committed in {name}:{number}"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint the agents workspace")
    parser.add_argument("--strict", action="store_true", help="treat warnings as failures")
    parser.add_argument("--status", action="store_true", help="print the concept test/deploy board and exit")
    parser.add_argument("--write-status", action="store_true", help="regenerate docs/status.md and exit")
    parser.add_argument(
        "--write-relationships",
        action="store_true",
        help="regenerate concepts/*/RELATIONSHIPS.md and exit",
    )
    parser.add_argument(
        "--write-public-skills",
        action="store_true",
        help=f"regenerate {public_skills.LIST_PATH} and exit",
    )
    parser.add_argument(
        "--write-pi-package",
        action="store_true",
        help=f"regenerate `pi.skills` in {pi_package.MANIFEST_PATH} and exit",
    )
    parser.add_argument(
        "--write-plugin-manifests",
        action="store_true",
        help="regenerate the Claude Code and Codex plugin manifests and marketplaces and exit",
    )
    parser.add_argument(
        "--write-install-packs",
        action="store_true",
        help=f"regenerate {install_packs.DOC_PATH} and exit",
    )
    args = parser.parse_args()

    if args.write_pi_package:
        print(f"wrote {rel(pi_package.write_manifest(ROOT))}")
        return 0

    if args.write_plugin_manifests:
        for path in plugin_manifests.write_manifests(ROOT):
            print(f"wrote {path}")
        return 0

    if args.write_install_packs:
        print(f"wrote {rel(install_packs.write_doc(ROOT))}")
        return 0

    if args.write_public_skills:
        print(f"wrote {rel(public_skills.write_list(ROOT))}")
        return 0

    if args.status:
        return print_status_board()

    if args.write_status:
        STATUS_DOC.parent.mkdir(parents=True, exist_ok=True)
        STATUS_DOC.write_text(render_status_doc(), encoding="utf-8")
        print(f"wrote {rel(STATUS_DOC)}")
        return 0

    if args.write_relationships:
        edges, load_errors = relationships.load_graph(ROOT)
        errors = load_errors or relationships.validate_graph(ROOT, edges)
        if errors:
            for error in errors:
                print(f"ERROR: relationship graph: {error}")
            return 1
        try:
            changed = relationships.write_views(ROOT, edges)
        except ValueError as exc:
            print(f"ERROR: relationship graph: {exc}")
            return 1
        for path in changed:
            print(f"wrote {path}")
        return 0

    issues: list[Issue] = []
    index_path = ROOT / "index.md"
    index = read(index_path) if index_path.exists() else ""

    lint_root(issues)
    lint_links(issues)
    lint_inline_paths(issues)
    lint_cross_concept_links(issues)
    lint_standalone_skills(issues)
    lint_repeated_text(issues, ROOT)
    lint_concepts(issues, index)
    lint_skill_documentation(issues)
    lint_status(issues)
    lint_body_freshness(issues)
    lint_status_doc(issues)
    lint_relationships(issues)
    lint_public_skills(issues)
    lint_work_item_audiences(issues)
    lint_kernel_budget(issues)
    lint_kernel_package(issues)
    lint_pi_package(issues)
    lint_plugin_manifests(issues)
    lint_release_versions(issues)
    lint_raw(issues, index)
    lint_policies(issues)
    lint_deploy_symlinks(issues)
    lint_kernel_copies(issues)
    lint_skill_copies(issues)
    lint_personal_terms(issues)
    lint_host_paths(issues)
    lint_conflict_markers(issues)
    lint_scaffold_copies(issues)

    if not issues:
        print("agents lint: ok")
        return 0

    for issue in issues:
        print(f"{issue.severity}: {issue.message}")

    has_error = any(i.severity == "ERROR" for i in issues)
    has_warn = any(i.severity == "WARN" for i in issues)
    return 1 if has_error or (args.strict and has_warn) else 0


if __name__ == "__main__":
    sys.exit(main())
