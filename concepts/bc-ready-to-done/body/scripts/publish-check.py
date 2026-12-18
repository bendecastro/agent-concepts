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

The policy is deliberately read from outside the repository, and there is no
in-repo fallback: a private authorization file living inside a public checkout
is one `git add -f` away from being published. See policies/publish.example.yaml.

Exit codes: 0 = rule matches, or the repo has no remote so publishing cannot
apply (verify `when` conditions yourself before publishing), 2 = no rule matches
(ask the user; if asking is impossible, do not publish).
"""

from __future__ import annotations

import argparse
import fnmatch
import os
import stat
import subprocess
import sys
from pathlib import Path

# Not enforced: an owner's policy may allow private action names, so an unknown one only warns.
KNOWN_ACTIONS = ("git_push", "git_push_tag", "release_promote", "package_publish",
                 "github_release", "github_issue_close")
CONFIG_HOME = Path(os.environ.get("XDG_CONFIG_HOME", "~/.config")).expanduser()
POLICY = CONFIG_HOME / "agent-concepts" / "publish.yaml"


def norm(p: str) -> Path:
    return Path(p).expanduser().resolve()


def configured_remotes(repo: Path) -> list[str] | None:
    """Remote names for repo, or None when git cannot answer.

    Asks git rather than trusting --remote: a wrong flag value must not be able
    to make a repo that does have a remote look unpublishable.
    """
    try:
        done = subprocess.run(
            ["git", "-C", str(repo), "remote"],
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            text=True,
            timeout=15,
            check=True,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return done.stdout.split()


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


def policy_path_within(repo: Path) -> str | None:
    """Repo-relative path of the policy file, if it lives inside this repo.

    Self-amendment immunity has to follow the actual file rather than a fixed
    string: the policy usually sits outside any repository, but a user may sync
    their config directory through one (via a symlink), in which case pushing
    that repo could carry a policy change.
    """
    try:
        return str(POLICY.resolve().relative_to(repo))
    except (ValueError, OSError):
        return None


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
        print("ASK: PyYAML unavailable, cannot evaluate policy — treat as no matching rule")
        return 2

    policy = yaml.safe_load(policy_text)
    repo = norm(args.repo)

    if configured_remotes(repo) == []:
        print("N/A: repo has no git remote — there is nothing to publish to, so no "
              "publish authorization is needed or granted. Leave the commits local.")
        print("If a remote is added later, this check applies again and denies by default.")
        return 0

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
        own_path = policy_path_within(repo)
        if own_path:
            excluded.append(own_path)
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
