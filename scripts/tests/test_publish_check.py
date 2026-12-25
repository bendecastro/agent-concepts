"""Exercise the bundled and compatibility CLIs using only a disposable policy."""

import json
import os
import shlex
import shutil
import site
import subprocess
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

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


def git(env, *args):
    subprocess.run(["git", *args], env=env, check=True, capture_output=True)


@pytest.fixture
def policy_repo(tmp_path):
    with TemporaryDirectory(dir=tmp_path) as home:
        repo = Path(home) / "repo"
        policy = Path(home) / "config/agent-concepts/publish.yaml"
        policy.parent.mkdir(parents=True)
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        env.update(HOME=home, XDG_CONFIG_HOME=str(policy.parents[1]), GIT_CONFIG_NOSYSTEM="1")
        # Changing HOME must not hide a user-site installation of PyYAML.
        env["PYTHONUSERBASE"] = site.getuserbase()
        git(env, "init", "-q", repo)
        git(env, "-C", repo, "remote", "add", "origin", REMOTE)
        yield repo, policy, env


MATCH = (0, "MATCH: rule 'work' allows git_push here.\n"
         "Before pushing, verify these conditions yourself (not machine-checkable): none.\n"
         "PUSH AFTER COMMIT clause from policy:\n"
         "Could not find the PUSH AFTER COMMIT clause in the policy file; do not infer it.\n", "")


def write_policy(policy, scope, **fields):
    policy.write_text(json.dumps({"rules": [{
        "id": "work", "scope": {"paths": [str(scope)], "remotes": [REMOTE]},
        "branches": ["main"], "allow": ["git_push"], **fields,
    }]}))


@pytest.fixture
def linked(policy_repo):
    repo, policy, env = policy_repo
    git(env, "-C", repo, "-c", "user.name=Test", "-c", "user.email=test@example.invalid",
        "commit", "-qm", "initial", "--allow-empty")
    link = repo.parent / "outside link"
    git(env, "-C", repo, "worktree", "add", "-qb", "topic", link)
    write_policy(policy, repo)
    return link


@pytest.fixture(params=[BUNDLED, LEGACY], ids=["bundled", "legacy"])
def check(request, policy_repo):
    repo, policy, env = policy_repo

    def run(folder, *args, remote=REMOTE, ref=("--branch", "main"), cwd=repo.parent):
        result = subprocess.run(
            [sys.executable, request.param, "--repo", folder, "--remote", remote, *ref, *args],
            env=env, cwd=cwd, text=True, capture_output=True,
        )
        return result.returncode, result.stdout, result.stderr

    return run


def test_main_scope_follows_registered_checkout(check, linked, policy_repo):
    repo, policy, env = policy_repo
    detached = repo.parent / "bare\ncheckout "
    git(env, "-C", repo, "worktree", "add", "-q", "--detach", detached)
    sub = linked / "sub"
    sub.mkdir()
    alias = repo.parent / "alias"
    alias.symlink_to(sub)
    for folder in (repo, linked, detached, sub, alias, "alias", "~/alias"):
        assert check(folder) == MATCH
    moved = repo.parent / "moved"
    git(env, "-C", repo, "worktree", "move", linked, moved)
    assert check(moved) == MATCH
    assert check(linked) == IDENTITY_ASK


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
    hide_pyyaml(env, repo.parent)
    only_git_on_path(env, repo.parent)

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


IDENTITY_ASK = (2, "ASK: cannot verify Git checkout — do not publish\n", "")


@pytest.mark.parametrize("layout", ["plain", "copied", "bare", "bare-link", "submodule", "submodule-link"])
def test_unverified_checkout(check, linked, policy_repo, layout):
    repo, policy, env = policy_repo
    folder = repo.parent / "candidate"
    write_policy(policy, repo.parent)
    if layout in ("plain", "copied"):
        folder.mkdir()
        if layout == "copied":
            (folder / ".git").write_bytes((linked / ".git").read_bytes())
    elif layout.startswith("bare"):
        git(env, "clone", "--bare", repo, folder)
        if layout == "bare-link":
            git(env, "-C", folder, "worktree", "add", "--detach", repo.parent / "child")
            folder = repo.parent / "child"
    else:
        git(env, "-C", repo, "-c", "protocol.file.allow=always", "submodule", "add", linked, "sub")
        folder = repo / "sub"
        write_policy(policy, repo)
        if layout == "submodule-link":
            git(env, "-C", folder, "worktree", "add", "--detach", repo.parent / "child")
            folder = repo.parent / "child"
    assert check(folder) == IDENTITY_ASK


def intercept_git(env, code):
    # Fault only the external command; keep other Git queries real.
    home = Path(env["HOME"])
    (home / "sitecustomize.py").write_text('''
import os, subprocess
original = subprocess.run
def run(argv, **kwargs):
    if argv[0] == "git":
        command = argv[3]
''' + code + '''
    return original(argv, **kwargs)
subprocess.run = run
''')
    env["PYTHONPATH"] = str(home)


@pytest.mark.parametrize("command, fault", [
    (command, fault) for command in ("rev-parse", "worktree", "remote")
    for fault in ("exit", "timeout", "missing")
] + [
    (command, fault) for command in ("rev-parse", "worktree")
    for fault in ("empty", "truncated", "invalid")
])
def test_failed_git_query(check, policy_repo, command, fault):
    repo, policy, env = policy_repo
    write_policy(policy, repo)
    env.update(COMMAND=command, FAULT=fault)
    intercept_git(env, r'''
        if command == os.environ["COMMAND"]:
            fault = os.environ["FAULT"]
            if fault == "exit":
                raise subprocess.CalledProcessError(1, argv)
            if fault == "timeout":
                raise subprocess.TimeoutExpired(argv, 15)
            if fault == "missing":
                raise FileNotFoundError()
            result = original(argv, **kwargs)
            if fault == "empty":
                result.stdout = b""
            elif fault == "truncated":
                result.stdout = result.stdout[:-1]
            else:
                result.stdout = (result.stdout.replace(b"worktree ", b"") if command == "worktree"
                                 else b"repo\n")
            return result
''')
    if command == "remote":
        assert check(repo) == (2, "ASK: cannot list Git remotes — do not publish\n", "")
    else:
        assert check(repo) == IDENTITY_ASK


NO_REMOTE = (0, "N/A: repo has no git remote — there is nothing to publish to, so no "
             "publish authorization is needed or granted. Leave the commits local.\n"
             "If a remote is added later, this check applies again and denies by default.\n", "")


@pytest.mark.parametrize("foreign_remote", [False, True])
def test_git_environment_cannot_redirect_queries(check, linked, policy_repo, foreign_remote):
    repo, policy, env = policy_repo
    other = repo.parent / "foreign"
    git(env, "init", "-q", other)
    if foreign_remote:
        git(env, "-C", other, "remote", "add", "origin", REMOTE)
        git(env, "-C", repo, "remote", "remove", "origin")
    variables = {"GIT_DIR": str(other / ".git"), "GIT_WORK_TREE": str(other),
                 "GIT_COMMON_DIR": str(other / ".git"), "GIT_INDEX_FILE": str(other / ".git/index")}
    intercept_git(env, '''
        inherited = kwargs.get("env", os.environ)
        assert not {"GIT_DIR", "GIT_WORK_TREE", "GIT_COMMON_DIR", "GIT_INDEX_FILE"}.intersection(inherited)
''')
    individual = [{k: v} for k, v in variables.items()]
    for overrides in individual + [variables]:
        env.update(overrides)
        assert check(linked) == (NO_REMOTE if foreign_remote else MATCH)
        for name in overrides:
            del env[name]


def excluded(*paths):
    return (2, "ASK: rule 'work' matches repo/remote/branch and action, but these changes "
            f"are excluded from rule-based publishing: {', '.join(paths)} — "
            "policy changes require current explicit user instruction\n", "")


@pytest.mark.parametrize("location", ["main", "link", "sibling", "nested"])
def test_policy_excluded_across_all_checkouts(check, linked, policy_repo, location):
    repo, policy, env = policy_repo
    sibling = (repo if location == "nested" else repo.parent) / "sibling"
    git(env, "-C", repo, "worktree", "add", "--detach", sibling)
    roots = {"main": repo, "link": linked, "sibling": sibling}
    target = roots.get(location, sibling) / "config/publish.yaml"
    target.parent.mkdir()
    policy.rename(target)
    policy.symlink_to(target)
    paths = ["config/publish.yaml"]
    if location == "nested":
        paths.append("sibling/config/publish.yaml")
    for folder in roots.values():
        assert check(folder, "--changed-file", "ordinary") == MATCH
        for path in paths:
            assert check(folder, "--changed-file", path) == excluded(path)


def test_policy_disappears_after_read(check, linked, policy_repo):
    repo, policy, env = policy_repo
    intercept_git(env, '''
        if command == "remote":
            os.unlink(os.path.join(os.environ["XDG_CONFIG_HOME"], "agent-concepts", "publish.yaml"))
''')
    assert check(linked) == (2, "ASK: cannot resolve publish policy — do not publish\n", "")


def no_match(kind="branch", name="main", action="git_push"):
    return (2, f"ASK: no allow rule matches this repo/remote/{kind} {name!r} for action {action!r} — "
            "publishing requires current explicit user instruction; if asking is impossible, do not publish\n", "")


def test_scope_uses_only_main_root(check, linked, policy_repo):
    repo, policy, env = policy_repo
    clone = repo.parent / "repo-other"
    git(env, "clone", repo, clone)
    git(env, "-C", clone, "remote", "set-url", "origin", REMOTE)
    nested = repo / "nested"
    git(env, "clone", repo, nested)
    for scope, pair, outside in [(repo, MATCH, no_match()), (linked, no_match(), no_match()),
                                 (repo.parent, MATCH, MATCH)]:
        write_policy(policy, scope)
        for folder in (repo, linked, nested):
            assert check(folder) == pair
        assert check(clone) == outside


# Restore the registration between examples, including on an assertion failure.
@settings(deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(suffix=st.text(alphabet=" abc.\n\t漢'\\", max_size=20))
@example(suffix="\n")
def test_move_refreshes_registration(check, linked, policy_repo, suffix):
    repo, policy, env = policy_repo
    moved = repo.parent / ("moved" + suffix)
    git(env, "-C", repo, "worktree", "move", linked, moved)
    try:
        assert check(moved) == MATCH
    finally:
        git(env, "-C", repo, "worktree", "move", moved, linked)


def test_linked_rule_filters(check, linked, policy_repo):
    repo, policy, env = policy_repo
    assert check(linked, ref=("--tag", "main")) == no_match("tag")
    write_policy(policy, repo, tags=["v*"])
    assert check(linked) == MATCH
    assert check(linked, ref=("--tag", "v1")) == MATCH
    assert check(linked, ref=("--branch", "v1")) == no_match("branch", "v1")
    assert check(linked, ref=("--tag", "other")) == no_match("tag", "other")
    assert check(linked, remote="other") == no_match()
    assert check(linked, "--action", "git_push_tag") == no_match(action="git_push_tag")
    write_policy(policy, repo, allow="git_push")
    assert check(linked) == no_match()


def test_linked_exclusions_stop_at_first_matching_rule(check, linked, policy_repo):
    repo, policy, env = policy_repo
    rule = json.loads(policy.read_text())["rules"][0]
    policy.write_text(json.dumps({"rules": [dict(rule, exclude_changes_under=["docs/", "file"]), rule]}))
    assert check(linked, "--changed-file=docs-old") == MATCH
    assert check(linked, "--changed-file", "file", "--changed-file", "docs/page",
                 "--changed-file", "docs") == excluded("file", "docs/page", "docs")


@pytest.fixture
def uv_calls(policy_repo):
    """Put a fake `uv` on PATH that runs the reader with this Python; return its logged calls."""
    repo, policy, env = policy_repo
    log = repo.parent / "uv-calls"
    only_git_on_path(env, repo.parent)
    fake_uv(repo.parent, f"""
import json, os
with open({str(log)!r}, "a") as out:
    out.write(json.dumps([sys.argv[1:], os.getcwd()]) + "\\n")
os.environ.pop("PYTHONPATH")  # what -I does; -I would also hide a user-site PyYAML
reader = [arg for arg in sys.argv[sys.argv.index("python") + 1:] if arg != "-I"]
os.execv(sys.executable, [sys.executable, *reader])
""")
    return lambda: [json.loads(line) for line in log.read_text().splitlines()] if log.exists() else []


def only_git_on_path(env, home):
    (home / "bin").mkdir()
    (home / "bin/git").symlink_to(shutil.which("git"))
    env["PATH"] = str(home / "bin")


def fake_uv(home, code):
    uv = home / "bin/uv"
    uv.write_text(f"#!{sys.executable}\nimport sys\n{code}")
    uv.chmod(0o755)


def hide_pyyaml(env, home):
    (home / "yaml.py").write_text('raise ImportError("PyYAML hidden by test")\n')
    env["PYTHONPATH"] = str(home)


# Every answer main() can give once the policy is read.
@pytest.mark.parametrize("case, code, answer", [
    ("match", 0, "MATCH: rule 'work'"),
    ("date id", 0, "MATCH: rule '2026-12-25'"),
    ("no rule", 2, "ASK: no allow rule matches"),
    ("excluded", 2, "ASK: rule 'work' matches"),
    ("unknown action", 2, "ASK: no allow rule matches"),
    ("no remote", 0, "N/A: repo has no git remote"),
    ("remotes unlisted", 2, "ASK: cannot list Git remotes"),
    ("policy gone", 2, "ASK: cannot resolve publish policy"),
    ("no checkout", 2, "ASK: cannot verify Git checkout"),
])
def test_same_answer_without_pyyaml(check, policy_repo, uv_calls, case, code, answer):
    repo, policy, env = policy_repo
    rule = "2026-12-25" if case == "date id" else "work"
    text = (f"# PUSH AFTER COMMIT: clause é\nrules:\n- id: {rule}\n"
            f"  scope: {{paths: [{json.dumps(str(repo))}], remotes: [{REMOTE}]}}\n"
            "  branches: [main]\n  allow: [git_push]\n  when: [größe]\n")
    if case == "no remote":
        git(env, "-C", repo, "remote", "remove", "origin")
    if case == "remotes unlisted":
        intercept_git(env, """
        if command == "remote":
            raise FileNotFoundError()
""")
    if case == "policy gone":
        intercept_git(env, """
        if command == "remote":
            os.unlink(os.path.join(os.environ["XDG_CONFIG_HOME"], "agent-concepts", "publish.yaml"))
""")
    args = {"no rule": ["--branch", "other"], "excluded": ["--changed-file", "docs/page"],
            "unknown action": ["--action", "teleport"]}.get(case, [])
    if case == "excluded":
        text += "  exclude_changes_under: [docs]\n"

    def ask():
        policy.write_text(text, encoding="utf-8")
        return check(repo.parent if case == "no checkout" else repo, *args)

    direct = ask()
    assert (direct[0], direct[1][:len(answer)]) == (code, answer)
    assert uv_calls() == []
    hide_pyyaml(env, repo.parent)
    assert ask() == direct
    assert len(uv_calls()) == 1


def test_uv_ignores_settings_of_the_checked_repository(check, linked, policy_repo, uv_calls):
    repo, policy, env = policy_repo
    (repo / "uv.toml").write_text('index-url = "https://example.invalid/simple"\n')
    hide_pyyaml(env, repo.parent)
    assert check(repo, cwd=repo) == MATCH
    [(args, folder)] = uv_calls()
    assert Path(folder) == policy.parent.resolve()
    assert "--no-project" in args and "-I" in args
    assert args[args.index("--python") + 1] == sys.executable


@pytest.mark.parametrize("fault", ["missing", "exit 1", "exit 2", "no value", "invalid policy"])
def test_asks_and_names_the_command_when_uv_cannot_help(check, policy_repo, uv_calls, fault):
    repo, policy, env = policy_repo
    write_policy(policy, repo)
    error = ""
    if fault == "missing":
        (repo.parent / "bin/uv").unlink()
    elif fault == "invalid policy":
        policy.write_text("rules: [")
        error = "yaml.parser.ParserError"
    else:
        error = "" if fault == "no value" else "uv: no network\n"
        fake_uv(repo.parent, f"sys.stderr.write({error!r}); sys.exit({fault[5:] if error else 0})")
    hide_pyyaml(env, repo.parent)
    code, out, err = check(repo, "--changed-file", "a b")
    ask, command = out.splitlines()
    assert (code, ask) == (
        2, "ASK: PyYAML unavailable, cannot evaluate policy — treat as no matching rule")
    # Without --python, uv would run a .venv it finds in the checked repository.
    prefix = ("To check with PyYAML, run: uv run --no-config --no-project "
              f"--python {shlex.quote(sys.executable)} --with pyyaml python ")
    assert command.startswith(prefix)
    script, *args = shlex.split(command.removeprefix(prefix))
    assert Path(script).samefile(BUNDLED) or Path(script).samefile(LEGACY)
    assert args == ["--repo", str(repo), "--remote", REMOTE, "--branch", "main", "--changed-file", "a b"]
    assert error in err if error else err == ""
