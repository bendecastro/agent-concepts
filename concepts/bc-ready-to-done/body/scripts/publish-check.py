#!/usr/bin/env python3
"""Answer the objective part of the publish policy: may this action be allowed?

Usage:
  publish-check.py --repo PATH --remote URL (--branch NAME | --tag NAME)
                   [--action NAME] [--changed-file F]...

Checks path, remote, branch or tag, and action (default git_push) against the user-owned policy at
~/.config/agent-concepts/publish.yaml and enforces self-amendment immunity (a
commit touching the policy file is never publishable by rule). The subjective
`when` conditions (agent-authored-only, after-agent-commit) remain the agent's
judgment — this script cannot see them.

Reads the policy with PyYAML; when `python3` has none, `uv` fetches it for that one read.

The policy is deliberately read from outside the repository, and there is no
in-repo fallback: a private authorization file living inside a public checkout
is one `git add -f` away from being published. Example policy:
https://github.com/bendecastro/agent-concepts/blob/master/policies/publish.example.yaml

Exit codes: 0 = rule matches, or the repo has no remote so publishing cannot
apply (verify `when` conditions yourself before publishing), 2 = no rule matches
(ask the user; if asking is impossible, do not publish).
"""

from __future__ import annotations

import argparse
import fnmatch
import os
import pickle
import shlex
import stat
import subprocess
import sys
from pathlib import Path

# Not enforced: an owner's policy may allow private action names, so an unknown one only warns.
KNOWN_ACTIONS = ("git_push", "git_push_tag", "release_promote", "package_publish",
                 "github_release", "github_issue_close")
CONFIG_HOME = Path(os.environ.get("XDG_CONFIG_HOME", "~/.config")).expanduser()
POLICY = CONFIG_HOME / "agent-concepts" / "publish.yaml"


# Pickle, not JSON: a YAML date stays a date.
READER = ("import pickle, sys, yaml; "
          "pickle.dump(yaml.safe_load(sys.stdin.buffer.read().decode()), sys.stdout.buffer)")


def norm(p: str) -> Path:
    return Path(p).expanduser().resolve()


def git(repo: Path, *args: str) -> str:
    env = os.environ.copy()
    for key in ("GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE"):
        env.pop(key, None)
    result = subprocess.run(
        ["git", "-C", repo, *args], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
        env=env, timeout=15, check=True,
    )
    return os.fsdecode(result.stdout)


def top_level(folder: Path) -> Path:
    answer = git(folder, "rev-parse", "--show-toplevel")
    if not answer.endswith("\n") or not Path(answer).is_absolute():
        raise ValueError("invalid checkout path")
    return Path(answer[:-1]).resolve()


def checkout_roots(folder: Path) -> list[Path]:
    top = top_level(folder)
    records = git(folder, "worktree", "list", "--porcelain", "-z")
    if not records.endswith("\0\0"):
        raise ValueError("incomplete worktree list")
    roots = []
    for record in records[:-2].split("\0\0"):
        name, *attributes = record.split("\0")
        path = Path(name.removeprefix("worktree "))
        if (not name.startswith("worktree ") or not path.is_absolute() or "bare" in attributes
                or not any(field.startswith("HEAD ") for field in attributes)):
            raise ValueError("invalid or bare worktree")
        roots.append(path.resolve())
    # Absorbed submodules can list a Git metadata directory instead of a checkout.
    if top not in roots or top_level(roots[0]) != roots[0]:
        raise ValueError("unverified checkout")
    return roots


def push_after_commit_clause(policy_text: str) -> str | None:
    """Return the policy's contiguous PUSH AFTER COMMIT comment block."""
    lines = policy_text.splitlines()
    start = next(
        (i for i, line in enumerate(lines)
         if line.lstrip().startswith("#") and "PUSH AFTER COMMIT:" in line),
        None,
    )
    if start is None:
        return None

    block: list[str] = []
    for line in lines[start:]:
        stripped = line.lstrip()
        if not stripped.startswith("#"):
            break
        content = stripped[1:]
        if content.startswith(" "):
            content = content[1:]
        block.append(content)
    return "\n".join(block)


def load_with_uv(policy_text: str):
    """Parse the policy in a child that uv gives PyYAML.

    It runs in the policy's folder: a uv.toml in the checked repository could otherwise
    choose where the code that answers comes from.
    """
    result = subprocess.run(
        ["uv", "run", "-q", "--no-project", "--python", sys.executable, "--with", "pyyaml",
         "python", "-I", "-c", READER],
        input=policy_text.encode(), capture_output=True, cwd=POLICY.parent, timeout=60, check=True,
    )
    return pickle.loads(result.stdout)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--remote", required=True)
    ref = ap.add_mutually_exclusive_group(required=True)
    ref.add_argument("--branch")
    ref.add_argument("--tag")
    ap.add_argument("--action", default="git_push")
    ap.add_argument("--changed-file", action="append", default=[],
                    help="repo-relative path changed by the commits to be pushed (repeatable)")
    args = ap.parse_args()
    if args.action not in KNOWN_ACTIONS:
        print(f"publish-check: unknown action {args.action!r} (known: {', '.join(KNOWN_ACTIONS)}); "
              "verdict unchanged", file=sys.stderr)
    ref_kind, ref_name, pattern_key = (
        ("tag", args.tag, "tags") if args.tag is not None else ("branch", args.branch, "branches")
    )

    try:
        if not stat.S_ISREG(POLICY.stat().st_mode):
            raise OSError("policy is not a regular file")
        policy_text = POLICY.read_text()
    except FileNotFoundError:
        print(f"ASK: no policy at {POLICY} — no rule can match; ask the user or do not publish")
        print("PUSH AFTER COMMIT clause: could not be found because the policy file is unavailable; do not infer it.")
        return 2
    except (OSError, UnicodeError):
        print(f"ASK: policy at {POLICY} could not be read — no rule can match; ask the user or do not publish")
        print("PUSH AFTER COMMIT clause: could not be found because the policy file could not be read; do not infer it.")
        return 2

    try:
        import yaml
    except ImportError:
        try:
            policy = load_with_uv(policy_text)
        except (OSError, subprocess.SubprocessError, EOFError, pickle.UnpicklingError) as error:
            print("ASK: PyYAML unavailable, cannot evaluate policy — treat as no matching rule")
            # --python: otherwise uv runs a .venv it finds in the checked repository.
            retry = ["uv", "run", "--no-config", "--no-project", "--python", sys.executable,
                     "--with", "pyyaml", "python", *sys.argv]
            print(f"To check with PyYAML, run: {shlex.join(retry)}")
            sys.stderr.write((getattr(error, "stderr", None) or b"").decode(errors="replace"))
            return 2
    else:
        policy = yaml.safe_load(policy_text)

    try:
        folder = norm(args.repo)
        roots = checkout_roots(folder)
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError):
        print("ASK: cannot verify Git checkout — do not publish")
        return 2
    repo = roots[0]

    try:
        remotes = git(folder, "remote")
    except (OSError, subprocess.SubprocessError):
        print("ASK: cannot list Git remotes — do not publish")
        return 2
    if not remotes:
        print("N/A: repo has no git remote — there is nothing to publish to, so no "
              "publish authorization is needed or granted. Leave the commits local.")
        print("If a remote is added later, this check applies again and denies by default.")
        return 0

    try:
        policy_path = POLICY.resolve(strict=True)
    except (OSError, RuntimeError):
        print("ASK: cannot resolve publish policy — do not publish")
        return 2
    own_paths = [policy_path.relative_to(root).as_posix() for root in roots
                 if policy_path.is_relative_to(root)]
    for rule in policy.get("rules", []):
        scope = rule.get("scope", {})
        paths = [norm(p) for p in scope.get("paths", [])]
        if not any(repo == p or p in repo.parents for p in paths):
            continue
        if args.remote not in scope.get("remotes", []):
            continue
        patterns = rule.get(pattern_key, [])
        # A bare string (YAML `tags: v*`) would iterate as characters, including "*"; fail closed.
        if not isinstance(patterns, list) or not any(fnmatch.fnmatch(ref_name, p) for p in patterns):
            continue
        allowed = rule.get("allow", [])
        if not isinstance(allowed, list) or args.action not in allowed:
            continue
        excluded = list(rule.get("exclude_changes_under", []))
        excluded.extend(own_paths)
        hits = [f for f in args.changed_file
                if any(f.startswith(e.rstrip("/") + "/") or f == e.rstrip("/") for e in excluded)]
        if hits:
            print(f"ASK: rule '{rule.get('id')}' matches repo/remote/{ref_kind} and action, but these changes "
                  f"are excluded from rule-based publishing: {', '.join(hits)} — "
                  "policy changes require current explicit user instruction")
            return 2
        when = ", ".join(rule.get("when", [])) or "none"
        print(f"MATCH: rule '{rule.get('id')}' allows {', '.join(allowed)} here.")
        print(f"Before pushing, verify these conditions yourself (not machine-checkable): {when}.")
        print("PUSH AFTER COMMIT clause from policy:")
        clause = push_after_commit_clause(policy_text)
        if clause is None:
            print("Could not find the PUSH AFTER COMMIT clause in the policy file; do not infer it.")
        else:
            print(clause)
        return 0

    print(f"ASK: no allow rule matches this repo/remote/{ref_kind} {ref_name!r} for action {args.action!r} — "
          "publishing requires current explicit user instruction; if asking is impossible, do not publish")
    return 2


if __name__ == "__main__":
    sys.exit(main())
