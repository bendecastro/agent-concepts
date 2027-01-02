"""The work-layout migration stages an auditable, non-destructive Git change."""
import os
from pathlib import Path
import runpy
import subprocess
import sys

import pytest

BODY = Path(__file__).resolve().parents[1] / "body"
HEADER = "# Item\n\nWhy: Work.\nPlanned: fixture 2026-12-09\n"
READY = "Ready for agent: YES\nDependencies: none new\n"
ARCHIVE = HEADER + READY + "\n## Outcome\n\nShipped. See `work/1-planned/001-file.md`.\n"


def git(root, *args):
    return subprocess.run(["git", *args], cwd=root, check=True, capture_output=True, text=True).stdout


def write(root, rel, content):
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)


def migrate(root, *args):
    return subprocess.run([sys.executable, str(BODY / "scaffold.py"), "--migrate-work-layout", "--root", str(root), *args],
                          capture_output=True, text=True)


@pytest.fixture
def legacy(tmp_path):
    git(tmp_path, "init", "-q")
    write(tmp_path, ".bc-agent/AGENTS.md", "# Demo\n\n## Where things go\n\n| Role | Path | Notes |\n"
          "| --- | --- | --- |\n| work-planned | `work/1-planned/` | items |\n"
          "| work-active | `work/2-active/` | in progress |\n\n## Work items\n\nKeep this local rule.\n")
    for name in ("work_index.py", "work_spent.py", "work_index_pre_commit.py"):
        write(tmp_path, f".bc-agent/scripts/{name}", "# old script\n")
    write(tmp_path, "work/README.md", "# Work\n\n"
          "`Waiting on owner:` parks an item until the owner answers, and `Replanning:` marks a plan being\n"
          "redone. The Folder column marks both; neither belongs in `1-ready/`.\n\n"
          "<!-- work-index:start -->\n<!-- work-index:end -->\n")
    write(tmp_path, "work/0-ideas.md", "# Ideas\n")
    write(tmp_path, "work/1-planned/.gitkeep", "")
    write(tmp_path, "work/1-planned/001-file.md", HEADER + READY + "Blocked by: nothing\n")
    write(tmp_path, "work/1-planned/002-folder/plan.md", HEADER + READY + "Blocked by: 003-draft\n\n"
          "[Draft](../003-draft.md) and [proof](proof.txt).\n")
    write(tmp_path, "work/1-planned/002-folder/proof.txt", "Evidence stays with the item.\n")
    write(tmp_path, "work/1-planned/003-draft.md", HEADER + "Blocked by: nothing\nReady for agent: later\n")
    for n, line in enumerate(("Waiting on owner: Pick an API. Recommend A because it is simpler.",
                              "Kind: map", "Replanning: New scope — decides: owner"), 4):
        write(tmp_path, f"work/1-planned/00{n}-parked.md", HEADER + READY + "Blocked by: nothing\n" + line + "\n")
    write(tmp_path, "work/2-active/007-active.md", HEADER + READY + "Blocked by: nothing\n\n"
          "## Steps\n\n- [ ] Keep open.\n")
    order = "# Work order\n\n1. 007-active\n2. 001-file\n3. 003-draft\n4. 002-folder\n"
    write(tmp_path, "work/order.md", order + "5. 004-parked\n6. 005-parked\n7. 006-parked\n")
    write(tmp_path, "README.md", "[Plan](work/1-planned/002-folder/plan.md#heading)\n"
          "`work/1-planned/001-file.md` and `work/1-planned/001-file-extra.md`\n")
    write(tmp_path, "docs/guide.md", "[Draft](../work/1-planned/003-draft.md)\n")
    for rel in ("work/3-done/2026-12/008-done.md", "work/4-dropped/2026-12/009-dropped.md",
                ".bc-agent/log.md", "docs/research/source.md"):
        write(tmp_path, rel, ARCHIVE)
    git(tmp_path, "add", "-A")
    git(tmp_path, "-c", "user.name=Tester", "-c", "user.email=test@example.invalid", "commit", "-qm", "legacy")
    return tmp_path


def test_work_layout_dry_run_and_apply_preserve_order_and_archive(legacy):
    head = git(legacy, "rev-parse", "HEAD")
    order = (legacy / "work/order.md").read_bytes()
    dry = migrate(legacy)
    assert dry.returncode == 0, dry.stdout + dry.stderr
    assert "MIGRATIONS.md#indexed-work-entry" in dry.stdout
    assert "work/1-planned/002-folder -> work/1-ready/002-folder" in dry.stdout
    for reason in ("Waiting on owner", "Kind: map", "Replanning"):
        assert reason in dry.stdout
    assert not git(legacy, "status", "--porcelain")
    assert not (legacy / "work/1-ready").exists()
    assert "work/1-shelved/.gitkeep" in dry.stdout and not (legacy / "work/1-shelved").exists()

    applied = migrate(legacy, "--apply")
    assert applied.returncode == 0, applied.stdout + applied.stderr
    assert git(legacy, "rev-parse", "HEAD") == head
    assert not git(legacy, "diff", "--name-only")
    assert git(legacy, "diff", "--cached", "--name-only")
    assert not (legacy / "work/1-planned").exists()
    assert (legacy / "work/1-ready/002-folder/proof.txt").read_text() == "Evidence stays with the item.\n"
    assert "[Draft](../../1-drafts/003-draft.md)" in (legacy / "work/1-ready/002-folder/plan.md").read_text()
    assert (legacy / "work/order.md").read_bytes() == order
    for folder in ("1-ready", "1-drafts", "2-active"):
        for path in (legacy / "work" / folder).rglob("*.md"):
            assert "Ready for agent:" not in path.read_text()
    for n in range(4, 7):
        assert (legacy / f"work/1-drafts/00{n}-parked.md").is_file()
    assert (legacy / "README.md").read_text() == "[Plan](work/1-ready/002-folder/plan.md#heading)\n" \
        "`work/1-ready/001-file.md` and `work/1-planned/001-file-extra.md`\n"
    assert (legacy / "docs/guide.md").read_text() == "[Draft](../work/1-drafts/003-draft.md)\n"
    for rel in ("work/3-done/2026-12/008-done.md", "work/4-dropped/2026-12/009-dropped.md",
                ".bc-agent/log.md", "docs/research/source.md"):
        assert (legacy / rel).read_text() == ARCHIVE
    agents = (legacy / ".bc-agent/AGENTS.md").read_text()
    assert "| work-drafts | `work/1-drafts/` |" in agents and "| work-ready | `work/1-ready/` |" in agents
    assert "work-planned" not in agents and "Keep this local rule." in agents
    assert "| work-shelved | `work/1-shelved/` |" in agents
    assert git(legacy, "ls-files", "work/1-shelved").strip() == "work/1-shelved/.gitkeep"
    rules = " ".join(agents.split())
    assert "an explicit grant of choice quoted in the run manifest" in rules
    assert "only for an already-stated recommendation" in rules
    assert "and no `Replanning:`" in rules
    assert "including an eligible recorded delegation" in (legacy / "work/README.md").read_text()
    assert "Waiting on owner: Pick an API. Recommend A because it is simpler." in (
        legacy / "work/1-drafts/004-parked.md").read_text()
    for name in ("work_index.py", "work_spent.py", "work_index_pre_commit.py"):
        assert (legacy / ".bc-agent/scripts" / name).read_bytes() == (BODY / name).read_bytes()
    check = subprocess.run([sys.executable, ".bc-agent/scripts/work_index.py", "--check"],
                           cwd=legacy, capture_output=True, text=True)
    assert check.returncode == 0, check.stderr


@pytest.mark.parametrize("rule,expected", [
    ("missing", "add"),
    ("shipped", "replace"),
    ("current", "preserve"),
    ("local", "preserve"),
    ("empty section", "add"),
    ("no work heading", "preserve"),
])
def test_work_layout_waiting_rule_only_changes_shipped_work_rules(rule, expected):
    scaffold = runpy.run_path(str(BODY / "scaffold.py"))
    migrate_rule = scaffold["_migrate_waiting_rule"]
    shipped, current = scaffold["_OLD_WAITING_RULE"], scaffold["_WAITING_RULE"]
    content = {"missing": "", "shipped": shipped + "\n", "current": current + "\n",
               "local": "- **`Waiting on owner: <question>` requires our approval form.**\n",
               "empty section": "", "no work heading": ""}[rule]
    heading = "Work items" if rule != "no work heading" else "Local note"
    prefix = f"# Demo\n\n## {heading}\n\n"
    suffix = f"Keep this local rule.\n\n## Example\n\n{shipped}\n"
    text = prefix + content + suffix
    if rule == "empty section":
        suffix = suffix[suffix.index("## Example"):]
        text = prefix.rstrip() + "\n" + suffix
    updated = migrate_rule(text)
    wanted = prefix + current + "\n" + ("\n" if expected == "add" else "") + suffix
    assert updated == (text if expected == "preserve" else wanted)
    assert migrate_rule(updated) == updated


def test_work_layout_refuses_dirty_tree(legacy):
    write(legacy, "untracked.md", "Do not touch.\n")
    result = migrate(legacy, "--apply")
    assert result.returncode == 1 and "uncommitted" in result.stdout
    assert git(legacy, "status", "--porcelain") == "?? untracked.md\n"


def test_work_layout_lists_local_function_checks_instead_of_overwriting(legacy):
    script = ".bc-agent/scripts/work_index.py"
    local = "class Checker:\n    def closeout(self):\n        return True\n\ndef ask_owner():\n    return False\n"
    write(legacy, script, local)
    git(legacy, "add", script)
    git(legacy, "-c", "user.name=Tester", "-c", "user.email=test@example.invalid", "commit", "-qm", "local checks")
    for args in ((), ("--apply",)):
        result = migrate(legacy, *args)
        assert result.returncode == 1 and script in result.stdout
        assert "Checker.closeout" in result.stdout and "ask_owner" in result.stdout
        assert not git(legacy, "status", "--porcelain")
        assert (legacy / script).read_text() == local


def test_work_layout_updates_the_scaffolds_folder_list_and_ideas_sentence(legacy):
    write(legacy, "work/README.md", "# Work\n\n- [`1-planned/`](1-planned/): decided, not started.\n"
          "- [`2-active/`](2-active/): in progress.\n\n<!-- work-index:start -->\n<!-- work-index:end -->\n")
    write(legacy, "work/0-ideas.md", "# Ideas\n\nAn idea that\nsomeone decides to do becomes a numbered work item "
          "in `1-planned/`; delete its line here.\n")
    git(legacy, "add", "-A")
    git(legacy, "-c", "user.name=Tester", "-c", "user.email=test@example.invalid", "commit", "-qm", "old prose")
    result = migrate(legacy, "--apply")
    assert result.returncode == 0, result.stdout + result.stderr
    readme = (legacy / "work/README.md").read_text()
    assert "1-planned" not in readme
    assert "- [`1-drafts/`](1-drafts/): decided, not ready to start.\n" \
           "- [`1-ready/`](1-ready/): fully planned, can start when blockers finish.\n" in readme
    assert "numbered work item in `1-drafts/`" in (legacy / "work/0-ideas.md").read_text()


def test_work_layout_treats_helpers_nested_in_a_shipped_function_as_part_of_it(legacy):
    """An older scaffold copy defined helpers inside functions the new copy still has."""
    import re
    script = ".bc-agent/scripts/work_index.py"
    shipped = (BODY / "work_index.py").read_text()
    match = re.search(r"^def \w+\(.*\):\n", shipped, re.M)
    older = shipped[:match.end()] + "    def waits_on():\n        return None\n" + shipped[match.end():]
    write(legacy, script, older)
    git(legacy, "add", script)
    git(legacy, "-c", "user.name=Tester", "-c", "user.email=test@example.invalid", "commit", "-qm", "older copy")
    result = migrate(legacy)
    assert result.returncode == 0, result.stdout + result.stderr
    assert "local functions" not in result.stdout
    assert script in result.stdout


def test_work_layout_lists_and_files_loose_archives_in_their_closing_months(legacy):
    done = "work/2-active/010-finished.md"
    dropped = "work/1-planned/011-cancelled/plan.md"
    write(legacy, done, ARCHIVE + "Finished independently.\n")
    write(legacy, dropped, ARCHIVE + "Dropped independently.\n")
    write(legacy, "work/1-planned/011-cancelled/proof.txt", "Evidence.\n")
    git(legacy, "add", "-A")
    def commit(message, month):
        date = f"2026-{month}-12T00:00:00Z"
        subprocess.run(["git", "-c", "user.name=Tester", "-c", "user.email=test@example.invalid", "commit", "-qm", message],
                       cwd=legacy, check=True, capture_output=True,
                       env={**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date})

    commit("file work", "06")
    git(legacy, "mv", done, "work/3-done/010-finished.md")
    commit("finish", "07")
    git(legacy, "mv", "work/1-planned/011-cancelled", "work/4-dropped/011-cancelled")
    commit("drop", "08")
    dry = migrate(legacy)
    assert dry.returncode == 0, dry.stdout + dry.stderr
    assert "work/3-done/010-finished.md -> work/3-done/2026-07/010-finished.md" in dry.stdout
    assert "work/4-dropped/011-cancelled -> work/4-dropped/2026-08/011-cancelled" in dry.stdout
    assert not git(legacy, "status", "--porcelain")

    applied = migrate(legacy, "--apply")
    assert applied.returncode == 0, applied.stdout + applied.stderr
    assert (legacy / "work/3-done/2026-07/010-finished.md").read_text() == ARCHIVE + "Finished independently.\n"
    archive = legacy / "work/4-dropped/2026-08/011-cancelled"
    assert (archive / "plan.md").read_text() == ARCHIVE + "Dropped independently.\n"
    assert (archive / "proof.txt").read_text() == "Evidence.\n"
    assert not git(legacy, "diff", "--name-only")
    result = subprocess.run([sys.executable, ".bc-agent/scripts/work_index.py", "--check"],
                            cwd=legacy, capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
