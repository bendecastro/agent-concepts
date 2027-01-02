"""pi_sandbox.py: masks the harness's global instruction files and checks the system prompt before a run.

Only the Pi process is faked: FAKE_PI loads instruction files the way Pi 1.6.1 does
(agent-dir AGENTS.md and APPEND_SYSTEM.md, the project's AGENTS.md unless -nc) and
reports them in an RPC system message. The bwrap masks are real.
"""
import json
import os
import shutil
import signal
import subprocess
import sys
import time
from pathlib import Path

import pytest

SCRIPTS = Path(__file__).resolve().parents[1]
HELPER = SCRIPTS / "pi_sandbox.py"
sys.path.insert(0, str(SCRIPTS))
import pi_sandbox  # noqa: E402

FAKE_PI = r'''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
args = sys.argv[1:]
agent = Path(os.environ["HOME"]) / ".pi/agent"
def text(path):
    return path.read_text() if path.is_file() else ""
context = text(agent / "AGENTS.md")
if "-nc" not in args:
    context += text(Path.cwd() / "AGENTS.md")
if "--mode" not in args:
    Path("ran.txt").write_text(" ".join(args) + "\n" + context + text(agent / "APPEND_SYSTEM.md"))
    sys.exit(0)
sys.stdin.readline()
print(json.dumps({"type": "message_start", "message": {"role": "system", "sections": {
    "addendum": text(agent / "APPEND_SYSTEM.md"),
    "project_context": "<project_context>" + context + "</project_context>"}}}), flush=True)
sys.stdin.readline()
'''

needs_bwrap = pytest.mark.skipif(shutil.which("bwrap") is None, reason="bwrap not installed")


@pytest.fixture
def sandbox(tmp_path, monkeypatch):
    home, project = tmp_path / "home", tmp_path / "project"
    (home / ".pi/agent").mkdir(parents=True)
    (home / ".pi/agent/AGENTS.md").write_text("Use xx-private-tool for tests.\n")
    (home / ".pi/agent/APPEND_SYSTEM.md").write_text("Ask examplehost first.\n")
    (home / ".config/agent-concepts").mkdir(parents=True)
    (home / ".config/agent-concepts/personal-terms.txt").write_text("xx-private-tool\nexamplehost\n")
    (home / ".agents/skills/private-skill").mkdir(parents=True)
    project.mkdir()
    subprocess.run(["git", "init", "-q", str(project)], check=True)
    (project / "AGENTS.md").write_text("# Project rules\n\nRun make check.\n")
    fake = tmp_path / "fake-pi"
    fake.write_text(FAKE_PI)
    fake.chmod(0o755)
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.delenv("AGENT_CONCEPTS_PERSONAL_TERMS", raising=False)
    monkeypatch.delenv("PI_CODING_AGENT_DIR", raising=False)
    monkeypatch.chdir(project)
    return project, fake


def run_helper(fake, *args):
    return subprocess.run([sys.executable, str(HELPER), *args, "--", str(fake), "-p", "go"],
                          capture_output=True, text=True, timeout=60)


def test_check_fails_when_a_global_instruction_file_leaks(sandbox, monkeypatch):
    project, fake = sandbox
    monkeypatch.setattr(pi_sandbox, "sandboxed", lambda command, cwd: (list(command), []))
    problems, _ = pi_sandbox.check_system_prompt([str(fake), "-p", "go"], str(project))
    assert problems == ["personal term in system prompt: 'examplehost'",
                        "personal term in system prompt: 'xx-private-tool'"]


@needs_bwrap
def test_default_masks_global_files_keeps_project_file_and_runs(sandbox):
    project, fake = sandbox
    result = run_helper(fake, "--prompt-out", "prompt.json")
    assert result.returncode == 0, result.stderr
    ran = (project / "ran.txt").read_text()
    assert ran.splitlines()[0] == "-p go"
    assert "Run make check." in ran and "xx-private-tool" not in ran and "examplehost" not in ran
    assert "Run make check." in json.loads((project / "prompt.json").read_text())["project_context"]


@needs_bwrap
def test_check_fails_with_no_context_files_in_a_project_that_has_agents_md(sandbox):
    project, fake = sandbox
    result = subprocess.run([sys.executable, str(HELPER), "--", str(fake), "-nc", "-p", "go"],
                            capture_output=True, text=True, timeout=60)
    assert result.returncode == 3
    assert f"project instructions did not load: {project / 'AGENTS.md'}" in result.stderr
    assert not (project / "ran.txt").exists()


@needs_bwrap
def test_check_only_does_not_run_and_absent_denylist_is_noted(sandbox):
    project, fake = sandbox
    (Path(os.environ["HOME"]) / ".config/agent-concepts/personal-terms.txt").unlink()
    result = run_helper(fake, "--check-only")
    assert result.returncode == 0, result.stderr
    assert "personal-term check skipped" in result.stderr
    assert not (project / "ran.txt").exists()


def test_mask_plan_resolves_symlinks_and_skips_absent_files(sandbox, tmp_path):
    project, _ = sandbox
    agent = Path(os.environ["HOME"]) / ".pi/agent"
    real = tmp_path / "synced-agents.md"
    real.write_text("x")
    (agent / "AGENTS.md").unlink()
    (agent / "AGENTS.md").symlink_to(real)
    files, dirs = pi_sandbox.mask_plan(str(project))
    assert files == sorted([str(real), str(agent / "APPEND_SYSTEM.md")])
    assert str(Path(os.environ["HOME"]) / ".agents/skills") in dirs


# --fresh-home: Pi runs with HOME set to a temporary folder holding only one provider's auth.

from hypothesis import example, given, settings, HealthCheck, strategies as st  # noqa: E402


@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(text=st.text(alphabet=st.characters(blacklist_categories=("Cs",), blacklist_characters="/<>"), max_size=30))
@example(text='"quoted" \\ résumé\n')
@example(text="")
def test_checked_run_redacts_host_paths_only_in_the_saved_prompt(tmp_path, monkeypatch, text):
    home = tmp_path / 'host "home"'
    real_agent = home / "synced" / "agent"
    real_agent.mkdir(parents=True, exist_ok=True)
    agent = home / ".pi" / "agent"
    agent.parent.mkdir(exist_ok=True)
    if not agent.is_symlink():
        agent.symlink_to(real_agent)
    project = tmp_path / "project"
    if not project.exists():
        subprocess.run(["git", "init", "-q", str(project)], check=True)
    instructions = f"Use {real_agent}/rules.md and {agent}/config.json."
    (project / "AGENTS.md").write_text(instructions, encoding="utf-8")
    sections = {
        "project_context": instructions,
        "extra": [text, {f"{home}/file": f"{agent} and {real_agent} and {home}"}],
    }
    monkeypatch.setenv("HOME", str(home))
    monkeypatch.delenv("PI_CODING_AGENT_DIR", raising=False)
    monkeypatch.setattr(pi_sandbox, "read_system_sections", lambda *_: sections)
    output = tmp_path / "prompt.json"

    assert pi_sandbox.checked_run(["pi"], project, True, output, pattern=None) == 0
    assert json.loads(output.read_text(encoding="utf-8")) == {
        "project_context": "Use <home>/.pi/agent/rules.md and <home>/.pi/agent/config.json.",
        "extra": [text, {"<home>/file": "<home>/.pi/agent and <home>/.pi/agent and <home>"}],
    }

ENV_PI = r'''#!/usr/bin/env python3
import json, os, sys
from pathlib import Path
home = Path(os.environ["HOME"])
files = sorted(str(p.relative_to(home)) for p in home.rglob("*") if p.is_file())
if "--mode" in sys.argv:
    sys.stdin.readline()
    print(json.dumps({"type": "message_start", "message": {"role": "system", "sections": {
        "project_context": (Path.cwd() / "AGENTS.md").read_text()}}}), flush=True)
    sys.stdin.readline()
    sys.exit(0)
auth = home / ".pi/agent/auth.json"
Path("ran.json").write_text(json.dumps({
    "files": files, "auth": json.loads(auth.read_text()), "mode": oct(auth.stat().st_mode & 0o777),
    "env": {k: v for k, v in os.environ.items() if k == "HOME" or k.startswith("PI_")}}))
'''

provider_names = st.text(alphabet="abcdefghijklmnopqrstuvwxyz-", min_size=1, max_size=12)


@pytest.fixture
def fresh(sandbox, tmp_path, monkeypatch):
    project, _ = sandbox
    agent = Path(os.environ["HOME"]) / ".pi/agent"
    (agent / "settings.json").write_text('{"defaultModel": "host"}')
    (agent / "agents").mkdir()
    (agent / "auth.json").write_text(json.dumps({"anthropic": {"key": "a"}, "openai": {"key": "o"}}))
    fake = tmp_path / "env-pi"
    fake.write_text(ENV_PI)
    fake.chmod(0o755)
    scratch = tmp_path / "tmpdir"
    scratch.mkdir()
    monkeypatch.setenv("TMPDIR", str(scratch))
    monkeypatch.setenv("PI_CODING_AGENT_DIR", str(agent))
    monkeypatch.setenv("PI_SUBAGENT_DEPTH", "1")
    return project, fake, scratch


def run_fresh(fake, *args, model="anthropic/claude-x"):
    return subprocess.run([sys.executable, str(HELPER), "--fresh-home", *args, "--",
                           str(fake), "-p", "--model", model, "go"],
                          capture_output=True, text=True, timeout=60)


def test_resolve_provider_from_flag_or_model_argument():
    assert pi_sandbox.resolve_provider(["pi", "--model", "openai/gpt"], "anthropic") == "anthropic"
    assert pi_sandbox.resolve_provider(["pi", "--model", "openai/gpt-5"], None) == "openai"
    assert pi_sandbox.resolve_provider(["pi", "--model=google/gem/x"], None) == "google"
    assert pi_sandbox.resolve_provider(["pi", "--model", "bare"], None) is None
    assert pi_sandbox.resolve_provider(["pi", "-p", "go"], None) is None


@given(provider=provider_names, model=st.text(alphabet="abc-.0123456789/", min_size=1, max_size=10),
       equals=st.booleans())
def test_resolve_provider_takes_the_part_before_the_first_slash(provider, model, equals):
    spec = f"{provider}/{model}"
    command = ["pi", f"--model={spec}"] if equals else ["pi", "--model", spec]
    assert pi_sandbox.resolve_provider(command, None) == provider


@settings(suppress_health_check=[HealthCheck.function_scoped_fixture], max_examples=30)
@given(auth=st.dictionaries(provider_names, st.dictionaries(st.text(max_size=5), st.text(max_size=5)),
                            min_size=1, max_size=5),
       data=st.data())
def test_fresh_home_holds_only_the_chosen_provider_auth(tmp_path, auth, data):
    provider = data.draw(st.sampled_from(sorted(auth)))
    auth_path = tmp_path / "auth.json"
    auth_path.write_text(json.dumps(auth))
    before = set(tmp_path.iterdir())
    with pi_sandbox.fresh_home(auth_path, provider, parent=tmp_path) as home:
        written = Path(home) / ".pi/agent/auth.json"
        assert json.loads(written.read_text()) == {provider: auth[provider]}
        assert written.stat().st_mode & 0o777 == 0o600
        assert [p for p in Path(home).rglob("*") if p.is_file()] == [written]
    assert set(tmp_path.iterdir()) == before


@given(extra=st.dictionaries(st.sampled_from(["PI_CODING_AGENT_DIR", "PI_SUBAGENT_DEPTH", "PI_SUBAGENT_X",
                                              "PATH", "LANG", "PI_OTHER"]), st.text(max_size=5)))
def test_fresh_home_env_strips_agent_dir_and_subagent_vars(extra):
    env = pi_sandbox.fresh_home_env({"HOME": "/host", **extra}, "/fresh")
    assert env["HOME"] == "/fresh"
    assert "PI_CODING_AGENT_DIR" not in env
    assert not any(k.startswith("PI_SUBAGENT") for k in env)
    assert {k: v for k, v in extra.items() if k in ("PATH", "LANG", "PI_OTHER")}.items() <= env.items()


def test_fresh_home_cleans_up_when_the_body_raises(tmp_path):
    auth_path = tmp_path / "auth.json"
    auth_path.write_text('{"anthropic": {}}')
    with pytest.raises(RuntimeError):
        with pi_sandbox.fresh_home(auth_path, "anthropic", parent=tmp_path) as home:
            raise RuntimeError(home)
    assert sorted(p.name for p in tmp_path.iterdir()) == ["auth.json"]


@needs_bwrap
def test_fresh_home_runs_pi_in_a_clean_home_without_leaking_temp_dirs(fresh):
    project, fake, scratch = fresh
    result = run_fresh(fake)
    assert result.returncode == 0, result.stderr
    ran = json.loads((project / "ran.json").read_text())
    assert ran["files"] == [".pi/agent/auth.json"]
    assert ran["auth"] == {"anthropic": {"key": "a"}} and ran["mode"] == "0o600"
    assert ran["env"]["HOME"] != os.environ["HOME"]
    assert "PI_CODING_AGENT_DIR" not in ran["env"] and "PI_SUBAGENT_DEPTH" not in ran["env"]
    assert list(scratch.iterdir()) == []


@pytest.mark.parametrize("args,model,message", [
    ((), "bare-model", "no provider"),
    (("--provider", "google"), "anthropic/claude-x", "'google' not in"),
])
def test_fresh_home_fails_clearly_without_a_usable_provider(fresh, args, model, message):
    project, fake, scratch = fresh
    result = run_fresh(fake, *args, model=model)
    assert result.returncode == 2
    assert message in result.stderr
    assert not (project / "ran.json").exists()
    assert list(scratch.iterdir()) == []


@needs_bwrap
def test_fresh_home_uses_auth_flag_path(fresh, tmp_path):
    project, fake, scratch = fresh
    other = tmp_path / "other-auth.json"
    other.write_text('{"openai": {"key": "z"}}')
    result = run_fresh(fake, "--auth", str(other), model="openai/gpt")
    assert result.returncode == 0, result.stderr
    assert json.loads((project / "ran.json").read_text())["auth"] == {"openai": {"key": "z"}}
    assert list(scratch.iterdir()) == []


@needs_bwrap
def test_fresh_home_strips_the_host_home_prefix_from_the_prompt(fresh, tmp_path):
    project, _, scratch = fresh
    host_home = os.environ["HOME"]
    terms = Path(host_home) / ".config/agent-concepts/personal-terms.txt"
    terms.write_text(terms.read_text() + host_home + "\n")
    fake = tmp_path / "readme-pi"
    fake.write_text(ENV_PI.replace(
        '(Path.cwd() / "AGENTS.md").read_text()',
        f'(Path.cwd() / "AGENTS.md").read_text() + "Main documentation: {host_home}/pi/README.md"'))
    fake.chmod(0o755)
    result = run_fresh(fake, "--check-only")
    assert result.returncode == 0, result.stderr
    assert list(scratch.iterdir()) == []


@needs_bwrap
def test_fresh_home_is_deleted_on_sigterm(fresh, tmp_path):
    project, _, scratch = fresh
    fake = tmp_path / "slow-pi"
    fake.write_text(ENV_PI.replace("auth = home /", 'Path("started").write_text("")\n'
                                   'import time; time.sleep(60)\nauth = home /'))
    fake.chmod(0o755)
    helper = subprocess.Popen([sys.executable, str(HELPER), "--fresh-home", "--", str(fake), "-p",
                               "--model", "anthropic/x", "go"], stderr=subprocess.PIPE)
    for _ in range(300):
        if (project / "started").exists():
            break
        time.sleep(0.05)
    assert list(scratch.iterdir()), "fresh home should exist while Pi runs"
    helper.send_signal(signal.SIGTERM)
    assert helper.wait(timeout=30) == 143
    assert list(scratch.iterdir()) == []


# Nested launches: a consumer's own shell cannot start `pi`, while the consumer itself runs.

CONSUMER = r'''#!/usr/bin/env python3
import json, subprocess, sys
from pathlib import Path
if "--mode" in sys.argv:
    sys.stdin.readline()
    print(json.dumps({"type": "message_start", "message": {"role": "system", "sections": {
        "project_context": (Path.cwd() / "AGENTS.md").read_text()}}}), flush=True)
    sys.stdin.readline()
    sys.exit(0)
nested = subprocess.run(["bash", "-c", "pi -p hello"], capture_output=True, text=True)
Path("consumer.json").write_text(json.dumps({"rc": nested.returncode, "out": nested.stdout,
                                             "err": nested.stderr}))
'''

# Like `mise x … -- pi`: put a folder holding a working `pi` at the front of PATH, then exec.
WRAPPER = '#!/bin/bash\nexport PATH="{bin}:$PATH"\nexec "{consumer}" "$@"\n'


def test_nested_pi_env_blocks_pi_on_path_in_bash(tmp_path):
    bin_dir = tmp_path / "bin"
    bin_dir.mkdir()
    (bin_dir / "pi").write_text("#!/bin/sh\necho real-pi\n")
    (bin_dir / "pi").chmod(0o755)
    env = pi_sandbox.nested_pi_env({**os.environ, "PATH": f"{bin_dir}:{os.environ['PATH']}"})
    result = subprocess.run(["bash", "-c", "pi -p x"], env=env, capture_output=True, text=True)
    assert result.returncode != 0
    assert "real-pi" not in result.stdout
    assert pi_sandbox.NESTED_PI_MESSAGE in result.stderr


@needs_bwrap
@pytest.mark.parametrize("fresh_flag", [False, True])
def test_consumer_runs_but_its_shell_cannot_launch_pi(fresh, tmp_path, fresh_flag):
    project, _, _ = fresh
    bin_dir = tmp_path / "tool-bin"
    bin_dir.mkdir()
    (bin_dir / "pi").write_text("#!/bin/sh\necho real-pi\n")
    (bin_dir / "pi").chmod(0o755)
    consumer = tmp_path / "consumer"
    consumer.write_text(CONSUMER)
    consumer.chmod(0o755)
    wrapper = tmp_path / "pi-wrapper"
    wrapper.write_text(WRAPPER.format(bin=bin_dir, consumer=consumer))
    wrapper.chmod(0o755)
    flags = ["--fresh-home"] if fresh_flag else []
    result = subprocess.run([sys.executable, str(HELPER), *flags, "--", str(wrapper), "-p",
                             "--model", "anthropic/x", "go"], capture_output=True, text=True, timeout=60)
    assert result.returncode == 0, result.stderr
    ran = json.loads((project / "consumer.json").read_text())
    assert ran["rc"] != 0 and "real-pi" not in ran["out"]
    assert pi_sandbox.NESTED_PI_MESSAGE in ran["err"]
