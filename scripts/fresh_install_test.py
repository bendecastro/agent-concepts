#!/usr/bin/env python3
"""Fresh-install test: install this checkout's skills the way a stranger would, then remove them.

For each install method (Pi package, Claude Code plugin, Codex plugin, `npx skills` all-skills
command, one `npx skills` pack) the test runs in a new empty HOME with a scrubbed environment:
install, check the installed skill list equals the expected list (`concepts/public-skills.json`,
or for a pack the pack's skill plus every skill it needs), run a bundled helper from the
installed copy when its skill is present, check that any installed pipeline skill includes its
publish checker, update, check the skill list again, uninstall and check nothing is left listed.

`claude-kernel` and `codex-kernel` add the same marketplace and install the `agent-kernel` plugin
from it, then run the installed plugin's SessionStart hooks the way each CLI runs them (Codex runs
its hook once the user trusts it in `/hooks`) and check their context is the canonical kernel
text, `concepts/agent-kernel/body/AGENT-KERNEL.md`.

`pi-npm` installs what `npm publish` would ship: it runs `npm pack` on this checkout, checks the
tarball holds the kernel extension, the pipeline roles and the licence and nothing outside
package.json `files`, unpacks it and installs the unpacked folder (Pi 1.6 records a local
`.tgz` path but loads no skills from it). It packs the checkout even with `--ref`; the release
workflow's checkout is the tag, so that is the tarball the release publishes.

`npx-upgrade` installs all skills from a modified local copy, then installs this checkout
in the same HOME and checks every skill file after each install, even with `--ref`.

No logins, API keys or model calls. The agent CLIs come from PATH; each workflow chooses their
versions. `--drop-needed SKILL` installs the pack without one of its needed skills, to show the
check fails when a needed skill is missing. With `--method npx-pack` alone, exit 3 means the
only discrepancy after install was the omitted skill. `--ref REF` installs from GitHub at
that tag or commit instead of the local checkout, the way a stranger installs a release; the
expected skill lists still come from the local checkout, so check out the same ref first.

Usage: python3 scripts/fresh_install_test.py [--method M ...] [--ref REF] [--scratch DIR] [--pack NAME]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

from install_packs import DOC_PATH, load_listing, packs  # noqa: E402
from pi_package import shipped_files  # noqa: E402

GITHUB_REPO = "bendecastro/agent-concepts"
PLUGIN_ID = "agent-concepts@agent-concepts"
MARKETPLACE = "agent-concepts"
NPX_AGENT = "pi"  # global skills dir ~/.agents/skills, real copies
DEFAULT_PACK = "bc-code-review"
# Helper run from the installed copy when bc-tdd is present: argparse --help, no side effects.
HELPER_SKILL = "bc-tdd"
HELPER_RELPATH = "scripts/confirm-red.py"
PUBLISH_SKILL = "bc-ready-to-done"
PUBLISH_RELPATH = "scripts/publish-check.py"
KERNEL_PLUGIN_ID = "agent-kernel@agent-concepts"
KERNEL_SOURCE = ROOT / "concepts/agent-kernel/body/AGENT-KERNEL.md"
METHODS = ("pi", "pi-npm", "claude", "codex", "claude-kernel", "codex-kernel", "npx-all", "npx-pack", "npx-upgrade")
# Files the npm package must carry besides the skill bodies; npm adds README and LICENSE itself.
PACKED_ALWAYS = ("package.json", "README.md", "LICENSE")
PACKED_REQUIRED = ("LICENSE", "packages/agent-kernel-pi/index.js", "packages/agent-kernel-pi/AGENT-KERNEL.md",
                   "packages/agent-kernel/cli.js", "packages/agent-kernel/install.py",
                   "packages/agent-kernel/AGENT-KERNEL.md",
                   *sorted(p.relative_to(ROOT).as_posix()
                           for p in (ROOT / "concepts/bc-ready-to-done/body/agents").glob("*.md")))

# Lists every skill Pi itself would load, the way a Pi session does (no model call).
PI_LISTER = r"""
import { join } from "node:path";
import { pathToFileURL } from "node:url";
const pi = await import(pathToFileURL(join(process.argv[2], "dist", "index.js")).href);
const loader = new pi.DefaultResourceLoader({
  cwd: process.cwd(), agentDir: join(process.env.HOME, ".pi", "agent"),
  noExtensions: true, packageCommandOutput: "ignore",
});
await loader.reload();
const result = loader.getSkills();
for (const d of result.diagnostics) console.error("pi diagnostic: " + JSON.stringify(d));
for (const s of result.skills) console.log(s.name + "\t" + s.baseDir);
if (result.diagnostics.length) process.exit(3);
"""


# Exercise Pi's own pre-run prompt assembly without starting a provider request.
# Pi's _prepareRun and _expandSkillCommand are private; changes to either must fail this check.
PI_KERNEL_PROMPT = r"""
import { join } from "node:path";
import { pathToFileURL } from "node:url";
const pi = await import(pathToFileURL(join(process.argv[2], "dist", "index.js")).href);
const { session, extensionsResult } = await pi.createAgentSession({
  cwd: process.cwd(), agentDir: join(process.env.HOME, ".pi", "agent"),
  sessionManager: pi.SessionManager.inMemory(),
});
if (extensionsResult.errors.length) throw new Error(JSON.stringify(extensionsResult.errors));
await session.bindExtensions({});
// Each argument is <alias>=<target>: /skill:<alias> must expand to the stub that loads <target>.
for (const pair of process.argv.slice(3)) {
  const [alias, target] = pair.split("=");
  const command = `/skill:${alias}`;
  // This is the same expansion used by _preparePrompt, before it validates model/auth.
  const expanded = session._expandSkillCommand(command);
  if (!expanded.startsWith(`<skill name="${alias}" `) || !expanded.includes(`Load \`${target}\``)) {
    throw new Error(`${command} did not expand to the ${target} redirect`);
  }
}
await session._prepareRun({ messageType: "user", prompt: "check", images: [] });
console.log(JSON.stringify(session.systemPrompt));
"""


# A command that runs longer than this fails the check, naming the command; the limit is
# overridable by this environment variable (seconds).
COMMAND_TIMEOUT_SECONDS = 300
COMMAND_TIMEOUT_ENV = "FRESH_INSTALL_COMMAND_TIMEOUT"


class CheckFailed(Exception):
    pass


class DroppedSkillMissing(CheckFailed):
    """The negative probe caught exactly the intended list difference."""


def install_sources(ref: str | None) -> dict[str, list[str]]:
    """What each method installs from: the local checkout, or the GitHub repository at `ref`.

    Each CLI takes the ref in its own syntax; the ref forms were checked against a pushed
    commit. See the CLI setup in .github/workflows/gate.yml and .github/workflows/release.yml
    for pinned versions, and .github/workflows/latest-agents.yml for the latest-release check.
    """
    if ref is None:
        local = str(ROOT)
        return {"pi": [local], "pi-npm": [local], "claude": [local], "codex": [local], "npx": [local]}
    return {
        "pi": [f"git:github.com/{GITHUB_REPO}@{ref}"],
        "pi-npm": [str(ROOT)],
        "claude": [f"{GITHUB_REPO}#{ref}"],
        "codex": [GITHUB_REPO, "--ref", ref],
        "npx": [f"{GITHUB_REPO}@{ref}"],
    }


def expected_skills(listing: dict[str, list[str]], pack: str | None = None) -> set[str]:
    """All public skills, or one pack: the skill plus everything it needs, transitively."""
    if pack is None:
        return set(listing)
    return set(packs(listing)[pack])


def list_problems(expected: set[str], listed: set[str]) -> list[str]:
    problems = []
    if missing := sorted(expected - listed):
        problems.append("missing: " + " ".join(missing))
    if extra := sorted(listed - expected):
        problems.append("unexpected: " + " ".join(extra))
    return problems


def pack_command(pack: str, drop: str | None = None, source: str = str(ROOT)) -> list[str]:
    """The documented `npx skills add` command for a pack (or `all`), read from the guide."""
    text = (ROOT / DOC_PATH).read_text(encoding="utf-8")
    heading = "## All public skills" if pack == "all" else f"### {pack}"
    section = text.split(f"\n{heading}\n", 1)[1]
    section = re.split(r"^#{2,3} ", section, maxsplit=1, flags=re.MULTILINE)[0]
    line = re.search(r"^npx skills add .*$", section, re.MULTILINE).group(0)
    words = line.split()
    if drop is not None:
        if drop not in words:
            raise SystemExit(f"--drop-needed {drop}: not in the {pack} command")
        words.remove(drop)
    words = ["skills", *words[2:]]  # the pinned `skills` CLI on PATH, not whatever npx fetches
    return [source if w == "<source>" else NPX_AGENT if w == "<agent>" else w for w in words]


class Sandbox:
    """A fresh HOME and working folder; every command runs with only these variables."""

    def __init__(self, parent: Path, name: str):
        self.root = Path(tempfile.mkdtemp(prefix=f"fresh-{name}-", dir=parent))
        self.home = self.root / "home"
        self.cwd = self.root / "work"
        for path in (self.home, self.cwd, self.home / "tmp"):
            path.mkdir()
        # Pi reads .agents/skills in every ancestor of the cwd up to the git root; a .git
        # folder here stops it before any real skills folder above the scratch area.
        (self.cwd / ".git").mkdir()
        self.env = {
            "PATH": os.environ["PATH"],
            "HOME": str(self.home),
            "TMPDIR": str(self.home / "tmp"),
            "LANG": os.environ.get("LANG", "C.UTF-8"),
            "TERM": "dumb",
            "CI": "1",
            "DO_NOT_TRACK": "1",
            "DISABLE_TELEMETRY": "1",
        }

    def run(self, *args: str, check: bool = True) -> str:
        stamp = datetime.now().strftime("%H:%M:%S")
        print(f"{stamp}  $", " ".join(args), flush=True)
        timeout = float(os.environ.get(COMMAND_TIMEOUT_ENV, COMMAND_TIMEOUT_SECONDS))
        try:
            proc = subprocess.run(args, cwd=self.cwd, env=self.env, stdin=subprocess.DEVNULL,
                                  capture_output=True, text=True, timeout=timeout)
        except subprocess.TimeoutExpired as exc:
            partial = "\n".join(
                part.decode(errors="replace") if isinstance(part, bytes) else part
                for part in (exc.stdout, exc.stderr) if part)
            raise CheckFailed(f"{' '.join(args)} did not finish within {timeout:g} seconds "
                              f"(stopped; set {COMMAND_TIMEOUT_ENV} to change the limit). "
                              f"Partial output:\n{partial}") from exc
        if check and proc.returncode != 0:
            raise CheckFailed(f"{args[0]} exited {proc.returncode}:\n{proc.stdout}\n{proc.stderr}")
        return proc.stdout


def find_helper(base: Path, skill: str, relpath: str) -> Path:
    for skill_md in sorted(base.glob(f"**/{skill}/**/SKILL.md")):
        helper = skill_md.parent / relpath
        if skill_md.is_file() and helper.is_file() and ROOT not in helper.parents:
            return helper
    raise CheckFailed(f"no installed copy of {skill}/{relpath} under {base}")


def pi_root(pi: str) -> Path:
    """The package folder of the `pi` command: npm links to it, pnpm and mise write a launcher script."""
    linked = Path(pi).resolve().parent.parent.parent
    beside = Path(pi).parent.parent / "@earendil-works/pi-coding-agent"
    return beside if not (linked / "dist/index.js").is_file() and beside.is_dir() else linked


class PiPackage:
    def __init__(self, box: Sandbox, source: list[str]):
        self.box = box
        self.source = source
        self.lister = box.root / "list-pi-skills.mjs"
        self.lister.write_text(PI_LISTER, encoding="utf-8")

    def install(self):
        self.box.run("pi", "install", *self.source)

    def listed(self) -> dict[str, Path]:
        out = self.box.run("node", str(self.lister), str(pi_root(shutil.which("pi") or "pi")))
        return {name: Path(base) for name, base in (line.split("\t") for line in out.splitlines())}

    def helper(self, listed: dict[str, Path], skill: str, relpath: str) -> Path:
        # A local-path Pi package is used in place, not copied: the helper runs from that path.
        # A git package is cloned under ~/.pi/agent/git and runs from there.
        return listed[skill] / relpath

    def update(self):
        self.box.run("pi", "update", "--extensions")

    def uninstall(self):
        self.box.run("pi", "remove", *self.source)


def packed_problems(paths: list[str]) -> list[str]:
    """What is wrong with a packed npm package, given its file paths relative to the package."""
    shipped = tuple(shipped_files(ROOT))
    problems = [f"missing from the packed package: {p}" for p in PACKED_REQUIRED if p not in paths]
    problems += [f"outside the shipped files: {p}" for p in sorted(paths)
                 if p not in PACKED_ALWAYS and not p.startswith(shipped)]
    return problems


def stub_targets(skills_dir: Path) -> dict[str, str]:
    """Each compatibility stub under `skills_dir` and the renamed skill it loads."""
    stubs = {}
    for stub in sorted(skills_dir.glob("*/SKILL.md")):
        found = re.search(r"Load `([^`]+)`", stub.read_text(encoding="utf-8"))
        if found:
            stubs[stub.parent.name] = found[1]
    return stubs


class PiNpmPackage(PiPackage):
    """The tarball `npm publish` would upload, unpacked and installed as a local Pi package."""

    def check_kernel_prompt(self):
        probe = self.box.root / "check-pi-kernel.mjs"
        probe.write_text(PI_KERNEL_PROMPT, encoding="utf-8")
        # Expect each shipped alias stub to expand, even if Pi fails to discover it.
        commands = [f"{alias}={target}" for alias, target in
                    stub_targets(self.box.root / "package/skills").items()]
        try:
            out = self.box.run("node", str(probe), str(pi_root(shutil.which("pi") or "pi")), *commands)
            prompt = json.loads(out)
        except (CheckFailed, json.JSONDecodeError) as exc:
            raise CheckFailed(f"kernel check could not read Pi system prompt: {exc}") from exc
        if not isinstance(prompt, str) or not prompt.strip():
            raise CheckFailed("Pi system prompt is not non-empty text")
        kernel = (self.box.root / "package/packages/agent-kernel-pi/AGENT-KERNEL.md").read_text()
        if not kernel.strip():
            raise CheckFailed("packaged kernel is empty")
        # Pi wraps each systemPromptOptions section as <name>\ncontent\n</name>.
        if f"<agent-kernel>\n{kernel}\n</agent-kernel>" not in prompt:
            raise CheckFailed("kernel section missing from Pi system prompt")
        print("  ok: kernel section present in Pi system prompt", flush=True)
        for pair in commands:
            alias, target = pair.split("=")
            print(f"  ok: /skill:{alias} expanded to the {target} redirect", flush=True)

    def install(self):
        tarball = self.box.run("npm", "pack", "--silent", "--pack-destination", str(self.box.root),
                               *self.source).strip().splitlines()[-1]
        self.box.run("tar", "xzf", str(self.box.root / tarball), "-C", str(self.box.root))
        package = self.box.root / "package"
        paths = [p.relative_to(package).as_posix() for p in package.rglob("*") if p.is_file()]
        problems = packed_problems(paths)
        if problems:
            raise CheckFailed("npm pack: " + "; ".join(problems))
        print(f"  ok: packed package holds {len(paths)} files, kernel, roles and licence", flush=True)
        self.source = [str(package)]
        super().install()


class ClaudePlugin:
    def __init__(self, box: Sandbox, source: list[str]):
        self.box = box
        self.source = source

    def install(self):
        self.box.run("claude", "plugin", "marketplace", "add", *self.source)
        self.box.run("claude", "plugin", "install", PLUGIN_ID)

    def listed(self) -> dict[str, Path]:
        installed = json.loads(self.box.run("claude", "plugin", "list", "--json"))
        # Claude Code 2.1.332+ also lists its built-in plugins; look for ours only.
        if not any(p.get("id") == PLUGIN_ID for p in installed):
            return {}
        out = self.box.run("claude", "plugin", "details", PLUGIN_ID)
        match = re.search(r"Skills \(\d+\)\s+(.*)", out)
        names = [n.strip() for n in match.group(1).split(",")] if match else []
        return {name: self.box.home / ".claude" for name in names}

    def helper(self, listed: dict[str, Path], skill: str, relpath: str) -> Path:
        return find_helper(self.box.home / ".claude" / "plugins", skill, relpath)

    def update(self):
        self.box.run("claude", "plugin", "marketplace", "update", MARKETPLACE)
        self.box.run("claude", "plugin", "update", PLUGIN_ID)

    def uninstall(self):
        self.box.run("claude", "plugin", "uninstall", PLUGIN_ID)
        self.box.run("claude", "plugin", "marketplace", "remove", MARKETPLACE)


class CodexPlugin:
    def __init__(self, box: Sandbox, source: list[str]):
        self.box = box
        self.source = source

    def install(self):
        self.box.run("codex", "plugin", "marketplace", "add", *self.source)
        self.box.run("codex", "plugin", "add", PLUGIN_ID)

    def listed(self) -> dict[str, Path]:
        # Renders the prompt Codex would send, without sending it: no login, no model call.
        out = self.box.run("codex", "debug", "prompt-input", "hi")
        names = set(re.findall(r"\bagent-concepts:([a-z0-9-]+)", out))
        return {name: self.box.home / ".codex" for name in names}

    def helper(self, listed: dict[str, Path], skill: str, relpath: str) -> Path:
        return find_helper(self.box.home / ".codex" / "plugins", skill, relpath)

    def update(self):
        # Codex has no plugin update command; installing again is the update. A Git
        # marketplace is refreshed first (a local one is read in place).
        if len(self.source) > 1:
            self.box.run("codex", "plugin", "marketplace", "upgrade", MARKETPLACE)
        self.box.run("codex", "plugin", "add", PLUGIN_ID)

    def uninstall(self):
        self.box.run("codex", "plugin", "remove", PLUGIN_ID)
        self.box.run("codex", "plugin", "marketplace", "remove", MARKETPLACE)


def check_kernel_delivered(contexts: list[str], label: str):
    """The hooks' SessionStart context, labels removed, must be the canonical kernel text."""
    kernel = KERNEL_SOURCE.read_text(encoding="utf-8")
    delivered = "".join(re.sub(r"\AAgent Kernel, part \d+ of \d+ \(sections may arrive in any order\)\n",
                               "", c) for c in contexts)
    if delivered != kernel:
        raise CheckFailed(f"{label}: SessionStart hook context is not {KERNEL_SOURCE.relative_to(ROOT)} "
                          f"({len(delivered)} vs {len(kernel)} characters)")
    print(f"  ok: {label}: SessionStart hooks deliver the kernel text", flush=True)


# Codex counts ceil(UTF-8 bytes / 4) tokens of each hook's additionalContext against that hook's
# `additionalContextLimit` (default 2,500; 0 disables); past it Codex spills the text to a file and
# keeps only a truncated preview (openai/codex codex-rs/hooks/src/output_spill.rs and
# codex-rs/utils/string/src/truncate.rs, `approx_token_count`).
CODEX_DEFAULT_CONTEXT_LIMIT = 2500


def check_context_within_limit(context: str, limit: int, label: str):
    tokens = (len(context.encode("utf-8")) + 3) // 4
    if limit and tokens > limit:
        raise CheckFailed(f"{label}: a hook's additionalContext is {tokens} approximate tokens, over its "
                          f"limit of {limit}; Codex would spill it to a file and keep a truncated preview")


def hook_contexts(box: Sandbox, commands: list[list[str]]) -> list[str]:
    contexts = []
    for command in commands:
        raw = box.run(*command)
        try:
            out = json.loads(raw or "{}")
        except ValueError as e:
            raise CheckFailed(f"hook {command} printed output that is not JSON: {raw[:200]!r}") from e
        context = out.get("hookSpecificOutput", {}).get("additionalContext")
        if context:
            contexts.append(context)
    return contexts


def session_start_hooks(root: Path) -> list[dict]:
    hooks_file = root / "hooks" / "hooks.json"
    if not hooks_file.is_file():
        raise CheckFailed(f"installed kernel plugin has no {hooks_file}")
    try:
        groups = json.loads(hooks_file.read_text(encoding="utf-8"))["hooks"].get("SessionStart", [])
    except (ValueError, KeyError, TypeError) as e:
        raise CheckFailed(f"{hooks_file} is not a hooks file with a \"hooks\" object: {e!r}") from e
    return [hook for group in groups for hook in group["hooks"] if hook["type"] == "command"]


class ClaudeKernelPlugin(ClaudePlugin):
    """`agent-kernel` from the same marketplace; its SessionStart hooks run the way Claude Code runs them."""

    def install(self):
        self.box.run("claude", "plugin", "marketplace", "add", *self.source)
        self.box.run("claude", "plugin", "install", KERNEL_PLUGIN_ID, "--scope", "user")

    def install_path(self) -> Path | None:
        installed = json.loads(self.box.run("claude", "plugin", "list", "--json"))
        paths = [p["installPath"] for p in installed if p.get("id") == KERNEL_PLUGIN_ID and "installPath" in p]
        return Path(paths[0]) if paths else None

    def check_kernel(self):
        root = self.install_path()
        if root is None:
            raise CheckFailed(f"claude plugin list has no {KERNEL_PLUGIN_ID}")
        commands = [[h["command"], *(a.replace("${CLAUDE_PLUGIN_ROOT}", str(root)) for a in h.get("args", []))]
                    for h in session_start_hooks(root)]
        self.box.env["CLAUDE_PLUGIN_ROOT"] = str(root)
        try:
            check_kernel_delivered(hook_contexts(self.box, commands), "claude-kernel")
        finally:
            del self.box.env["CLAUDE_PLUGIN_ROOT"]

    def listed(self) -> dict[str, Path]:
        return {"agent-kernel": path} if (path := self.install_path()) else {}

    def update(self):
        self.box.run("claude", "plugin", "marketplace", "update", MARKETPLACE)
        self.box.run("claude", "plugin", "update", KERNEL_PLUGIN_ID)

    def uninstall(self):
        self.box.run("claude", "plugin", "uninstall", KERNEL_PLUGIN_ID)
        self.box.run("claude", "plugin", "marketplace", "remove", MARKETPLACE)


class CodexKernelPlugin(CodexPlugin):
    """`agent-kernel` from the same marketplace; its SessionStart hook runs the way Codex runs it after trust."""

    def install(self):
        self.box.run("codex", "plugin", "marketplace", "add", *self.source)
        self.box.run("codex", "plugin", "add", KERNEL_PLUGIN_ID)

    def listed(self) -> dict[str, Path]:
        out = self.box.run("codex", "plugin", "list")
        if not re.search(rf"^{re.escape(KERNEL_PLUGIN_ID)}\s+installed", out, re.M):
            return {}
        roots = sorted((self.box.home / ".codex/plugins/cache/agent-concepts/agent-kernel").glob("*/hooks"),
                       key=lambda p: [int(n) for n in re.findall(r"\d+", p.parent.name)])
        return {"agent-kernel": roots[-1].parent} if roots else {}

    def check_kernel(self):
        root = self.listed().get("agent-kernel")
        if root is None:
            raise CheckFailed(f"codex plugin list shows no installed {KERNEL_PLUGIN_ID}")
        hooks = session_start_hooks(root)
        self.box.env["PLUGIN_ROOT"] = str(root)
        try:
            contexts = []
            for hook in hooks:
                got = hook_contexts(self.box, [["sh", "-c", hook["command"]]])
                for context in got:
                    check_context_within_limit(
                        context, hook.get("additionalContextLimit", CODEX_DEFAULT_CONTEXT_LIMIT), "codex-kernel")
                contexts += got
            check_kernel_delivered(contexts, "codex-kernel")
        finally:
            del self.box.env["PLUGIN_ROOT"]

    def update(self):
        if len(self.source) > 1:
            self.box.run("codex", "plugin", "marketplace", "upgrade", MARKETPLACE)
        self.box.run("codex", "plugin", "add", KERNEL_PLUGIN_ID)

    def uninstall(self):
        self.box.run("codex", "plugin", "remove", KERNEL_PLUGIN_ID)
        self.box.run("codex", "plugin", "marketplace", "remove", MARKETPLACE)


class NpxSkills:
    def __init__(self, box: Sandbox, source: list[str], pack: str, drop: str | None = None):
        self.box = box
        self.command = pack_command(pack, drop, *source)

    @property
    def skills_dir(self) -> Path:
        return self.box.home / ".agents" / "skills"

    def install(self):
        self.box.run(*self.command)

    def listed(self) -> dict[str, Path]:
        if not self.skills_dir.is_dir():
            return {}
        return {p.name: p for p in self.skills_dir.iterdir() if (p / "SKILL.md").is_file()}

    def helper(self, listed: dict[str, Path], skill: str, relpath: str) -> Path:
        return listed[skill] / relpath

    def update(self):
        self.box.run("skills", "update", "-g", "-y")

    def uninstall(self):
        names = self.command[self.command.index("--skill") + 1:]
        self.box.run("skills", "remove", "-g", "-a", NPX_AGENT, "-y", *names)


def check_listed(label: str, expected: set[str], listed: dict[str, Path], drop: str | None = None):
    problems = list_problems(expected, set(listed))
    if problems:
        failure = DroppedSkillMissing if drop in expected and listed.keys() == expected - {drop} else CheckFailed
        raise failure(f"{label}: installed skills differ from the expected list: " + "; ".join(problems))
    print(f"  ok: {label}: {len(listed)} skills listed, as expected", flush=True)


def skill_files(folder: Path) -> dict[str, bytes | None]:
    files = {}
    for path in folder.rglob("*"):
        relative = path.relative_to(folder)
        if "__pycache__" in relative.parts or path.is_dir():
            continue
        # Keep dangling links in the inventory so they count as leftover paths.
        files[relative.as_posix()] = path.read_bytes() if path.is_file() else None
    return files


def run_npx_upgrade(box: Sandbox, expected: set[str]):
    previous = box.root / "previous"
    for folder in ("concepts", "skills", ".claude-plugin"):
        shutil.copytree(ROOT / folder, previous / folder)
    helper = previous / "concepts" / HELPER_SKILL / "body"
    with (helper / "SKILL.md").open("a", encoding="utf-8") as skill:
        skill.write("\nPrevious release.\n")
    (helper / "retired-upgrade-probe.md").touch()
    (helper / HELPER_RELPATH).unlink()

    for label, source in (("after install", previous), ("after upgrade", ROOT)):
        agent = NpxSkills(box, [str(source)], "all")
        agent.install()
        listed = agent.listed()
        check_listed(label, expected, listed)
        for name in sorted(expected):
            body = source / "concepts" / name / "body"
            wanted = skill_files(body if body.is_dir() else source / "skills" / name)
            actual = skill_files(listed[name])
            if wanted != actual:
                paths = wanted.keys() ^ actual.keys()
                paths.update(p for p in wanted.keys() & actual.keys() if wanted[p] != actual[p])
                differences = ", ".join(f"{name}/{p}" for p in sorted(paths)[:5])
                raise CheckFailed(f"{label}: installed files differ: {differences}")


def run_method(method: str, scratch: Path, listing: dict[str, list[str]], pack: str, drop: str | None,
               ref: str | None = None):
    box = Sandbox(scratch, method)
    print(f"== {method} (HOME={box.home})", flush=True)
    if method == "npx-upgrade":
        return run_npx_upgrade(box, expected_skills(listing))
    sources = install_sources(ref)
    if method == "pi":
        agent, expected = PiPackage(box, sources["pi"]), expected_skills(listing)
    elif method == "pi-npm":
        agent, expected = PiNpmPackage(box, sources["pi-npm"]), expected_skills(listing)
    elif method == "claude":
        agent, expected = ClaudePlugin(box, sources["claude"]), expected_skills(listing)
    elif method == "codex":
        agent, expected = CodexPlugin(box, sources["codex"]), expected_skills(listing)
    elif method in ("claude-kernel", "codex-kernel"):
        agent = (ClaudeKernelPlugin if method == "claude-kernel" else CodexKernelPlugin)(
            box, sources[method.removesuffix("-kernel")])
        expected = {"agent-kernel"}
    elif method == "npx-all":
        agent, expected = NpxSkills(box, sources["npx"], "all"), expected_skills(listing)
    else:
        agent, expected = NpxSkills(box, sources["npx"], pack, drop), expected_skills(listing, pack)
    agent.install()
    if method == "pi-npm":
        agent.check_kernel_prompt()
    if method.endswith("-kernel"):
        agent.check_kernel()
    listed = agent.listed()
    check_listed("after install", expected, listed, drop if method == "npx-pack" else None)
    if PUBLISH_SKILL in listed:
        checker = agent.helper(listed, PUBLISH_SKILL, PUBLISH_RELPATH)
        if not checker.is_file():
            raise CheckFailed(f"no installed copy of {PUBLISH_SKILL}/{PUBLISH_RELPATH} at {checker}")
        print(f"  ok: publish checker present in the installed skill: {checker}", flush=True)
    if HELPER_SKILL in expected:
        helper = agent.helper(listed, HELPER_SKILL, HELPER_RELPATH)
        out = box.run(sys.executable, str(helper), "--help")
        if "usage" not in out.lower():
            raise CheckFailed(f"helper {helper} --help printed no usage")
        print(f"  ok: helper ran from the installed copy: {helper}", flush=True)
    agent.update()
    check_listed("after update", expected, agent.listed())
    agent.uninstall()
    check_listed("after uninstall", set(), agent.listed())


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--method", action="append", choices=METHODS,
                        help="install method to test (repeatable; default: all)")
    parser.add_argument("--scratch", type=Path, default=None,
                        help="parent folder for the fresh HOMEs (default: the system temp folder)")
    parser.add_argument("--ref", help=f"install from github.com/{GITHUB_REPO} at this tag or commit "
                        "instead of the local checkout")
    parser.add_argument("--pack", default=DEFAULT_PACK, help="pack tested by npx-pack")
    parser.add_argument("--drop-needed", metavar="SKILL",
                        help="install the pack without this needed skill; the test must then fail")
    parser.add_argument("--keep", action="store_true", help="keep the scratch folders")
    args = parser.parse_args(argv)
    listing = load_listing(ROOT)
    if args.pack not in packs(listing):
        parser.error(f"--pack {args.pack}: not a pack (a public skill with needed skills)")
    scratch = Path(tempfile.mkdtemp(prefix="fresh-install-", dir=args.scratch))
    failures = []
    try:
        for method in args.method or METHODS:
            try:
                run_method(method, scratch, listing, args.pack, args.drop_needed, args.ref)
            except CheckFailed as exc:
                print(f"FAIL {method}: {exc}", flush=True)
                if isinstance(exc, DroppedSkillMissing) and args.method == ["npx-pack"]:
                    return 3
                failures.append(method)
    finally:
        if not args.keep:
            shutil.rmtree(scratch, ignore_errors=True)
    print("FAILED: " + " ".join(failures) if failures else "all install methods passed", flush=True)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
