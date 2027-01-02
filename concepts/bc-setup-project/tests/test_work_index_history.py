"""work_index.py --json `history`: folder moves and step ticks read from git, following renames."""
from datetime import datetime
import json
from pathlib import Path
import os
import subprocess
import sys
from tempfile import TemporaryDirectory

import pytest

from hypothesis import HealthCheck, example, given, settings, strategies as st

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


@pytest.mark.parametrize("name", ["001-thing", "1000-thing"])
def test_history_records_moves_and_ticks_following_renames(tmp_path, name):
    project(tmp_path)
    git(tmp_path, "init", "-q")
    write(tmp_path, f"work/1-planned/{name}.md", PLAN)
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "plan", date="2026-11-01T10:00:00+00:00")
    # Single-file item becomes a folder item while moving to active: a rename.
    (tmp_path / f"work/2-active/{name}").mkdir(parents=True)
    git(tmp_path, "mv", f"work/1-planned/{name}.md", f"work/2-active/{name}/plan.md")
    git(tmp_path, "commit", "-qm", "start", date="2026-11-02T10:00:00+00:00")
    plan = tmp_path / f"work/2-active/{name}/plan.md"
    plan.write_text(plan.read_text().replace("- [ ] First step.", "- [x] First step.\n  Notes: done."))
    git(tmp_path, "commit", "-qam", "tick", date="2026-11-03T10:00:00+00:00")
    (tmp_path / "work/3-done/2026-11").mkdir(parents=True)
    git(tmp_path, "mv", f"work/2-active/{name}", f"work/3-done/2026-11/{name}")
    plan = tmp_path / f"work/3-done/2026-11/{name}/plan.md"
    plan.write_text(plan.read_text().replace("- [ ] Second step. Notes: later.", "- [x] Second step. Notes: done too."))
    git(tmp_path, "commit", "-qam", "close", date="2026-11-04T10:00:00+00:00")

    history = items(tmp_path)[name]["history"]
    assert strip(history) == [
        {"event": "created", "folder": "planned", "date": "2026-11-01T10:00:00Z", "author": "t"},
        {"event": "moved", "from": "planned", "to": "active", "date": "2026-11-02T10:00:00Z", "author": "t"},
        {"event": "ticked", "step": "First step.", "date": "2026-11-03T10:00:00Z", "author": "t"},
        {"event": "moved", "from": "active", "to": "done", "date": "2026-11-04T10:00:00Z", "author": "t"},
        {"event": "ticked", "step": "Second step.", "date": "2026-11-04T10:00:00Z", "author": "t"},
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
        {"event": "created", "folder": "draft", "date": "2026-11-01T10:00:00Z", "author": "t"},
        {"event": "moved", "from": "draft", "to": "ready", "date": "2026-11-02T10:00:00Z", "author": "t"},
        {"event": "moved", "from": "ready", "to": "active", "date": "2026-11-03T10:00:00Z", "author": "t"},
        {"event": "moved", "from": "active", "to": "done", "date": "2026-11-04T10:00:00Z", "author": "t"},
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


@settings(deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.sampled_from([b"\xff", b"\x80", b"\xe2\x82", b"\xc3\xa9", b"\xc3\xa9\xff"]))
@example(old_bytes=b"\xff")
def test_json_history_replaces_invalid_utf8_in_ticked_steps(tmp_path, old_bytes):
    with TemporaryDirectory(dir=tmp_path) as directory:
        root = project(Path(directory))
        git(root, "init", "-q")
        path = root / "work/1-ready/001-thing.md"
        path.parent.mkdir(parents=True)
        step = b"First step " + old_bytes + b"."
        old_plan = PLAN.encode().replace(b"First step.", step)
        path.write_bytes(old_plan)
        git(root, "add", "-A")
        git(root, "commit", "-qm", "create")
        path.write_bytes(old_plan.replace(b"- [ ] " + step, b"- [x] " + step))
        git(root, "commit", "-qam", "tick")
        path.write_text(PLAN.replace("- [ ] First step.", "- [x] First step."))
        git(root, "commit", "-qam", "fix encoding")
        history = items(root)["001-thing"]["history"]
    assert [event["step"] for event in history if event["event"] == "ticked"] == [step.decode("utf-8", "replace")]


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


@settings(deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.integers(min_value=8, max_value=12), st.sampled_from(["-04:00", "+02:00"]))
@example(main_hour=8, offset="-04:00")
def test_json_changed_uses_latest_committer_date_across_merged_branches(tmp_path, main_hour, offset):
    main_date = f"2026-11-04T{main_hour:02}:00:00{offset}"
    side_date = "2026-11-04T11:00:00+00:00"
    with TemporaryDirectory(dir=tmp_path) as directory:
        root = project(Path(directory))
        git(root, "init", "-q", "-b", "main")
        item = "work/1-ready/001-thing"
        write(root, f"{item}/plan.md", PLAN)
        git(root, "add", "-A")
        git(root, "commit", "-qm", "create")
        git(root, "branch", "side")
        write(root, f"{item}/requirements.md", "Main branch edit.\n")
        git(root, "add", "-A")
        git(root, "commit", "-qm", "main edit", date=main_date)
        git(root, "checkout", "-q", "side")
        write(root, f"{item}/plan.md", PLAN.replace("Why: w.", "Why: side branch edit."))
        git(root, "commit", "-qam", "side edit", date=side_date)
        git(root, "checkout", "-q", "main")
        git(root, "merge", "-qm", "merge side", "side", date="2026-11-06T12:00:00+00:00")
        changed = items(root)["001-thing"]["changed"]
    assert datetime.fromisoformat(changed) == max(map(datetime.fromisoformat, (main_date, side_date)))


def test_json_author_comes_from_the_event_and_hold_addition_not_committer_or_latest_edit(tmp_path):
    project(tmp_path)
    git(tmp_path, "init", "-q", "-b", "work-data")
    ready = "work/1-ready/001-thing.md"
    active = "work/2-active/001-thing.md"
    write(tmp_path, ready, PLAN)
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "create", "--author=Plan Author <planner@example.com>")
    (tmp_path / active).parent.mkdir()
    git(tmp_path, "mv", ready, active)
    git(tmp_path, "commit", "-qm", "start", "--author=Start Author <starter@example.com>")
    held = "Held by: pi worker since 2026-11-02 10:00 UTC"
    write(tmp_path, active, PLAN.replace("## Steps", f"{held}\n\n## Steps"))
    git(tmp_path, "commit", "-qam", "claim", "--author=Hold Author <holder@example.com>", date="2026-11-02T10:00:00+00:00")
    path = tmp_path / active
    path.write_text(path.read_text().replace("- [ ] First step.", "- [x] First step."))
    git(tmp_path, "commit", "-qam", "tick", "--author=Tick Author <ticker@example.com>", date="2026-11-03T10:00:00+00:00")
    command = [sys.executable, str(SCRIPT), "--json", str(tmp_path / "work")]
    result = subprocess.run(command, capture_output=True, text=True, check=True)
    data = json.loads(result.stdout)
    item = data["items"][0]
    assert [event["author"] for event in item["history"]] == ["Plan Author", "Start Author", "Tick Author"]
    assert item["held_by"]["author"] == "Hold Author"
    assert item["held_by"]["committed"] == "2026-11-02T10:00:00Z"
    assert "@example.com" not in result.stdout
    assert data["branch"] == "work-data"

    git(tmp_path, "switch", "--detach")
    detached = json.loads(subprocess.run(command, capture_output=True, text=True, check=True).stdout)
    assert detached["branch"] is None and detached["head"] == data["head"]
    skipped = json.loads(subprocess.run([*command, "--no-history"], capture_output=True, text=True, check=True).stdout)
    assert skipped["branch"] is None and skipped["head"] is None
    assert skipped["items"][0]["held_by"]["author"] is None


def test_history_keeps_patch_paths_aligned_after_a_file_type_change(tmp_path):
    project(tmp_path)
    git(tmp_path, "init", "-q")
    write(tmp_path, "work/0-sidecar", "an ordinary file\n")
    write(tmp_path, "work/1-ready/001-thing.md", PLAN)
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "create")
    sidecar = tmp_path / "work/0-sidecar"
    sidecar.unlink()
    sidecar.symlink_to("README.md")
    write(tmp_path, "work/1-ready/001-thing.md", PLAN.replace("- [ ] First step.", "- [x] First step."))
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "replace the sidecar with a symlink and tick the item")
    assert [event["event"] for event in items(tmp_path)["001-thing"]["history"]] == ["created", "ticked"]


@pytest.mark.parametrize('entry', ['001-item.md', '001-item/plan.md'])
def test_work_index_preserves_shelf_round_trip_and_negotiates_version(tmp_path, entry):
    project(tmp_path)
    git(tmp_path, 'init', '-q')
    write(tmp_path, 'work/0-ideas.md', '# Ideas\n')
    write(tmp_path, 'work/README.md', '# Work\n<!-- work-index:start -->\n<!-- work-index:end -->\nTail\n')
    write(tmp_path, f'work/1-planned/{entry}', PLAN.replace('Why: w.', 'Why: shelved text.\nWaiting on owner: why?'))
    git(tmp_path, 'add', '-A')
    git(tmp_path, 'commit', '-qm', 'plan')

    def index(*args):
        return subprocess.check_output([sys.executable, SCRIPT, *args, tmp_path / 'work'], text=True)

    def move(old, new):
        (tmp_path / 'work' / new).mkdir(parents=True, exist_ok=True)
        name = entry.split('/')[0]
        git(tmp_path, 'mv', f'work/{old}/{name}', f'work/{new}/{name}')
        git(tmp_path, 'commit', '-qm', new)
        assert 'R100' in git(tmp_path, 'diff', '--name-status', '-M', 'HEAD~', 'HEAD')

    assert json.loads(index('--json'))['format_version'] == 1
    move('1-planned', '1-drafts')
    plan = tmp_path / 'work/1-drafts' / entry
    plan.write_text(plan.read_text().replace('[ ] First', '[x] First'))
    git(tmp_path, 'commit', '-qam', 'tick')
    index()
    readme = tmp_path / 'work/README.md'
    before = readme.read_bytes()
    assert json.loads(index('--json'))['format_version'] == 2
    move('1-drafts', '1-shelved')
    index()
    assert '- [Shelved](1-shelved/): 1' in readme.read_text()
    assert '| 1 |' not in readme.read_text()
    move('1-shelved', '1-drafts')
    index()
    assert readme.read_bytes() == before
    snapshot = json.loads(index('--json', '--no-history'))
    assert snapshot['format_version'] == 2 and snapshot['items'][0]['history'] == []
    data = json.loads(index('--json'))
    item, = data['items']
    assert data['format_version'] == 3
    assert item['state'] == 'waiting-on-owner' and item['rank'] == 1
    assert item['started'] is None
    events = item['history']
    assert [e['event'] for e in events] == ['created', 'moved', 'ticked', 'moved', 'moved']
    assert events[0]['folder'] == 'planned' and events[2]['step'] == 'First step.'
    assert [(e['from'], e['to']) for e in events[-2:]] == [('draft', 'shelved'), ('shelved', 'draft')]
    assert [e['commit'] for e in events] == git(tmp_path, 'rev-list', '--reverse', 'HEAD').splitlines()
    assert all(e['author'] == 't' and e['date'] == '2026-11-01T10:00:00Z' for e in events)
    sequence = tmp_path / 'work/sequence.md'
    for args, baseline in [((), data), (('--no-history',), snapshot)]:
        assert baseline.pop('sequence') is None
        del baseline['generated_at']
        for version, status in [(1, 'ready'), (2, 'invalid')]:
            plan = dict(version=version, batches={}, steps=[dict(id='pause', kind='break')])
            sequence.write_text(f'```sequence\n{json.dumps(plan)}\n```\n')
            projected = json.loads(index('--json', *args))
            assert projected.pop('sequence')['status'] == status
            del projected['generated_at']
            assert projected == baseline
    sequence.unlink()
    move('1-drafts', '3-done/2026-11')
    archived = json.loads(index('--json'))
    assert archived['format_version'] == 3 and archived['items'][0]['history'][:-1] == events


def test_work_index_keeps_creation_on_shelf_after_restore(tmp_path):
    project(tmp_path)
    git(tmp_path, 'init', '-q')
    write(tmp_path, 'work/0-ideas.md', '# Ideas\n')
    write(tmp_path, 'work/1-shelved/001-saved.md', PLAN)
    git(tmp_path, 'add', '-A')
    git(tmp_path, 'commit', '-qm', 'save')
    (tmp_path / 'work/1-drafts').mkdir()
    git(tmp_path, 'mv', 'work/1-shelved/001-saved.md', 'work/1-drafts/001-saved.md')
    git(tmp_path, 'commit', '-qm', 'restore')
    history = items(tmp_path)['001-saved']['history']
    assert [(e['event'], e.get('folder'), e.get('from'), e.get('to')) for e in history] == [
        ('created', 'shelved', None, None), ('moved', None, 'shelved', 'draft')]
