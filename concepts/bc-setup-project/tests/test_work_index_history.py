"""work_index.py --json `history`: folder moves and step ticks read from git, following renames."""
import json
from pathlib import Path
import os
import subprocess
import sys

SCRIPT = Path(__file__).resolve().parents[1] / "body/work_index.py"
AGENTS = "# demo\n\nStages: now, next, later\n"
PLAN = "# Item\n\nWhy: w.\nBlocked by: nothing\n\n## Steps\n\n- [ ] First step.\n- [ ] Second step. Notes: later.\n\n## Outcome\n\n"


def git(root, *args, date="2026-11-01T10:00:00+00:00"):
    env = {**os.environ, "GIT_AUTHOR_DATE": date, "GIT_COMMITTER_DATE": date, "GIT_AUTHOR_NAME": "t",
           "GIT_AUTHOR_EMAIL": "t@example.com", "GIT_COMMITTER_NAME": "t", "GIT_COMMITTER_EMAIL": "t@example.com"}
    return subprocess.run(["git", *args], cwd=root, env=env, check=True, capture_output=True, text=True).stdout.strip()


def write(root, rel, text):
    (root / rel).parent.mkdir(parents=True, exist_ok=True)
    (root / rel).write_text(text)


def project(root):
    write(root, ".bc-agent/AGENTS.md", AGENTS)
    write(root, "work/README.md", "# Work\n")
    return root


def items(root):
    result = subprocess.run([sys.executable, str(SCRIPT), "--json", str(root / "work")], capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    return {i["name"]: i for i in json.loads(result.stdout)["items"]}


def strip(history):
    return [{k: v for k, v in e.items() if k != "commit"} for e in history]


def test_history_records_moves_and_ticks_following_renames(tmp_path):
    project(tmp_path)
    git(tmp_path, "init", "-q")
    write(tmp_path, "work/1-planned/001-thing.md", PLAN)
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "plan", date="2026-11-01T10:00:00+00:00")
    # Single-file item becomes a folder item while moving to active: a rename.
    (tmp_path / "work/2-active/001-thing").mkdir(parents=True)
    git(tmp_path, "mv", "work/1-planned/001-thing.md", "work/2-active/001-thing/plan.md")
    git(tmp_path, "commit", "-qm", "start", date="2026-11-02T10:00:00+00:00")
    plan = tmp_path / "work/2-active/001-thing/plan.md"
    plan.write_text(plan.read_text().replace("- [ ] First step.", "- [x] First step.\n  Notes: done."))
    git(tmp_path, "commit", "-qam", "tick", date="2026-11-03T10:00:00+00:00")
    (tmp_path / "work/3-done/2026-11").mkdir(parents=True)
    git(tmp_path, "mv", "work/2-active/001-thing", "work/3-done/2026-11/001-thing")
    plan = tmp_path / "work/3-done/2026-11/001-thing/plan.md"
    plan.write_text(plan.read_text().replace("- [ ] Second step. Notes: later.", "- [x] Second step. Notes: done too."))
    git(tmp_path, "commit", "-qam", "close", date="2026-11-04T10:00:00+00:00")

    history = items(tmp_path)["001-thing"]["history"]
    assert strip(history) == [
        {"event": "created", "folder": "planned", "date": "2026-11-01T10:00:00Z"},
        {"event": "moved", "from": "planned", "to": "active", "date": "2026-11-02T10:00:00Z"},
        {"event": "ticked", "step": "First step.", "date": "2026-11-03T10:00:00Z"},
        {"event": "moved", "from": "active", "to": "done", "date": "2026-11-04T10:00:00Z"},
        {"event": "ticked", "step": "Second step.", "date": "2026-11-04T10:00:00Z"},
    ]
    assert all(len(e["commit"]) == 40 for e in history)


def test_uncommitted_item_has_empty_history(tmp_path):
    project(tmp_path)
    git(tmp_path, "init", "-q")
    write(tmp_path, "work/1-planned/001-old.md", PLAN)
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "old")
    write(tmp_path, "work/1-planned/002-new.md", PLAN)
    data = items(tmp_path)
    assert data["002-new"]["history"] == []
    assert len(data["001-old"]["history"]) == 1


def test_no_git_repository_gives_empty_history(tmp_path):
    project(tmp_path)
    write(tmp_path, "work/1-planned/001-thing.md", PLAN)
    env = {**os.environ, "GIT_CEILING_DIRECTORIES": str(tmp_path.parent)}
    result = subprocess.run([sys.executable, str(SCRIPT), "--json", str(tmp_path / "work")], capture_output=True, text=True, env=env)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)["items"][0]["history"] == []


def test_history_follows_draft_promotion_without_changing_active_dates(tmp_path):
    project(tmp_path)
    git(tmp_path, "init", "-q")
    write(tmp_path, "work/1-drafts/001-thing.md", PLAN)
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "draft", date="2026-11-01T10:00:00+00:00")
    for day, old, new in [(2, "1-drafts", "1-ready"), (3, "1-ready", "2-active"),
                          (4, "2-active", "3-done/2026-11")]:
        (tmp_path / "work" / new).mkdir(parents=True)
        git(tmp_path, "mv", f"work/{old}/001-thing.md", f"work/{new}/001-thing.md")
        git(tmp_path, "commit", "-qm", new, date=f"2026-11-0{day}T10:00:00+00:00")
    assert strip(items(tmp_path)["001-thing"]["history"]) == [
        {"event": "created", "folder": "draft", "date": "2026-11-01T10:00:00Z"},
        {"event": "moved", "from": "draft", "to": "ready", "date": "2026-11-02T10:00:00Z"},
        {"event": "moved", "from": "ready", "to": "active", "date": "2026-11-03T10:00:00Z"},
        {"event": "moved", "from": "active", "to": "done", "date": "2026-11-04T10:00:00Z"},
    ]


def test_check_suggests_closing_month_for_loose_items_using_git_history(tmp_path):
    project(tmp_path)
    write(tmp_path, "work/README.md", "<!-- work-index:start -->\n<!-- work-index:end -->\n")
    write(tmp_path, "work/0-ideas.md", "# Ideas\n")
    git(tmp_path, "init", "-q")
    closed = PLAN + "Finished work.\n"
    write(tmp_path, "work/2-active/001-release.md", closed)
    write(tmp_path, "work/4-dropped/002-created-here/plan.md", PLAN + "An imported abandoned experiment.\n")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "open release and import a dropped item", date="2026-09-01T10:00:00+00:00")
    (tmp_path / "work/3-done").mkdir()
    git(tmp_path, "mv", "work/2-active/001-release.md", "work/3-done/001-release.md")
    git(tmp_path, "commit", "-qm", "finish the release", date="2026-10-02T10:00:00+00:00")
    git(tmp_path, "mv", "work/3-done/001-release.md", "work/3-done/001-renamed.md")
    git(tmp_path, "mv", "work/4-dropped/002-created-here", "work/4-dropped/002-renamed")
    git(tmp_path, "commit", "-qm", "rename items in place", date="2026-11-03T10:00:00+00:00")
    command = [sys.executable, str(SCRIPT), str(tmp_path / "work")]
    subprocess.run(command, check=True, capture_output=True)
    result = subprocess.run([*command, "--check"], capture_output=True, text=True)
    assert result.returncode == 1
    assert ("3-done/001-renamed.md: finished item not filed in a month folder "
            "(move it to 3-done/2026-10/)") in result.stderr
    assert ("4-dropped/002-renamed/plan.md: finished item not filed in a month folder "
            "(move it to 4-dropped/2026-11/)") in result.stderr


def test_history_pairs_ticks_only_within_the_same_item(tmp_path):
    project(tmp_path)
    git(tmp_path, "init", "-q")
    first = "work/1-ready/001-first.md"
    second = "work/1-ready/002-second.md"
    write(tmp_path, first, PLAN)
    write(tmp_path, second, PLAN.replace("- [ ] First step.\n", ""))
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "create both")
    write(tmp_path, first, PLAN.replace("- [ ] First step.\n", ""))
    write(tmp_path, second, PLAN.replace("- [ ] First step.", "- [x] First step."))
    git(tmp_path, "commit", "-qam", "remove a step here and add it checked there")
    assert [[event["event"] for event in item["history"]] for item in items(tmp_path).values()] == [["created"], ["created"]]


def test_json_dates_distinguish_last_file_change_from_the_last_history_event(tmp_path):
    project(tmp_path)
    git(tmp_path, "init", "-q")
    ready = "work/1-ready/001-thing"
    active = "work/2-active/001-thing"
    done = "work/3-done/2026-11/001-thing"
    write(tmp_path, f"{ready}/plan.md", PLAN)
    write(tmp_path, f"{ready}/requirements.md", "Before.\n")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "create", date="2026-11-01T10:00:00+00:00")
    (tmp_path / active).parent.mkdir(parents=True)
    git(tmp_path, "mv", ready, active)
    git(tmp_path, "commit", "-qm", "start", date="2026-11-02T10:00:00+00:00")
    (tmp_path / done).parent.mkdir(parents=True)
    git(tmp_path, "mv", active, done)
    git(tmp_path, "commit", "-qm", "finish", date="2026-11-03T10:00:00+00:00")
    write(tmp_path, f"{done}/requirements.md", "After.\n")
    git(tmp_path, "commit", "-qam", "touch sidecar", date="2026-11-04T10:00:00+00:00")
    git(tmp_path, "commit", "--allow-empty", "-qm", "unrelated", date="2026-11-05T10:00:00+00:00")
    result = subprocess.run([sys.executable, str(SCRIPT), "--json", str(tmp_path / "work")], capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)
    assert data["head"] == git(tmp_path, "rev-parse", "HEAD")
    assert {key: data["items"][0][key] for key in ["created", "started", "finished", "changed"]} == {
        "created": "2026-11-01T10:00:00Z", "started": "2026-11-02T10:00:00Z",
        "finished": "2026-11-03T10:00:00Z", "changed": "2026-11-04T10:00:00Z",
    }
