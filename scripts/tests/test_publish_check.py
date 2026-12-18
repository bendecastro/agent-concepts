"""Exercise the bundled and compatibility CLIs using only a disposable policy."""

import json
import os
from pathlib import Path
import subprocess
import sys

import pytest
from hypothesis import HealthCheck, example, given, settings, strategies as st


ROOT = Path(__file__).resolve().parents[2]
BUNDLED = ROOT / "concepts/bc-ready-to-done/body/scripts/publish-check.py"
LEGACY = ROOT / "scripts/publish-check.py"
REMOTE = "https://example.invalid/project.git"
KNOWN_ACTIONS = ("git_push", "git_push_tag", "release_promote", "package_publish",
                 "github_release", "github_issue_close")


def unknown_action_warning(action):
    return (f"publish-check: unknown action {action!r} (known: {', '.join(KNOWN_ACTIONS)}); "
            "verdict unchanged\n")


@pytest.fixture
def policy_repo(tmp_path):
    repo = tmp_path / "repo"
    subprocess.run(["git", "init", "-q", str(repo)], check=True)
    subprocess.run(["git", "-C", str(repo), "remote", "add", "origin", REMOTE], check=True)
    config = tmp_path / "config"
    policy = config / "agent-concepts" / "publish.yaml"
    policy.parent.mkdir(parents=True)
    env = {**os.environ, "XDG_CONFIG_HOME": str(config)}
    return repo, policy, env


@pytest.mark.parametrize("entry_point", [BUNDLED, LEGACY], ids=["bundled", "legacy"])
def test_publish_check(entry_point, tmp_path, policy_repo):
    repo, policy, env = policy_repo

    def run(branch):
        return subprocess.run(
            [sys.executable, str(entry_point), "--repo", str(repo), "--remote", REMOTE,
             "--branch", branch],
            cwd=tmp_path, env=env, capture_output=True, text=True,
        )

    missing = run("main")
    assert (missing.returncode, missing.stdout, missing.stderr) == (
        2, f"ASK: no policy at {policy} — no rule can match; ask the user or do not publish\n"
        "PUSH AFTER COMMIT clause: could not be found because the policy file is unavailable; "
        "do not infer it.\n", "",
    )

    policy.write_text("# PUSH AFTER COMMIT: sample clause\n" + json.dumps({"rules": [{
        "id": "fixture", "scope": {"paths": [str(repo)], "remotes": [REMOTE]},
        "branches": ["main"], "allow": ["git_push"], "when": ["agent-authored-only"],
    }]}), encoding="utf-8")
    match = run("main")
    assert (match.returncode, match.stdout, match.stderr) == (
        0, "MATCH: rule 'fixture' allows git_push here.\n"
        "Before pushing, verify these conditions yourself (not machine-checkable): agent-authored-only.\n"
        "PUSH AFTER COMMIT clause from policy:\nPUSH AFTER COMMIT: sample clause\n", "",
    )

    no_match = run("other")
    assert (no_match.returncode, no_match.stdout, no_match.stderr) == (
        2, "ASK: no allow rule matches this repo/remote/branch 'other' for action 'git_push' — "
        "publishing requires current "
        "explicit user instruction; if asking is impossible, do not publish\n", "",
    )


@pytest.mark.parametrize("entry_point", [BUNDLED, LEGACY], ids=["bundled", "legacy"])
def test_publish_check_distinguishes_missing_policy_from_missing_pyyaml(entry_point, tmp_path, policy_repo):
    repo, policy, env = policy_repo
    (tmp_path / "yaml.py").write_text('raise ImportError("PyYAML hidden by test")\n', encoding="utf-8")
    env["PYTHONPATH"] = str(tmp_path)

    outcomes = []
    for policy_exists in (False, True):
        if policy_exists:
            policy.write_text('{"rules": []}', encoding="utf-8")
        result = subprocess.run(
            [sys.executable, str(entry_point), "--repo", str(repo), "--remote", REMOTE,
             "--branch", "main"],
            cwd=tmp_path, env=env, capture_output=True, text=True,
        )
        outcomes.append((result.returncode, result.stdout.splitlines()[0], result.stderr))

    assert outcomes == [
        (2, f"ASK: no policy at {policy} — no rule can match; ask the user or do not publish", ""),
        (2, "ASK: PyYAML unavailable, cannot evaluate policy — treat as no matching rule", ""),
    ]


@pytest.mark.parametrize("entry_point", [BUNDLED, LEGACY], ids=["bundled", "legacy"])
@pytest.mark.parametrize("obstruction", ["denied", "directory", "symlink-loop", "invalid-utf8"])
def test_publish_check_refuses_unreadable_policy(entry_point, obstruction, tmp_path, policy_repo):
    repo, policy, env = policy_repo
    if obstruction == "denied":
        policy.write_text('{"rules": []}', encoding="utf-8")
        policy.parent.chmod(0o600)  # No directory search permission to stat or open the policy.
    elif obstruction == "directory":
        policy.mkdir()
    elif obstruction == "symlink-loop":
        policy.symlink_to(policy.name)
    else:
        policy.write_bytes(b"\xff")

    try:
        if obstruction == "denied" and os.access(policy.parent, os.X_OK):
            pytest.skip("effective user can bypass directory search permissions")
        result = subprocess.run(
            [sys.executable, str(entry_point), "--repo", str(repo), "--remote", REMOTE,
             "--branch", "main"],
            cwd=tmp_path, env=env, capture_output=True, text=True,
        )
    finally:
        if obstruction == "denied":
            policy.parent.chmod(0o700)

    assert (result.returncode, result.stdout, result.stderr) == (
        2, f"ASK: policy at {policy} could not be read — no rule can match; ask the user or do not publish\n"
        "PUSH AFTER COMMIT clause: could not be found because the policy file could not be read; "
        "do not infer it.\n", "",
    )


@pytest.fixture(params=[BUNDLED, LEGACY], ids=["bundled", "legacy"])
def check_release(request, tmp_path, policy_repo):
    repo, policy, env = policy_repo

    def run(tag, action, **rule):
        policy.write_text(json.dumps({"rules": [{
            "id": "release", "scope": {"paths": [str(repo)], "remotes": [REMOTE]}, **rule,
        }]}), encoding="utf-8")
        return subprocess.run(
            [sys.executable, str(request.param), "--repo", str(repo), "--remote", REMOTE,
             "--tag", tag, "--action", action],
            cwd=tmp_path, env=env, capture_output=True, text=True,
        )

    return run


def test_publish_check_matches_release_tag(check_release):
    result = check_release("v1.2.3", "git_push_tag", tags=["v*"], allow=["git_push_tag"])
    assert result.returncode == 0, result.stderr
    assert result.stdout.startswith("MATCH: rule 'release'")


def test_publish_check_rejects_tag_outside_glob(check_release):
    result = check_release("foo", "git_push_tag", tags=["v*"], allow=["git_push_tag"])
    assert (result.returncode, result.stderr) == (2, "")
    assert result.stdout.startswith("ASK: no allow rule matches")


def test_publish_check_rejects_tag_glob_written_as_a_plain_string(check_release):
    # YAML `tags: v*` without brackets is a string; iterating it would yield the pattern "*".
    result = check_release("foo", "git_push_tag", tags="v*", allow=["git_push_tag"])
    assert (result.returncode, result.stderr) == (2, "")
    assert result.stdout.startswith("ASK: no allow rule matches")


def test_publish_check_rejects_tag_with_only_branch_rule(check_release):
    result = check_release("v1.2.3", "git_push_tag", branches=["v*"], allow=["git_push_tag"])
    assert (result.returncode, result.stderr) == (2, "")
    assert result.stdout.startswith("ASK: no allow rule matches")


def test_publish_check_rejects_action_not_in_allow(check_release):
    result = check_release("v1.2.3", "release_promote", tags=["v*"], allow=["git_push_tag"])
    assert (result.returncode, result.stderr) == (2, "")
    assert result.stdout.startswith("ASK: no allow rule matches")


# Each example rewrites the only policy file; the disposable repo is read-only after setup.
@settings(deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(
    prefix=st.sampled_from(["v", "r"]),
    action=st.sampled_from(["git_push_tag", "release_promote", "package_publish",
                            "github_release", "push"]),
    allow=st.sets(st.sampled_from(["git_push_tag", "release_promote", "package_publish",
                                   "github_release", "push"])).map(sorted),
)
@example(prefix="v", action="git_push_tag", allow=[])
@example(prefix="v", action="push", allow=["push"])
def test_publish_check_match_requires_tag_glob_and_allowed_action(check_release, prefix, action, allow):
    result = check_release(f"{prefix}1.2.3", action, tags=["v*"], allow=allow)
    matches = prefix == "v" and action in allow
    stderr = "" if action in KNOWN_ACTIONS else unknown_action_warning(action)
    assert (result.returncode, result.stderr) == (0 if matches else 2, stderr)
    assert result.stdout.startswith("MATCH:" if matches else "ASK: no allow rule matches")


@pytest.mark.parametrize("entry_point", [BUNDLED, LEGACY], ids=["bundled", "legacy"])
def test_publish_check_warns_on_unknown_action_without_changing_verdict(entry_point, tmp_path, policy_repo):
    repo, policy, env = policy_repo

    def run(action):
        return subprocess.run(
            [sys.executable, str(entry_point), "--repo", str(repo), "--remote", REMOTE,
             "--branch", "main", "--action", action],
            cwd=tmp_path, env=env, capture_output=True, text=True,
        )

    missing = run("git_pushh")
    assert (missing.returncode, missing.stderr) == (2, unknown_action_warning("git_pushh"))
    assert missing.stdout.startswith(f"ASK: no policy at {policy}")

    policy.write_text(json.dumps({"rules": [{
        "id": "fixture", "scope": {"paths": [str(repo)], "remotes": [REMOTE]},
        "branches": ["main"], "allow": ["git_push"],
    }]}), encoding="utf-8")
    ask = run("git_pushh")
    assert (ask.returncode, ask.stdout, ask.stderr) == (
        2, "ASK: no allow rule matches this repo/remote/branch 'main' for action 'git_pushh' — "
        "publishing requires current explicit user instruction; if asking is impossible, do not publish\n",
        unknown_action_warning("git_pushh"),
    )
