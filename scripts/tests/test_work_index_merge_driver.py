"""Merging two branches that each append to the log and regenerate work/README.md."""

from pathlib import Path
import shutil
import subprocess

ROOT = Path(__file__).resolve().parents[2]
DRIVER = "scripts/work_index_merge_driver.py"

ITEM = """# {title}

Why: test.
Done when: test.
Stage: now
Blocked by: nothing

## Steps

- [{tick}] Only step. Blocked by: nothing.
"""


def git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false", *args],
                          cwd=repo, capture_output=True, text=True, check=check)


def regenerate_and_commit(repo: Path, message: str) -> None:
    subprocess.run(["python3", ".bc-agent/scripts/work_index.py"], cwd=repo, check=True)
    git(repo, "add", "-A")
    git(repo, "commit", "-qm", message)


def append_log(repo: Path, line: str) -> None:
    with (repo / ".bc-agent/log.md").open("a") as log:
        log.write(line)


def make_repo(tmp_path: Path) -> Path:
    repo = tmp_path / "repo"
    for rel in (".gitattributes", DRIVER, ".bc-agent/AGENTS.md", ".bc-agent/scripts/work_index.py"):
        (repo / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(ROOT / rel, repo / rel)
    for folder in ("1-planned", "2-active", "3-done", "4-dropped"):
        (repo / "work" / folder).mkdir(parents=True, exist_ok=True)
    (repo / "work/0-ideas.md").write_text("# Ideas\n")
    (repo / "work/README.md").write_text("# Work\n\n<!-- work-index:start -->\n<!-- work-index:end -->\n")
    (repo / "work/2-active/100-first.md").write_text(ITEM.format(title="First", tick=" "))
    (repo / ".bc-agent/log.md").write_text("# Log\n\n## [2026-01-01] implement | base\nBase.\n")
    git(repo, "init", "-q", "-b", "main")
    git(repo, "config", "user.name", "tester")
    git(repo, "config", "user.email", "tester@example.invalid")
    regenerate_and_commit(repo, "base")

    git(repo, "checkout", "-qb", "worker")
    (repo / "work/2-active/101-second.md").write_text(ITEM.format(title="Second", tick=" "))
    (repo / "work/1-shelved").mkdir()
    (repo / "work/1-shelved/102-saved.md").write_text(ITEM.format(title="Saved", tick=" "))
    append_log(repo, "\n## [2026-01-02] implement | worker\nWorker.\n")
    regenerate_and_commit(repo, "worker")

    git(repo, "checkout", "-q", "main")
    (repo / "work/2-active/100-first.md").write_text(ITEM.format(title="First", tick="x"))
    append_log(repo, "\n## [2026-01-03] implement | main\nMain.\n")
    regenerate_and_commit(repo, "main")
    return repo


def test_merge_conflicts_without_setup(tmp_path):
    repo = make_repo(tmp_path)
    result = git(repo, "merge", "--no-edit", "worker", check=False)
    assert result.returncode != 0
    assert "CONFLICT (content): Merge conflict in work/README.md" in result.stdout


def test_merge_is_clean_after_setup(tmp_path):
    repo = make_repo(tmp_path)
    subprocess.run(["python3", DRIVER, "--install"], cwd=repo, check=True)
    subprocess.run(["python3", DRIVER, "--install"], cwd=repo, check=True)  # idempotent
    assert git(repo, "config", "--get-all", "merge.work-index.driver").stdout.count("\n") == 1

    result = git(repo, "merge", "--no-edit", "worker", check=False)
    assert result.returncode == 0, result.stdout + result.stderr
    log = (repo / ".bc-agent/log.md").read_text()
    assert "| main\n" in log and "| worker\n" in log and "<<<<<<<" not in log
    readme = (repo / "work/README.md").read_text()
    assert "101-second" in readme and "| 1/1 |" in readme
    assert readme.startswith("# Work\n") and readme.count("[102-saved]") == 1
    assert "  - [102-saved](1-shelved/102-saved.md)" in readme
    check = subprocess.run(["python3", ".bc-agent/scripts/work_index.py", "--check"], cwd=repo,
                           capture_output=True, text=True)
    assert check.returncode == 0, check.stderr


def test_driver_reports_conflict_when_an_item_conflicts(tmp_path):
    repo = make_repo(tmp_path)
    subprocess.run(["python3", DRIVER, "--install"], cwd=repo, check=True)
    git(repo, "checkout", "-q", "worker")
    (repo / "work/2-active/100-first.md").write_text(ITEM.format(title="First", tick="~"))
    regenerate_and_commit(repo, "worker tick")
    git(repo, "checkout", "-q", "main")
    result = git(repo, "merge", "--no-edit", "worker", check=False)
    assert "Merge conflict in work/README.md" in result.stdout
