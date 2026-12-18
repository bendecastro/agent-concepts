"""Lint's CLI rejects tracked host paths but leaves historical records alone."""

import os
import subprocess
import sys
from pathlib import Path


SCRIPTS = Path(__file__).resolve().parents[1]


def test_lint_rejects_tracked_host_paths_but_not_exempt_paths(tmp_path):
    repo = tmp_path / "checkout"
    repo.mkdir()
    # Supply the ordinary workspace files that lint expects, but track only the test file.
    archive = subprocess.check_output(["git", "archive", "HEAD"], cwd=SCRIPTS.parent)
    subprocess.run(["tar", "-x", "-C", str(repo)], input=archive, check=True)
    subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
    home = tmp_path / "home"
    home.mkdir()
    env = {**os.environ, "HOME": str(home), "PYTHONPATH": str(SCRIPTS),
           "AGENT_CONCEPTS_PERSONAL_TERMS": str(home / "no-denylist"),
           "XDG_CONFIG_HOME": str(home / ".config")}

    def run_lint():
        return subprocess.run(
            [sys.executable, "-c", "import lint; from pathlib import Path; "
             "lint.ROOT = Path.cwd(); lint.STATUS_DOC = lint.ROOT / 'docs/status.md'; "
             "raise SystemExit(lint.main())"],
            cwd=repo, env=env, text=True, capture_output=True, check=False,
        )

    fixture = "prompt.json"
    private_config = "/".join(("Sync", "CONFIG"))
    (repo / fixture).write_text(f"{home}-other\n{home}/file\n{private_config}/file\n", encoding="utf-8")
    subprocess.run(["git", "add", fixture], cwd=repo, check=True)

    failed = run_lint()
    assert failed.returncode == 1, failed.stdout + failed.stderr
    assert [line for line in failed.stdout.splitlines() if line.startswith("ERROR:")] == [
        f"ERROR: host path in {fixture}:2",
        f"ERROR: host path in {fixture}:3",
    ]

    exempt = "docs/research/prompt.json"
    subprocess.run(["git", "mv", fixture, exempt], cwd=repo, check=True)
    (repo / fixture).write_text(f"{home}/untracked\n", encoding="utf-8")
    clean = run_lint()
    assert clean.returncode == 0, clean.stdout + clean.stderr


def test_host_path_scan_covers_dot_github_files(tmp_path):
    sys.path.insert(0, str(SCRIPTS))
    import host_paths

    workflow = tmp_path / ".github" / "workflows" / "gate.yml"
    workflow.parent.mkdir(parents=True)
    workflow.write_text(f"run: cat {Path.home()}/notes\n", encoding="utf-8")
    assert list(host_paths.occurrences(tmp_path, [workflow])) == [".github/workflows/gate.yml:1"]
