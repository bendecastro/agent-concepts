"""An opted-in visible-layout hook checks the proposed Git commit, not the worktree."""
from pathlib import Path
import subprocess
import sys

import pytest

SCAFFOLD = Path(__file__).resolve().parents[1] / "body/scaffold.py"
INDEX = ".bc-agent/scripts/work_index.py"
HOOK = ".bc-agent/scripts/work_index_pre_commit.py"
ACTUAL_HOOK = ".git/hooks/pre-commit"


def run(root, *command, ok=True):
    result = subprocess.run(command, cwd=root, capture_output=True, text=True)
    if ok:
        assert result.returncode == 0, result.stdout + result.stderr
    return result


def git(root, *args, **kwargs):
    return run(root, "git", *args, **kwargs)


@pytest.fixture
def project(tmp_path, monkeypatch):
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(tmp_path / "gitconfig"))
    root = tmp_path / "ops project"
    root.mkdir()
    git(root, "init", "-q")
    git(root, "config", "user.name", "Fixture")
    git(root, "config", "user.email", "fixture@example.test")
    run(root, sys.executable, str(SCAFFOLD), "--root", str(root), "--slug", "ops-fixture", "--archetype", "ops")
    assert not (root / ACTUAL_HOOK).exists()
    git(root, "add", ".")
    git(root, "commit", "-qm", "Initial project")
    return root


def test_work_index_pre_commit_validates_the_index_despite_opposite_worktree_edits(project):
    run(project, sys.executable, HOOK, "--install")
    archive = project / "work/4-dropped/2026-03"
    archive.mkdir()
    item = archive / "001-task.md"
    blank = "# Task\n\n## Outcome\n\n<!-- empty -->\n"
    closed = "# Task\n\n## Outcome\n\nSuperseded by the new runbook.\n"
    item.write_text(blank)
    run(project, sys.executable, INDEX)
    git(project, "add", "work")
    item.write_text(closed)

    original = git(project, "rev-parse", "HEAD").stdout
    rejected = git(project, "commit", "-qm", "Invalid staged Outcome", ok=False)
    assert rejected.returncode != 0
    assert "4-dropped/2026-03/001-task.md: write" in rejected.stderr
    assert git(project, "rev-parse", "HEAD").stdout == original
    assert item.read_text() == closed

    git(project, "add", "work")
    item.write_text(blank)
    (project / "work/README.md").write_text("Unstaged stale work index.")
    (project / INDEX).write_text("raise SystemExit('unstaged checker should not run')")
    git(project, "commit", "-qm", "Valid staged Outcome")
    assert git(project, "show", "HEAD:work/4-dropped/2026-03/001-task.md").stdout == closed
    assert item.read_text() == blank

    (project / "unrelated").write_text("unrelated commit")
    git(project, "add", "unrelated")
    git(project, "commit", "-qm", "Unrelated change with unstaged work edits")


@pytest.mark.parametrize("custom_path", [False, True])
def test_work_index_pre_commit_install_preserves_existing_hooks(project, custom_path):
    hook = project / ("custom hooks/pre-commit" if custom_path else ACTUAL_HOOK)
    if custom_path:
        git(project, "config", "core.hooksPath", "custom hooks")
        hook.parent.mkdir()
    original = b"#!/bin/sh\necho 'project hook'\n"
    hook.write_bytes(original)
    hook.chmod(0o751)
    result = run(project, sys.executable, HOOK, "--install", ok=False)
    assert result.returncode != 0
    assert f"python3 {HOOK}" in result.stderr
    assert hook.read_bytes() == original
    assert hook.stat().st_mode & 0o777 == 0o751
    if custom_path:
        assert git(project, "config", "--get", "core.hooksPath").stdout.strip() == "custom hooks"
        assert not (project / ACTUAL_HOOK).exists()


def test_work_index_upgrade_reports_drift_without_replacing_files_or_activating_hook(project):
    checker = project / INDEX
    drifted = checker.read_bytes() + b"\n# project-specific behavior\n"
    checker.write_bytes(drifted)
    (project / HOOK).unlink()
    scaffold = (sys.executable, str(SCAFFOLD), "--root", str(project), "--slug", "ops-fixture", "--archetype", "ops")
    dry_run = run(project, *scaffold, "--dry-run")
    assert "#closed-work-items-and-pre-commit" in dry_run.stdout
    assert not (project / HOOK).exists()
    assert checker.read_bytes() == drifted
    upgrade = run(project, *scaffold)
    assert "#closed-work-items-and-pre-commit" in upgrade.stdout
    assert (project / HOOK).is_file()
    assert checker.read_bytes() == drifted
    assert not (project / ACTUAL_HOOK).exists()


def test_installed_hook_allows_commits_where_the_entry_point_is_absent(project):
    # An older branch or commit in the same clone may predate the tracked entry point.
    run(project, sys.executable, HOOK, "--install")
    git(project, "rm", "-q", HOOK)
    git(project, "commit", "-qm", "Branch without the work-index hook entry point")
    (project / "notes.md").write_text("unrelated\n")
    git(project, "add", "notes.md")
    git(project, "commit", "-qm", "Unrelated commit on that branch")


def test_work_index_pre_commit_uses_staged_closeout_config(project):
    run(project, sys.executable, HOOK, "--install")
    config = project / ".bc-agent/work-index.toml"
    config.write_text('[closeout]\nfull_gate = "make verify"\n')
    (project / "work/2-active/001-task.md").write_text("# Task\n\nWhy: Test.\nBlocked by: nothing\n\n## Steps\n\n- [x] Finished.\n")
    run(project, sys.executable, INDEX)
    git(project, "add", "work", str(config))
    config.unlink()

    commit = git(project, "commit", "-qm", "Configure closeouts with a fully ticked active item")
    assert "001-task.md has all steps ticked" in commit.stderr
    assert "closeout evidence check skipped" in commit.stderr
