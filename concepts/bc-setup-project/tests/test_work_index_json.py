"""work_index.py --json: the work data a dashboard reads (reference page: body/work-data.md)."""
from contextlib import contextmanager
import hashlib
import os
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from hypothesis import HealthCheck, example, given, settings, strategies as st
import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "body/work_index.py"
README = "# Work\n\nIntro.\n\n<!-- work-index:start -->\n<!-- work-index:end -->\n"
AGENTS = "# demo\n\nStages: now, next, later\n"
ACTIVE = """# Dashboard data

Why: people want a dashboard. Second sentence.
Done when: it prints JSON.
Stage: now
Blocked by: 001-base
Kind: feature
Source: bc-plan-to-pipeline
Planned: bc-plan-to-pipeline 2026-11-25
Ready for agent: yes

## Steps

- [x] First step: does a thing.
  Notes: done 2026-11-25; see the test.
- [ ] Second step. Blocked by: First step. Notes: inline note here.
- [X] Third step
  spans two lines.

## Outcome

<Filled when the item is finished or dropped.>
"""
DONE = "# Base\n\nWhy: base.\nDone when: x.\n\n## Steps\n\n- [x] only\n\n## Outcome\n\nShipped it.\nTwo lines.\n"


def fixture(root):
    files = {
        "work/README.md": README,
        "work/0-ideas.md": "# Ideas\n",
        ".bc-agent/AGENTS.md": AGENTS,
        "work/2-active/025-dashboard-data/plan.md": ACTIVE,
        "work/1-planned/030-waiting.md": "# Waiting\n\nWhy: w.\nBlocked by: nothing\nWaiting on owner: which colour?\nNeeds owner: approve the colours once drafted.\nChanges UI: new colour picker in settings.\nPlan driver: self\nBuild driver: pi · anthropic/claude-opus-5-6:medium\nBuilt by: pi · anthropic/claude-opus-5-5:low\nPlanned by: antigravity · gemini-4-neon:high\nReviewed by: codex · openai-codex/gpt-6.1-terra:high\n",
        "work/3-done/2026-11/001-base/plan.md": DONE,
        "work/4-dropped/2026-11/002-gone.md": "# Gone\n\nWhy: g.\n\n## Outcome\n\nNot needed.\n",
    }
    for path, text in files.items():
        (root / path).parent.mkdir(parents=True, exist_ok=True)
        (root / path).write_text(text)
    return root


def run(root, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args, str(root / "work")], capture_output=True, text=True)


def snapshot(root):
    return {p: p.read_bytes() for p in sorted(root.rglob("*")) if p.is_file()}


def test_json_prints_every_item_with_header_steps_and_outcome(tmp_path):
    fixture(tmp_path)
    result = run(tmp_path, "--json")
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    assert data["warnings"] == []  # No order.md is required to rank the open items.
    assert data["format_version"] == 1
    assert data["stages"] == ["now", "next", "later"]
    assert [(i["folder"], i["name"]) for i in data["items"]] == [
        ("planned", "030-waiting"), ("active", "025-dashboard-data"), ("done", "001-base"), ("dropped", "002-gone")]
    active = data["items"][1]
    assert active == {
        "number": "025", "slug": "dashboard-data", "name": "025-dashboard-data", "folder": "active",
        "path": "2-active/025-dashboard-data/plan.md", "title": "Dashboard data",
        "header": {
            "why": "people want a dashboard. Second sentence.", "done_when": "it prints JSON.", "stage": "now",
            "blocked_by": "001-base", "kind": "feature", "needs_owner": None, "changes_ui": None, "source": "bc-plan-to-pipeline",
            "planned": "bc-plan-to-pipeline 2026-11-25", "ready_for_agent": "yes", "waiting_on_owner": None,
            "replanning": None, "rounds": None, "held_by": None,
            "plan_driver": None, "build_driver": None,
            "built_by": None, "planned_by": None, "reviewed_by": None, "issue": None, "extra": {},
        },
        "steps": [
            {"text": "First step: does a thing.", "checked": True, "notes": "done 2026-11-25; see the test.", "review": [], "gate": []},
            {"text": "Second step. Blocked by: First step.", "checked": False, "notes": "inline note here.", "review": [], "gate": []},
            {"text": "Third step\nspans two lines.", "checked": True, "notes": None, "review": [], "gate": []},
        ],
        "outcome": "<Filled when the item is finished or dropped.>",
        "history": [], "held_by": None, "replanning": None, "rounds": None, "spent": None,
        "state": "active", "waits_on": [], "blockers": [], "unblocks": [], "order": None, "rank": 1,
        "progress": {"done": 2, "total": 3}, "created": None, "started": None, "finished": None, "changed": None,
    }
    done, dropped = data["items"][2], data["items"][3]
    assert done["path"] == "3-done/2026-11/001-base/plan.md"
    assert done["outcome"] == "Shipped it.\nTwo lines."
    assert dropped["header"]["blocked_by"] is None and dropped["steps"] == []
    assert data["items"][0]["header"]["waiting_on_owner"] == "which colour?"
    assert data["items"][0]["header"]["needs_owner"] == "approve the colours once drafted."
    assert data["items"][0]["header"]["changes_ui"] == "new colour picker in settings."
    assert data["items"][0]["header"]["plan_driver"] == "self"
    assert data["items"][0]["header"]["build_driver"] == "pi · anthropic/claude-opus-5-6:medium"
    assert data["items"][0]["header"]["built_by"] == "pi · anthropic/claude-opus-5-5:low"
    assert data["items"][0]["header"]["planned_by"] == "antigravity · gemini-4-neon:high"
    assert data["items"][0]["header"]["reviewed_by"] == "codex · openai-codex/gpt-6.1-terra:high"


def test_json_writes_no_files(tmp_path):
    fixture(tmp_path)
    before = snapshot(tmp_path)
    assert run(tmp_path, "--json").returncode == 0
    assert snapshot(tmp_path) == before


def test_check_and_default_accept_valid_closed_items(tmp_path):
    fixture(tmp_path)
    assert run(tmp_path).returncode == 0
    assert "025-dashboard-data" in (tmp_path / "work/README.md").read_text()
    assert run(tmp_path, "--check").returncode == 0


def load_module():
    spec = importlib.util.spec_from_file_location("work_index", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


WORK_INDEX = load_module()
LINE = st.text(st.characters(blacklist_categories=("Cc", "Cs", "Zl", "Zp")), min_size=1, max_size=30).map(
    lambda s: s.strip()).filter(lambda s: s and "Notes:" not in s and not s.startswith(("-", "#")))


@given(st.lists(st.tuples(LINE, st.booleans(), st.one_of(st.none(), LINE)), max_size=6))
def test_steps_parse_inverts_plan_format(steps):
    body = "".join(f"- [{'x' if c else ' '}] {t}\n" + (f"  Notes: {n}\n" if n else "") for t, c, n in steps)
    text = f"# T\n\nWhy: w.\n\n## Steps\n\n{body}\n## Outcome\n\n"
    parsed = WORK_INDEX.parse_steps(text)
    assert [(s["text"], s["checked"], s["notes"]) for s in parsed] == steps


def test_json_does_not_read_body_bullets_as_header_lines(tmp_path):
    fixture(tmp_path)
    path = tmp_path / "work/2-active/025-dashboard-data/plan.md"
    path.write_text(ACTIVE + "\n- Held by: tool fixture since 2026-12-09 12:00 UTC\n- Source: a body note\n")
    result = subprocess.run([sys.executable, str(SCRIPT), "--json", str(tmp_path / "work")],
                            capture_output=True, text=True, check=True)
    active = next(item for item in json.loads(result.stdout)["items"] if item["name"] == "025-dashboard-data")
    assert active["header"]["source"] == "bc-plan-to-pipeline"
    assert active["header"]["held_by"] is None
    assert active["held_by"] is None


def test_json_uses_one_history_log_even_with_multiple_items_and_a_hold(tmp_path, monkeypatch, capsys):
    from test_work_index_history import git

    fixture(tmp_path)
    path = tmp_path / "work/2-active/025-dashboard-data/plan.md"
    path.write_text(ACTIVE.replace("## Steps", "Held by: pi worker since 2026-11-01 10:00 UTC\n\n## Steps"))
    git(tmp_path, "init", "-q")
    git(tmp_path, "add", "-A")
    git(tmp_path, "commit", "-qm", "initial")
    commands = []
    run_command = subprocess.run

    def record(command, *args, **kwargs):
        if command[0] == "git" and "log" in command:
            commands.append(command)
        return run_command(command, *args, **kwargs)

    monkeypatch.setattr(subprocess, "run", record)
    assert WORK_INDEX.main(["--json", str(tmp_path / "work")]) == 0
    data = json.loads(capsys.readouterr().out)
    assert len(commands) == 1, commands
    assert all(item["history"] for item in data["items"])
    assert data["items"][1]["held_by"]["committed"] == "2026-11-01T10:00:00Z"


def test_json_no_history_never_invokes_git(tmp_path, monkeypatch, capsys):
    fixture(tmp_path)
    path = tmp_path / "work/2-active/025-dashboard-data/plan.md"
    path.write_text(ACTIVE.replace("## Steps", "Held by: pi worker since 2026-11-01 10:00 UTC\n\n## Steps"))

    (tmp_path / "work/sequence.md").write_text(EXAMPLE)

    def reject(command, *args, **kwargs):
        raise AssertionError(f"Unexpected subprocess: {command}")

    monkeypatch.setattr(subprocess, "run", reject)
    assert WORK_INDEX.main(["--json", "--no-history", str(tmp_path / "work")]) == 0
    data = json.loads(capsys.readouterr().out)
    assert len(data["items"]) == 4
    assert all(item["history"] == [] for item in data["items"])
    held = data["items"][1]["held_by"]
    assert held["session"] == "worker"
    assert held["committed"] is None and held["age_seconds"] is None


@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.sampled_from(["1-drafts", "1-ready", "2-active", "3-done", "4-dropped"]),
       st.sampled_from([None, "", "choose an option"]), st.sampled_from([None, "", "yes"]),
       st.one_of(st.none(), st.lists(st.sampled_from(["002-done", "003-draft", "004-ready", "005-active",
                                                     "006-dropped", "007-unknown"]), max_size=8)),
       st.booleans())
@example(folder="1-drafts", waiting=None, replanning=None, blockers=None, has_ideas=True)
@example(folder="1-ready", waiting=None, replanning=None, blockers=["002-done"], has_ideas=True)
@example(folder="1-ready", waiting=None, replanning=None, blockers=["007-unknown"], has_ideas=True)
@example(folder="1-ready", waiting=None, replanning=None, blockers=["006-dropped"], has_ideas=True)
@example(folder="1-ready", waiting=None, replanning=None, blockers=None, has_ideas=True)
@example(folder="1-ready", waiting="", replanning=None, blockers=[], has_ideas=True)
@example(folder="1-ready", waiting=None, replanning="", blockers=[], has_ideas=True)
@example(folder="1-ready", waiting=None, replanning=None, blockers=["002-done"], has_ideas=False)
def test_json_ready_state_and_open_blockers_match_drain_inputs(tmp_path, folder, waiting, replanning, blockers, has_ideas):
    work = tmp_path / "work"
    for bucket, name in [("3-done", "002-done"), ("1-drafts", "003-draft"), ("1-ready", "004-ready"),
                         ("2-active", "005-active"), ("4-dropped", "006-dropped")]:
        path = work / bucket / f"{name}.md"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("# Blocker\n\nBlocked by: nothing\n")
    path = work / folder / "001-candidate.md"
    text = "# Candidate\n\n"
    if waiting is not None:
        text += f"Waiting on owner: {waiting}\n"
    if replanning is not None:
        text += f"Replanning: {replanning}\n"
    if blockers is not None:
        text += "Blocked by: " + (", ".join(blockers) or "nothing") + "\n"
    path.write_text(text)
    ideas = work / "0-ideas.md"
    if has_ideas:
        ideas.write_text("# Ideas\n")
    try:
        data = WORK_INDEX.work_data(work, ("now",), None, no_history=True)
    finally:
        path.unlink()
        ideas.unlink(missing_ok=True)
    item = next(item for item in data["items"] if item["name"] == "001-candidate")
    candidate = (folder == "1-ready" and waiting is None and replanning is None and blockers is not None
                 and all((work / "3-done" / f"{name}.md").is_file() for name in blockers))
    if folder not in ("3-done", "4-dropped"):
        if waiting is not None:
            assert item["state"] == "waiting-on-owner"
        elif replanning is not None:
            assert item["state"] == "replanning"
    assert (item["state"] == "ready") == candidate
    if folder == "1-ready" and waiting is None and replanning is None and not candidate:
        assert item["state"] == "waits-on"
    open_blockers = [name for name in dict.fromkeys(blockers or [])
                     if name in {"003-draft", "004-ready", "005-active"}]
    assert item["waits_on"] == ([] if folder in ("3-done", "4-dropped") else open_blockers)
    open_items = [item for item in data["items"] if item["folder"] not in ("done", "dropped")]
    lost_ranks = bool(open_items) and all(item["rank"] is None for item in open_items)
    ordering_warnings = [w for w in data["warnings"] if w["path"] in ("README.md", "0-ideas.md")]
    assert len(ordering_warnings) == int(lost_ranks)


def test_json_reports_dependency_graph_even_when_no_table_can_be_generated(tmp_path):
    work = fixture(tmp_path) / "work"
    plans = {
        "1-ready/101-first.md": "Blocked by: 103-third, 002-gone, 001-base, 102-second, 009-unknown, 103-third",
        "1-drafts/102-second.md": "Blocked by: 103-third",
        "1-drafts/103-third.md": "Blocked by: 101-first",
        "1-ready/104-missing.md": "",
        "1-planned/105-legacy.md": "Ready for agent: YES\nBlocked by: 001-base",
        "1-planned/106-legacy-draft.md": "Ready for agent: no\nBlocked by: nothing",
        "2-active/107-held.md": "Held by:\nBlocked by: 009-unknown",
        "2-active/108-replanning.md": "Held by: pi holder\nReplanning:\nBlocked by: nothing",
        "2-active/109-waiting.md": "Waiting on owner: approve\nReplanning: yes\nHeld by: pi holder\nBlocked by: nothing",
        "1-drafts/110-waiting-blank.md": "Waiting on owner: \nBlocked by: nothing",
        "4-dropped/111-dropped.md": "Waiting on owner: approve\nBlocked by: 103-third",
    }
    for rel, header in plans.items():
        path = work / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f"# Item\n\n{header}\n")
    (work / "order.md").write_text("1. 009-unknown\n3. 001-base\n4. 103-third\n9. 101-first\n10. 103-third\n")
    result = run(tmp_path, "--json", "--no-history")
    assert result.returncode == 0, result.stderr
    items = {item["number"]: item for item in json.loads(result.stdout)["items"]}
    assert items["101"]["waits_on"] == ["103-third", "102-second"]
    assert items["101"]["header"]["blocked_by"] == plans["1-ready/101-first.md"].removeprefix("Blocked by: ")
    assert items["101"]["blockers"] == ["102-second", "103-third"]
    assert items["103"]["unblocks"] == ["101-first", "102-second"]
    assert items["111"]["waits_on"] == items["111"]["blockers"] == items["111"]["unblocks"] == []
    assert {number: items[number]["state"] for number in ["101", "102", "104", "105", "106", "107", "108", "109", "110", "111"]} == {
        "101": "waits-on", "102": "waits-on", "104": "waits-on", "105": "ready", "106": "draft", "107": "held",
        "108": "replanning", "109": "waiting-on-owner", "110": "waiting-on-owner", "111": "dropped",
    }
    assert [items[num]["order"] for num in ("103", "101", "102", "001")] == [1, 2, None, None]
    assert all(item["rank"] is None for item in items.values())


def assert_json_ordering_error(root, path, message, *history_args):
    result = run(root, "--json", *history_args)
    result.check_returncode()
    data = json.loads(result.stdout)
    assert (data["warnings"], [item["rank"] for item in data["items"]]) == ([{
        "path": path, "message": message, "severity": "error",
    }], [None] * len(data["items"]))


@pytest.mark.parametrize("history_args", [(), ("--no-history",)], ids=["history", "no-history"])
def test_json_reports_unknown_owner_order_name(tmp_path, history_args):
    work = fixture(tmp_path) / "work"
    (work / "order.md").write_text("1. 099-unknown\n")
    assert_json_ordering_error(tmp_path, "README.md", "order.md: names unknown item 099-unknown", *history_args)


def test_json_reports_repeated_owner_order_name(tmp_path):
    work = fixture(tmp_path) / "work"
    (work / "order.md").write_text("1. 025-dashboard-data\n2. 025-dashboard-data\n")
    assert_json_ordering_error(tmp_path, "README.md", "order.md: names 025-dashboard-data more than once")

def test_json_reports_dependency_cycle(tmp_path):
    work = fixture(tmp_path) / "work"
    (work / "2-active/025-dashboard-data/plan.md").write_text(ACTIVE.replace("001-base", "030-waiting"))
    (work / "1-planned/030-waiting.md").write_text("# Waiting\n\nBlocked by: 025-dashboard-data\n")
    assert_json_ordering_error(tmp_path, "README.md", "dependency cycle: 025-dashboard-data -> 030-waiting -> 025-dashboard-data")


def test_json_reports_missing_ideas_file(tmp_path):
    work = fixture(tmp_path) / "work"
    (work / "0-ideas.md").unlink()
    assert_json_ordering_error(tmp_path, "0-ideas.md", "0-ideas.md: missing", "--no-history")


def test_json_with_only_closed_items_has_no_ordering_error(tmp_path):
    work = tmp_path / "work"
    closed = work / "3-done/2026-11/001-base.md"
    closed.parent.mkdir(parents=True)
    closed.write_text(DONE)
    result = run(tmp_path, "--json", "--no-history")
    result.check_returncode()
    data = json.loads(result.stdout)
    assert (data["warnings"], [item["rank"] for item in data["items"]]) == ([], [None])


def test_json_does_not_report_check_only_order_error_when_ranks_exist(tmp_path):
    work = fixture(tmp_path) / "work"
    (work / "order.md").write_text("1. 025-dashboard-data\n")
    run(tmp_path).check_returncode()
    check = run(tmp_path, "--check")
    result = run(tmp_path, "--json", "--no-history")
    result.check_returncode()
    data = json.loads(result.stdout)
    ranks = [item["rank"] for item in data["items"] if item["folder"] not in ("done", "dropped")]
    assert (check.returncode, "order.md does not list 030-waiting" in check.stderr, data["warnings"], ranks) == (
        1, True, [], [2, 1],
    )


def test_json_rank_matches_generated_rows_and_ideas_preserve_line_text(tmp_path):
    from datetime import datetime, timezone

    work = fixture(tmp_path) / "work"
    (work / "order.md").write_text("10. 030-waiting\n20. 025-dashboard-data\n")
    (work / "0-ideas.md").write_text("# Ideas\n\n- first\n  Not an idea\n-  second  \n- first\n")
    plan = work / "2-active/025-dashboard-data/plan.md"
    plan.write_text(ACTIVE.replace("  spans two lines.", "  - [x] Nested step."))
    assert run(tmp_path).returncode == 0
    before = datetime.now(timezone.utc)
    result = run(tmp_path, "--json", "--no-history")
    after = datetime.now(timezone.utc)
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    rows = [line.split(" | ")[1].split("](")[0][1:] for line in (work / "README.md").read_text().splitlines() if line.startswith(("| 1 |", "| 2 |"))]
    assert rows == ["025-dashboard-data", "030-waiting"]
    assert data["warnings"] == []
    assert {item["name"]: item["rank"] for item in data["items"] if item["rank"] is not None} == dict(zip(rows, [1, 2]))
    active = next(item for item in data["items"] if item["name"] == rows[0])
    assert active["order"] == 2
    assert active["progress"] == {"done": 2, "total": 3}
    assert all(item[key] is None for item in data["items"] for key in ("created", "started", "finished", "changed"))
    assert data["project"] == tmp_path.name and data["head"] is None
    assert before <= datetime.fromisoformat(data["generated_at"]) <= after
    assert data["ideas"]["count"] == 3 and data["ideas"]["items"] == ["first", "second", "first"]


def test_json_includes_issue_and_unknown_header_lines_but_not_known_labels_or_body(tmp_path):
    fixture(tmp_path)
    plan = tmp_path / "work/2-active/025-dashboard-data/plan.md"
    labels = "Issue:  #123  \nAssignee:  Dev One  \nRelease date:  later: maybe\nDependencies: none new\n"
    plan.write_text("Assignee: before title\n" + ACTIVE.replace("## Steps", f"{labels}\n## Steps")
                    + "\nAssignee: body\nCustom detail: body only\n")
    (tmp_path / "work/1-planned/030-waiting.md").write_text("# Waiting\n\nBlocked by: nothing\n\n## Outcome\n\nIssue: #456\n")
    result = run(tmp_path, "--json", "--no-history")
    assert result.returncode == 0, result.stderr
    waiting, active, *_ = json.loads(result.stdout)["items"]
    assert active["header"]["issue"] == "#123"
    assert active["header"]["extra"] == {"Assignee": "Dev One", "Release date": "later: maybe"}
    assert waiting["header"]["issue"] is None and waiting["header"]["extra"] == {}


def external_pair(tmp_path, monkeypatch, *, offline=True):
    monkeypatch.setenv('XDG_STATE_HOME', str(tmp_path))
    client = fixture(tmp_path / 'client')
    (client / 'work/1-planned/030-waiting.md').write_text(
        '# Client\n\nWhy: test\nBlocked by: schema:1000-api, schema:1000-api\nReady for agent: yes\n')
    schema = tmp_path / 'schema'
    (schema / 'work/3-done').mkdir(parents=True)
    registry = tmp_path / 'agent-concepts/projects.json'
    registry.parent.mkdir()
    projects = {'client': str(client), 'schema': str(schema)}
    if offline:
        projects['offline'] = str(tmp_path / 'missing')
    registry.write_text(json.dumps({'version': 1, 'projects': projects}))
    return client, schema, registry


def external_item(client, *args):
    result = run(client, '--json', *args)
    assert result.returncode == 0, result.stderr
    assert str(client.parent) not in result.stdout and 'private.bin' not in result.stdout
    return next(i for i in json.loads(result.stdout)['items'] if i['name'] == '030-waiting')


def test_qualified_punctuation_resolves_done(tmp_path, monkeypatch):
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    (schema / 'work/3-done/012-c++.md').write_text(DONE)
    plan = client / 'work/1-planned/030-waiting.md'
    plan.write_text(plan.read_text().replace('1000-api', '012-c++'))
    assert run(client, '--no-history').returncode == 0
    assert run(client, '--check', '--no-history').returncode == 0
    item = external_item(client, '--no-history')
    edge, = item['external_dependencies']
    assert edge['target'] == 'schema:012-c++' and edge['status'] == 'done'
    assert item['state'] == 'ready'


def test_exact_unique_done_only(tmp_path, monkeypatch):
    from itertools import combinations
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    work = schema / 'work'
    (work / '3-done/1000-other.md').write_text(DONE)
    stages = ['1-planned', '1-drafts', '1-ready', '1-shelved', '2-active', '3-done',
              '3-done/2026-11', '3-done/2026-12', '4-dropped', '4-dropped/2026-11']
    for count in range(3):
        for locations in combinations(stages, count):
            plans = [work / folder / '1000-api.md' for folder in locations]
            for plan in plans:
                plan.parent.mkdir(exist_ok=True, parents=True)
                plan.write_text(DONE)
            item = WORK_INDEX.work_data(client / 'work', ('now',), None, no_history=True)['items'][0]
            status = ('missing' if not count else 'ambiguous' if count > 1 else
                      'done' if locations[0].startswith('3-') else 'dropped' if locations[0].startswith('4-') else 'open')
            assert item['state'] == ('ready' if status == 'done' else 'waits-on')
            edge, = item['external_dependencies']
            assert edge['status'] == status and edge['direct'] and edge['reason']
            assert edge['target'] == 'schema:1000-api'
            assert edge['path'] == ['client:030-waiting', 'schema:1000-api']
            for plan in plans:
                plan.unlink()


def test_invalid_registry_never_clears_done(tmp_path, monkeypatch):
    client, schema, registry = external_pair(tmp_path, monkeypatch)
    (schema / 'work/3-done/1000-api.md').write_text(DONE)
    original = registry.read_text()
    registry.unlink()
    for invalid in [None, '', '{', '[]', '{}', '{"version":1,"projects":[]}',
                    original.replace('1,', 'true,'), original.replace('1,', '2,'),
                    original.replace('"schema":', '"schema":"/other","schema":'),
                    original.replace(str(schema), str(schema / "missing/..")),
                    original.replace(str(client), str(client / "missing/..")),
                    original.replace(str(schema), 'schema'), original.replace(str(client), str(tmp_path / 'alt/client')),
                    original.replace(str(tmp_path / 'missing'), str(client / '..' / 'client')),
                    original.replace(f'"{schema}"', 'false')]:
        if invalid is not None:
            registry.write_text(invalid)
        item = external_item(client, '--no-history')
        assert item['state'] == 'waits-on' and item['external_dependencies'][0]['status'] == 'unavailable'
        if invalid is None:
            assert not registry.exists()
    monkeypatch.delenv('XDG_STATE_HOME')
    monkeypatch.setenv('HOME', str(tmp_path))
    default = tmp_path / '.local/state/agent-concepts/projects.json'
    default.parent.mkdir(parents=True)
    default.write_text(original)
    assert external_item(client, '--no-history')['state'] == 'ready'


def test_linked_checkout_uses_local_items_only_after_identity_proof(tmp_path, monkeypatch):
    client, schema, registry = external_pair(tmp_path, monkeypatch)
    (schema / 'work/3-done/1000-api.md').write_text(DONE)
    main = tmp_path / 'main'
    subprocess.run(['git', 'init', '-q', str(main)], check=True)
    registry.write_text(registry.read_text().replace(str(client), str(main)))
    # Model Git's reciprocal linked checkout metadata without altering the host's worktree list.
    admin = main / '.git/worktrees/client'
    admin.mkdir(parents=True)
    (admin / 'HEAD').write_text('ref: refs/heads/client\n')
    (admin / 'commondir').write_text('../..\n')
    (admin / 'gitdir').write_text(str(client / '.git') + '\n')
    (client / '.git').write_text(f'gitdir: {admin}\n')
    assert external_item(client)['state'] == 'ready'
    monkeypatch.setenv('GIT_COMMON_DIR', str(main / '.git'))
    (admin / 'gitdir').write_text(str(main / '.git'))
    assert external_item(client)['state'] == 'waits-on'
    (client / '.git').unlink()
    assert external_item(client)['state'] == 'waits-on'
    trap = tmp_path / 'git'
    trap.write_text('#!/bin/sh\ntouch "$HOME/invoked"\nexit 1\n')
    trap.chmod(0o755)
    monkeypatch.setenv('HOME', str(tmp_path))
    monkeypatch.setenv('PATH', str(tmp_path) + ':/usr/bin')
    assert external_item(client, '--no-history')['state'] == 'waits-on'
    assert not (tmp_path / 'invoked').exists()


def add_extra_notes(work):
    notes = work / '0-brainstorming/done'
    notes.mkdir(parents=True)
    (notes / 'notes.md').write_text(DONE)
    (notes / 'private.bin').write_bytes(b'\xff')


@pytest.mark.parametrize('args', [(), ('--no-history',)])
def test_extra_notes_leave_live_wait_unchanged(tmp_path, monkeypatch, args):
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    work = schema / 'work'
    plan = work / '3-done/1000-api.md'
    plan.write_text(DONE)
    clean = external_item(client, *args)
    (work / '5-pending').mkdir()
    add_extra_notes(work)
    (work / '2-active').mkdir()
    for status in ('done', 'open', 'missing'):
        if status == 'open':
            plan = plan.rename(work / '2-active/1000-api.md')
        elif status == 'missing':
            plan.unlink()
        before = snapshot(tmp_path)
        item = external_item(client, *args)
        assert snapshot(tmp_path) == before
        assert item['external_dependencies'][0]['status'] == status
        assert item['external_dependencies_complete'] == (status != 'missing')
        assert item['state'] == ('ready' if status == 'done' else 'waits-on')
        for field in ('rank', 'waits_on', 'blockers'):
            assert item[field] == clean[field]


def test_extra_notes_are_not_opened(tmp_path, monkeypatch):
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    (schema / 'work/3-done/1000-api.md').write_text(DONE)
    add_extra_notes(schema / 'work')
    original = os.open

    def guard(name, flags, **kwargs):
        assert Path(name).name not in ('notes.md', 'private.bin')
        return original(name, flags, **kwargs)

    monkeypatch.setattr(os, 'open', guard)
    item = WORK_INDEX.work_data(client / 'work', ('now',), None, no_history=True)['items'][0]
    assert item['state'] == 'ready'


def test_extra_notes_reverse_impact_recovers(tmp_path, monkeypatch):
    client, schema, _ = external_pair(tmp_path, monkeypatch, offline=False)
    (schema / 'work/3-done/1000-api.md').write_text(DONE)
    for project in (client, schema):
        notes = project / 'work/0-brainstorming'
        notes.mkdir()
        (notes / 'private.bin').write_bytes(b'\xff')

    def check(offline=None):
        before = snapshot(tmp_path)
        result = run(client, '--reverse', 'schema:1000-api', '--no-history')
        assert snapshot(tmp_path) == before
        assert result.returncode == 0, result.stderr
        assert str(tmp_path) not in result.stdout and 'private.bin' not in result.stdout
        impact = json.loads(result.stdout)
        assert impact['complete'] == (offline is None)
        assert impact['unavailable_projects'] == ([offline] if offline else [])
        assert impact['status'] == ('unavailable' if offline == 'schema' else 'done')
        assert [r['item'] for r in impact['direct']] == ([] if offline == 'client' else ['client:030-waiting'])
        assert not impact['indirect']

    check()
    for project in (client, schema):
        candidate = project / 'work/0-brainstorming/1000-api.md'
        candidate.write_text(DONE)
        check(project.name)
        candidate.unlink()
        check()


@settings(max_examples=30, deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.lists(st.text('abc012.-', max_size=10), min_size=1, max_size=6),
       st.permutations(('notes', '.hidden', 'draft')), st.integers(0, 6), st.integers(100, 999999))
def test_extra_notes_snapshot_invariant(tmp_path, monkeypatch, names, siblings, depth, number):
    with TemporaryDirectory(dir=tmp_path) as root:
        client, schema, _ = external_pair(Path(root), monkeypatch, offline=False)
        (schema / 'work/3-done/1000-api.md').write_text(DONE)

        def answers():
            work = client / 'work'
            item = WORK_INDEX.work_data(work, ('now',), None, no_history=True)['items'][0]
            return item, WORK_INDEX.reverse_dependencies(work, 'schema:1000-api', True)

        baseline = answers()
        folders = [schema / 'work/0-brainstorming']
        for index, name in enumerate(names):
            folders.append(folders[-1] / (('d', '12-d')[index % 2] + name))
        folders[-1].mkdir(parents=True)
        for sibling in siblings:
            (folders[-1] / sibling).touch()
        assert answers() == baseline
        (folders[depth % len(folders)] / f'{number}-candidate').touch()
        item, impact = answers()
        assert item['external_dependencies'][0]['status'] == 'unavailable'
        assert impact['status'] == 'unavailable' and not impact['complete']


@pytest.mark.parametrize('bad', [
    'done/1000-api', '123-', '2026-12-26-idea.md', '.old/1000-api.md', 'root',
    'link', 'fifo', 'scan', 'recursion', 'budget', 'no-stage',
])
def test_extra_folder_cannot_hide_work(tmp_path, monkeypatch, bad):
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    stage = schema / 'work/3-done'
    notes = schema / 'work' / ('123-other' if bad == 'root' else '0-brainstorming')
    notes.mkdir()
    if bad == 'no-stage':
        stage.rmdir()
    else:
        (stage / '1000-api.md').write_text(DONE)
    if bad == 'link':
        (notes / 'link').symlink_to(stage)
    elif bad == 'fifo':
        os.mkfifo(notes / 'pipe')
    elif bad in ('scan', 'recursion', 'budget'):
        (notes / 'memo').touch()
        (stage / 'memo').touch()
        scandir = os.scandir

        @contextmanager
        def scan(fd):
            with scandir(fd) as entries:
                if isinstance(fd, int) and os.path.samestat(os.fstat(fd), notes.stat()):
                    if bad == 'scan':
                        raise OSError
                    if bad == 'recursion':
                        raise RecursionError
                if bad == 'budget' and isinstance(fd, int):
                    yield (e for e in entries for _ in range(25000 if e.name == 'memo' else 1))
                else:
                    yield entries

        monkeypatch.setattr(os, 'scandir', scan)
    elif bad == 'done/1000-api':
        (notes / bad).mkdir(parents=True)
    elif bad not in ('root', 'no-stage'):
        (notes / bad).parent.mkdir(exist_ok=True)
        (notes / bad).touch()
    item = WORK_INDEX.work_data(client / 'work', ('now',), None, no_history=True)['items'][0]
    assert item['external_dependencies'][0]['status'] == 'unavailable'
    assert not item['external_dependencies_complete'] and item['state'] == 'waits-on'


@pytest.mark.parametrize('bad', ['work', '3-done', '2026-11', '1000-api', 'plan.md',
                                 'missing', 'invalid', 'oversize', 'unsupported', 'unfiled', 'invalid-month'])
def test_unsafe_snapshot_cannot_clear_wait(tmp_path, monkeypatch, bad):
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    plan = schema / 'work/3-done/2026-11/1000-api/plan.md'
    plan.parent.mkdir(parents=True)
    plan.write_text(DONE)
    if bad == 'missing':
        plan.unlink()
    elif bad == 'invalid':
        plan.write_bytes(b'# \xff')
    elif bad == 'oversize':
        plan.write_text(DONE + 'a' * 1048576)
    elif bad == 'unsupported':
        (schema / 'work/5-pending').mkdir()
        (schema / 'work/5-pending/1000-api.md').write_text(DONE)
    elif bad == 'unfiled':
        archive = schema / 'work/4-dropped/unfiled'
        archive.mkdir(parents=True)
        (archive / '1000-api.md').write_text(DONE)
    elif bad == 'invalid-month':
        (schema / 'work/3-done/2026-13/1000-api').mkdir(parents=True)
    else:
        path = next(p for p in (plan, *plan.parents) if p.name == bad)
        escaped = path.rename(tmp_path / 'escaped')
        path.symlink_to(escaped)
    item = external_item(client, '--no-history')
    assert item['state'] == 'waits-on' and item['external_dependencies'][0]['status'] == 'unavailable'
    assert not item['external_dependencies_complete']


@pytest.mark.parametrize('args', [(), ('--no-history',)])
def test_live_external_wait_does_not_change_static_order(tmp_path, monkeypatch, args):
    client, schema, registry = external_pair(tmp_path, monkeypatch)
    trap = schema / '.bc-agent/scripts/work_index.py'
    trap.parent.mkdir(parents=True)
    trap.write_text(f'open("{tmp_path}/executed", "w").close()')
    (schema / '.bc-agent/work-index.toml').write_text('not valid TOML')
    work = client / 'work'
    names = ['030-waiting', '031-free']
    ready_names(work, names)
    (work / '1-ready/030-waiting.md').write_text('# Client\nBlocked by: schema:1000-api, schema:1000-api\n')
    (work / '1-planned/030-waiting.md').unlink()
    (work / 'order.md').write_text('1. 025-dashboard-data\n2. 030-waiting\n3. 031-free\n')
    query = dict(live=dict(folder='ready', take=2))
    prep = dict(id='prep', kind='plan', batch='pinned')
    progress = dict(INITIAL, frozen=dict(pinned=names), current=dict(
        id='prep', assignment=dict(step=prep, batch=query, items=names)))
    write_run(work, dict(saved=dict(items=names), later=query, pinned=query), [prep], progress)
    sequence, baseline = sequence_payload(client, *args)
    assert sequence['batches'] == dict(saved=dict(mode='fixed', items=names), later=dict(mode='live', items=names),
                                       pinned=dict(mode='frozen', items=names))

    def ordering(data):
        return [(i['name'], i['order'], i['rank']) for i in data['items']]

    assert run(client).returncode == 0
    before = snapshot(client)
    plan = schema / 'work/1-ready/1000-api/plan.md'
    plan.parent.mkdir(parents=True)
    plan.write_text('# Producer\nBlocked by: nothing\n')
    for folder, expected in [('1-ready', 'waits-on'), ('3-done/2026-12', 'ready'), ('2-active', 'waits-on')]:
        destination = schema / 'work' / folder / '1000-api'
        destination.parent.mkdir(parents=True, exist_ok=True)
        plan = plan.parent.rename(destination) / 'plan.md'
        seq, data = sequence_payload(client, *args)
        assert seq == sequence and ordering(data) == ordering(baseline)
        item = next(i for i in data['items'] if i['name'] == names[0])
        done = expected == 'ready'
        assert item['external_dependencies_complete']
        assert item['external_dependencies'] == [dict(target='schema:1000-api', direct=True,
            path=['client:030-waiting', 'schema:1000-api'], status='done' if done else 'open',
            reason='Unique completed item' if done else 'Item still open')]
        assert item['state'] == expected
        assert item['waits_on'] == item['blockers'] == []
        assert item['header']['blocked_by'] == 'schema:1000-api, schema:1000-api'
        assert item['rank'] == item['order'] == 2
        assert snapshot(client) == before
        assert run(client, '--check', '--verbose', '--no-history').returncode == 0
    registry.unlink()
    assert run(client, '--place').returncode == run(client).returncode == 0
    assert snapshot(client) == before and not (tmp_path / 'executed').exists()


def test_mixed_local_and_qualified_edges_keep_precedence(tmp_path, monkeypatch):
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    local = client / 'work/1-planned/030-waiting.md'
    local.write_text('# Client\nBlocked by: 025-dashboard-data, schema:1000-api, client:030-waiting\n')
    active = client / 'work/2-active/025-dashboard-data/plan.md'
    active.write_text(ACTIVE.replace('001-base', '001-base, schema:1000-api').replace(
        'Kind: feature', 'Held by: pi 1234 since 2026-11-25 16:00 UTC'))
    data = json.loads(run(client, '--json', '--no-history').stdout)
    waiting, held = data['items'][:2]
    assert waiting['waits_on'] == waiting['blockers'] == ['025-dashboard-data']
    assert [edge['status'] for edge in waiting['external_dependencies']] == ['missing', 'cycle']
    assert held['state'] == 'held' and held['external_dependencies'][0]['status'] == 'missing'


@given(st.lists(st.tuples(st.integers(0, 99999), st.text(st.characters(exclude_characters=',:/ ', exclude_categories=('C', 'Z')), min_size=1, max_size=12)),
                min_size=1, max_size=10))
def test_declarations_preserve_local_names_and_first_occurrence(values):
    names = [f'{number:03}-{slug}' for number, slug in values] + ['012-version-1.2', '003-café', '012-c++']
    names += [f'v2-api:{name}' for name in names
              if '\\' not in name and name.partition('-')[2] not in ('.', '..')]
    expected = []
    for name in names:
        if name not in expected:
            expected.append(name)
    raw = ', '.join(names + names)
    assert WORK_INDEX.blocker_names(raw) == expected
    for invalid in [',', ', nothing', ', :001-a', ', api:001-x/..']:
        with pytest.raises(WORK_INDEX.StageError):
            WORK_INDEX.blocker_names(raw + invalid)


@pytest.mark.parametrize('missing, done', [('002-missing', '001-base'),
                                           ('schema:002-missing', 'schema:1000-api')])
def test_duplicate_open_names_keep_their_own_waits(tmp_path, monkeypatch, missing, done):
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    (schema / 'work/3-done/1000-api.md').write_text(DONE)
    (client / 'work/1-planned/030-waiting.md').write_text(f'# Waiting\nBlocked by: {missing}\n')
    (client / 'work/2-active/030-waiting.md').write_text(f'# Active\nBlocked by: {done}\n')
    data = json.loads(run(client, '--json', '--no-history').stdout)
    waiting, active = [item for item in data['items'] if item['name'] == '030-waiting']
    assert waiting['state'] == 'waits-on'
    if ':' in missing:
        assert waiting['external_dependencies'][0]['target'] == missing
        assert active['external_dependencies'][0]['target'] == done


@settings(max_examples=70, deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.lists(st.tuples(st.integers(0, 4), st.integers(0, 4)), unique=True))
@example([(0, 4), (0, 1), (1, 4), (4, 3)])
@example([(0, 1), (1, 2), (1, 3), (2, 3)])
def test_mixed_graph_oracle(tmp_path, monkeypatch, edges):
    monkeypatch.setenv('XDG_STATE_HOME', str(tmp_path))
    registry = tmp_path / 'agent-concepts/projects.json'
    registry.parent.mkdir(exist_ok=True)
    roots = {key: str(tmp_path / key) for key in ('client', 'schema')}
    registry.write_text(json.dumps({'version': 1, 'projects': roots}))
    nodes = ['client:001-api', 'schema:001-api', 'schema:002-api', 'schema:003-api', 'client:004-api']
    for i, node in enumerate(nodes):
        key, name = node.split(':')
        stage = tmp_path / key / 'work/1-ready'
        stage.mkdir(parents=True, exist_ok=True)
        names = [nodes[j].removeprefix(key + ':') for source, j in edges if source == i]
        (stage / f'{name}.md').write_text('# Plan\nBlocked by: ' + (', '.join(names) or 'nothing') + '\n')
    closure = set(edges)
    for k in range(len(nodes)):
        closure |= {(i, j) for i, a in closure for b, j in closure if a == b == k}
    items = WORK_INDEX.work_data(tmp_path / 'client/work', ('now',), None, no_history=True)['items']
    item = next(i for i in items if i['name'] == '001-api')
    records = item.get('external_dependencies', [])
    # A client target belongs here only if reachable via some schema node.
    foreign = {j for i, j in closure if i == 0 and nodes[j].startswith('schema:')}
    expected = foreign | {j for i, j in closure if i in foreign}
    assert sorted(r['target'] for r in records) == sorted(nodes[j] for j in expected)
    assert any(r['status'] == 'cycle' for r in records) == any((j, j) in closure for j in expected)
    for record in records:
        j = nodes.index(record['target'])
        assert record['direct'] == (j in foreign and (0, j) in edges)
        path = record['path']
        assert path[0] == nodes[0] and path[-1] == record['target']
        assert all((nodes.index(a), nodes.index(b)) in edges for a, b in zip(path, path[1:]))
        assert (path[-1] in path[:-1]) == (record['status'] == 'cycle')
    for j, target in enumerate(nodes):
        impact = WORK_INDEX.reverse_dependencies(tmp_path / 'client/work', target, True)
        assert impact['complete']
        for direct, group in [(True, 'direct'), (False, 'indirect')]:
            assert sorted(r['item'] for r in impact[group]) == sorted(
                nodes[i] for i, end in closure if end == j and i != j and ((i, j) in edges) == direct)
            for record in impact[group]:
                path = record['path']
                assert path[0] == record['item'] and path[-1] == target
                assert all((nodes.index(a), nodes.index(b)) in edges for a, b in zip(path, path[1:]))


@pytest.mark.parametrize('first', [True, False])
def test_qualified_return_revisits_local_prefix(tmp_path, monkeypatch, first):
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    stage = schema / 'work/1-ready'
    stage.mkdir()
    (stage / '1000-api.md').write_text('# Producer\nBlocked by: client:002-b\n')
    local = client / 'work/1-planned'
    (local / '002-b.md').write_text('# Local\nBlocked by: 003-missing\n')
    names = ['002-b', 'schema:1000-api']
    (local / '030-waiting.md').write_text('# Waiting\nBlocked by: ' + ', '.join(names if first else names[::-1]))
    item = external_item(client, '--no-history')
    assert not item['external_dependencies_complete']
    missing = next(r for r in item['external_dependencies'] if r['status'] == 'missing')
    assert missing['path'] == ['client:030-waiting', 'client:002-b', 'client:003-missing']


def test_inherited_cycle_partial_and_reverse(tmp_path, monkeypatch):
    client, schema, registry = external_pair(tmp_path, monkeypatch)
    plan = schema / 'work/1-shelved/1000-api.md'
    plan.parent.mkdir()
    plan.write_text('# Producer\nBlocked by: client:030-waiting, missing:003-next\n')
    active = client / 'work/2-active/025-dashboard-data/plan.md'
    active.write_text(ACTIVE.replace('001-base', '030-waiting').replace(
        'Kind: feature', 'Held by: pi 1234 since 2026-11-25 16:00 UTC'))
    (client / 'work/3-done/2026-11/001-base/plan.md').write_text('# Done\nBlocked by: schema:1000-api\n')
    before = snapshot(tmp_path)
    data = json.loads(run(client, '--json', '--no-history').stdout)
    held = next(i for i in data['items'] if i['state'] == 'held')
    assert not held['external_dependencies_complete']
    producer, cycle, missing = held['external_dependencies']
    assert not producer['direct'] and producer['path'] == ['client:025-dashboard-data', 'client:030-waiting', 'schema:1000-api']
    assert cycle['status'] == 'cycle' and cycle['path'] == producer['path'] + ['client:030-waiting']
    assert missing['status'] == 'unavailable'
    query = ('--reverse', 'schema:1000-api', '--no-history')
    result = run(client, *query)
    assert result.returncode == 0 and str(tmp_path) not in result.stdout
    assert run(client, *query).stdout == result.stdout
    impact = json.loads(result.stdout)
    assert not impact['complete'] and impact['unavailable_projects'] == ['offline']
    assert impact['direct'] == [{'item': 'client:030-waiting', 'path': producer['path'][1:]}]
    assert impact['indirect'] == [{'item': 'client:025-dashboard-data', 'path': producer['path']}]
    assert snapshot(tmp_path) == before
    shelf = json.loads(run(client, '--reverse', 'client:030-waiting').stdout)
    assert 'schema:1000-api' in [item['item'] for item in shelf['direct']]
    registry.unlink()
    assert not json.loads(run(client, *query).stdout)['complete']


def test_cycle_closes_by_unqualified_local_edge(tmp_path, monkeypatch):
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    plan = schema / 'work/1-ready/1000-api.md'
    plan.parent.mkdir()
    plan.write_text('# Producer\nBlocked by: client:025-dashboard-data\n')
    (client / 'work/2-active/025-dashboard-data/plan.md').write_text(ACTIVE.replace('001-base', '030-waiting'))
    records = external_item(client, '--no-history')['external_dependencies']
    cycle, = [r for r in records if r['status'] == 'cycle']
    assert cycle['path'] == ['client:030-waiting', 'schema:1000-api', 'client:025-dashboard-data', 'client:030-waiting']


def test_shared_witness_budget(tmp_path, monkeypatch):
    client, schema, _ = external_pair(tmp_path, monkeypatch, offline=False)
    (schema / 'work/3-done/1000-api.md').write_text(DONE)
    stage = client / 'work/1-planned'
    (stage / '031-other.md').write_text((stage / '030-waiting.md').read_text())
    for limit in range(0, 901, 100):
        monkeypatch.setattr(WORK_INDEX, 'WITNESS_BUDGET', limit)
        items = WORK_INDEX.work_data(client / 'work', ('now',), None, no_history=True)['items']
        consumers = [i for i in items if i['name'] in ('030-waiting', '031-other')]
        # Two short direct witnesses each cost between 300 and 400 bytes.
        expected = 0 if limit <= 300 else 1 if limit <= 600 else 2
        assert sum(i['external_dependencies_complete'] for i in consumers) == expected
        assert sum(len(i['external_dependencies']) for i in consumers) == expected
        assert sum(i['state'] == 'waits-on' for i in consumers) == 2 - expected
        impact = WORK_INDEX.reverse_dependencies(client / 'work', 'schema:1000-api', True)
        assert impact['complete'] == (expected == 2)
        assert len(impact['direct']) == expected


def test_reverse_indirect_witness_budget(tmp_path, monkeypatch):
    client, schema, _ = external_pair(tmp_path, monkeypatch, offline=False)
    (schema / 'work/3-done/1000-api.md').write_text(DONE)
    (client / 'work/1-planned/031-other.md').write_text('# Other\nBlocked by: 030-waiting\n')
    monkeypatch.setattr(WORK_INDEX, 'WITNESS_BUDGET', 700)
    impact = WORK_INDEX.reverse_dependencies(client / 'work', 'schema:1000-api', True)
    assert not impact['complete'] and not impact['indirect']
    assert [r['item'] for r in impact['direct']] == ['client:030-waiting']


def test_cycle_witness_budget(tmp_path, monkeypatch):
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    stage = schema / 'work/1-ready'
    stage.mkdir()
    (stage / '1000-api.md').write_text('# Producer\nBlocked by: 1000-api\n')
    # Fits a direct path but not the three-entry cycle witness.
    monkeypatch.setattr(WORK_INDEX, 'WITNESS_BUDGET', 350)
    items = WORK_INDEX.work_data(client / 'work', ('now',), None, no_history=True)['items']
    item = next(i for i in items if i['name'] == '030-waiting')
    assert not item['external_dependencies_complete'] and not item['external_dependencies']
    assert item['state'] == 'waits-on'


def test_deep_chain_single_foreign_scan(tmp_path, monkeypatch):
    import os
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    stage = schema / 'work/1-ready'
    stage.mkdir()
    for i in range(1000, 2100):
        (stage / f'{i}-api.md').write_text(f'# Producer\nBlocked by: {i+1}-api\n')
    (schema / 'work/3-done/2100-api.md').write_text('# Done\nBlocked by: offline:001-ignore\n')
    original = os.scandir
    scans = []

    def count_scan(fd):
        if isinstance(fd, int) and os.path.samestat(os.fstat(fd), stage.stat()):
            scans.append(fd)
        return original(fd)

    monkeypatch.setattr(os, 'scandir', count_scan)
    item = WORK_INDEX.work_data(client / 'work', ('now',), None, no_history=True)['items'][0]
    records = item['external_dependencies']
    assert len(scans) == 1 and len(records) == 1101
    assert records[-1]['status'] == 'done' and len(records[-1]['path']) == 1102
    assert item['external_dependencies_complete']


def test_client_fixture_replay(tmp_path, monkeypatch):
    reference = SCRIPT.with_name('work-data.md').read_text()
    fixtures = json.loads(reference.split('### Client fixtures')[1].split('```json')[1].split('```')[0])
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    plan = schema / 'work/1-ready/1000-api.md'
    plan.parent.mkdir()
    plan.write_text('# Producer\nBlocked by: nothing\n')
    for case in ('before', 'after', 'before', 'cycle', 'partial'):
        if case in ('before', 'after'):
            plan = plan.rename(schema / 'work' / ('3-done' if case == 'after' else '1-ready') / plan.name)
        else:
            target = 'client:030-waiting' if case == 'cycle' else 'offline:010-base'
            plan.write_text(f'# Producer\nBlocked by: {target}\n')
        item = external_item(client, '--no-history')
        assert {k: item[k] for k in fixtures[case]} == fixtures[case]
        if case == 'before':
            assert item['waits_on'] == [] and 'link' not in item['external_dependencies'][0]
    legacy = fixtures['legacy']
    assert legacy['header']['blocked_by'] == item['header']['blocked_by'] and 'external_dependencies' not in legacy
    assert json.loads(run(client, '--reverse', 'schema:1000-api').stdout) == fixtures['impact']


def test_qualified_return_follows_consumer_local_blockers(tmp_path, monkeypatch):
    client, schema, _ = external_pair(tmp_path, monkeypatch)
    plan = schema / 'work/1-ready/1000-api.md'
    plan.parent.mkdir()
    plan.write_text('# Producer\nBlocked by: client:025-dashboard-data\n')
    records = external_item(client, '--no-history')['external_dependencies']
    assert records[-1]['path'] == ['client:030-waiting', 'schema:1000-api', 'client:025-dashboard-data', 'client:001-base']
    assert records[-1]['status'] == 'done' and not records[-1]['direct']


def sequence_payload(root, *args):
    result = run(root, '--json', *args)
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    del data['generated_at']
    return data.pop('sequence'), data


@pytest.mark.parametrize('args', [(), ('--no-history',)])
def test_sequence_absent(tmp_path, args):
    fixture(tmp_path)
    before = snapshot(tmp_path)
    assert sequence_payload(tmp_path, *args)[0] is None
    assert snapshot(tmp_path) == before


INITIAL = dict(seen=None, completed=[], current=None, frozen={}, results={}, stop=None, suggestions={})
EXAMPLE = '''```sequence
{"version":1,"batches":{},"steps":[
  {"id":"read","kind":"task","text":"Read handoffs"},
  {"id":"pause","kind":"break"}]}
```
'''


@pytest.mark.parametrize('folder', ['1-planned', '1-drafts', '1-shelved'])
@pytest.mark.parametrize('args', [(), ('--no-history',)])
def test_sequence_example(tmp_path, folder, args):
    work = fixture(tmp_path) / 'work'
    if folder != '1-planned':
        (work / '1-planned').rename(work / folder)
    path = work / 'sequence.md'
    (work / 'sequence.md.lock').touch()
    absent, baseline = sequence_payload(tmp_path, *args)
    assert absent is None and not path.exists()
    for document, status in [(EXAMPLE, 'ready'), ('bad', 'invalid'),
                             (EXAMPLE.replace('"version":1', '"version":2'), 'invalid')]:
        path.write_text(document)
        before = snapshot(tmp_path)
        seq, data = sequence_payload(tmp_path, *args)
        assert data == baseline and snapshot(tmp_path) == before
        assert seq['status'] == status
        if status == 'ready':
            assert seq['steps'] == [{'id': key, 'status': 'upcoming'} for key in ('read', 'pause')]


@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.lists(st.from_regex('[a-z0-9]+(-[a-z0-9]+)*', fullmatch=True), unique=True, max_size=10),
       st.data(), st.sampled_from(['\n', '\r\n']), st.sampled_from([None, 0, 2]))
def test_sequence_round_trip(tmp_path, capsys, names, data, newline, indent):
    work = fixture(tmp_path) / 'work'
    path = work / 'sequence.md'
    path.unlink(missing_ok=True)

    def payload():
        assert WORK_INDEX.main(['--json', '--no-history', str(work)]) == 0
        output = json.loads(capsys.readouterr().out)
        del output['generated_at']
        return output.pop('sequence'), output

    _, baseline = payload()
    steps = []
    for name in names:
        step = {'id': name, 'kind': data.draw(st.sampled_from(['task', 'break']))}
        if step['kind'] == 'task' or data.draw(st.booleans()):
            step['text'] = data.draw(st.text().filter(str.strip))
        steps.append(step)
    plan = dict(version=1, batches={}, steps=data.draw(st.permutations(steps))[:data.draw(st.integers(0, len(names)))])
    content = (json.dumps(plan, ensure_ascii=False, indent=indent) + '\n').replace('\n', newline).encode()
    digest = hashlib.sha256(content).hexdigest()
    doc = b'```sequence' + newline.encode() + content + b'```\n'
    for prefix, seen in [(b'', None), (b'# prose\n', None), (b'# prose\n', digest), (b'', '0' * 64)]:
        progress = dict(INITIAL, seen=seen)
        raw = prefix + doc
        if seen:
            raw += b'```progress\n' + json.dumps(progress).encode() + b'\n```'
        path.write_bytes(raw)
        seq, ordinary = payload()
        assert ordinary == baseline
        assert seq == {
            'revision': hashlib.sha256(raw).hexdigest(), 'planRevision': digest, 'plan': plan,
            'progress': progress, 'pending': seen != digest, 'status': 'ready', 'diagnostics': [],
            'steps': [{'id': step['id'], 'status': 'upcoming'} for step in plan['steps']], 'batches': {}}

    # Append a malformed step after a valid prefix; never expose even that prefix.
    name = max(names, key=len, default='') + '0'
    bad = data.draw(st.sampled_from([
        {'id': name + '-', 'kind': 'break'}, {'id': name, 'kind': 'task'},
        {'id': name, 'kind': 'break', 'text': None}, {'id': name, 'kind': 'unknown'},
    ]))
    malformed = dict(plan, steps=[*plan['steps'], bad])
    path.write_text('```sequence\n' + json.dumps(malformed) + '\n```')
    seq, ordinary = payload()
    assert_invalid_sequence(seq)
    assert ordinary == baseline


def assert_invalid_sequence(seq):
    assert seq['status'] == 'invalid' and seq['steps'] == []
    assert all(seq[key] is None for key in ('plan', 'progress', 'pending', 'batches'))
    assert seq['diagnostics'] and all(d['message'] and 'id' in d for d in seq['diagnostics'])


@pytest.mark.parametrize('bad', [
    '', '```progress\n{}\n```', EXAMPLE * 2, EXAMPLE[:-4], EXAMPLE.replace('```', '~~~'),
    EXAMPLE.replace('```sequence', '```sequence '), EXAMPLE + '```progress\n{}\n```\n' * 2,
    '```sequence\n[]\n```', '```sequence\n{\n```', EXAMPLE.replace('"pause"', '"read"'),
    EXAMPLE.replace('"pause"', '"Bad!"'), EXAMPLE.replace('"pause"', '"a--b"'),
    EXAMPLE.replace('"pause"', '"a","id":"b"'), EXAMPLE.replace('"break"', '"investigate"'),
    EXAMPLE.replace('"break"', '"break","acceptAll":true'), EXAMPLE.replace('"break"', '[]'),
    EXAMPLE.replace('Read handoffs', '  '), EXAMPLE.replace('Read handoffs', r'\ud800'),
    EXAMPLE.replace('"Read handoffs"', 'NaN'), EXAMPLE.replace('"version":1', '"version":true'),
    EXAMPLE.replace('"version":1', '"version":1.0'), EXAMPLE.replace('{}', '{"later":{}}'),
    EXAMPLE.replace('"steps"', '"extra":1,"steps"'), EXAMPLE + '```progress\n{}\n```',
    EXAMPLE + '```progress\n' + json.dumps(dict(INITIAL, current={'id': 'read'})) + '\n```',
    EXAMPLE + '```progress\n' + json.dumps(dict(INITIAL, seen=False)) + '\n```',
])
def test_sequence_invalid(tmp_path, bad):
    path = fixture(tmp_path) / 'work/sequence.md'
    path.write_text(bad)
    seq, data = sequence_payload(tmp_path, '--no-history')
    assert_invalid_sequence(seq)
    assert seq['revision'] == hashlib.sha256(path.read_bytes()).hexdigest()
    assert data['items'] and not data['warnings']


def test_sequence_unsafe_source(tmp_path, monkeypatch):
    path = fixture(tmp_path) / 'work/sequence.md'
    target = tmp_path / 'outside'
    path.symlink_to(target)
    assert_invalid_sequence(sequence_payload(tmp_path)[0])
    target.write_text(EXAMPLE)
    assert_invalid_sequence(sequence_payload(tmp_path)[0])
    path.unlink()
    path.mkdir()
    assert_invalid_sequence(sequence_payload(tmp_path)[0])
    path.rmdir()
    os.mkfifo(path)
    assert_invalid_sequence(sequence_payload(tmp_path)[0])
    path.unlink()
    path.write_bytes(b'\xff' + EXAMPLE.encode())
    assert_invalid_sequence(sequence_payload(tmp_path)[0])
    path.write_text(EXAMPLE)

    def deny(*args, **kwargs):
        raise PermissionError('denied')

    with monkeypatch.context() as patch:
        patch.setattr(os, 'open', deny)
        assert_invalid_sequence(WORK_INDEX.read_sequence(path))


def test_sequence_standalone(tmp_path):
    root = fixture(tmp_path / 'project')
    installed = root / '.bc-agent/scripts/work_index.py'
    installed.parent.mkdir()
    installed.write_bytes(SCRIPT.read_bytes())
    launcher = tmp_path / 'index.py'
    launcher.symlink_to(installed)
    (tmp_path / 'sequence.md').write_text('wrong directory')
    assert run(root).returncode == 0
    before = run(root, '--check', '--no-history')
    path = root / 'work/sequence.md'
    path.write_text('broken')
    after = run(root, '--check', '--no-history')
    assert (after.returncode, after.stderr) == (before.returncode, before.stderr)
    assert EXAMPLE in SCRIPT.with_name('work-data.md').read_text()
    path.write_text(EXAMPLE)
    for args in [(), ('project/work',), (root / 'work',)]:
        output = subprocess.check_output([sys.executable, launcher, '--json', '--no-history', *args], cwd=tmp_path)
        assert json.loads(output)['sequence']['status'] == 'ready'


@pytest.mark.skipif(sys.platform != 'linux', reason='Linux address-space budget')
@pytest.mark.parametrize('args', [(), ('--no-history',)])
@pytest.mark.parametrize('source', ['fence_flood', 'oversized', 'one_over'])
def test_sequence_read_budget(tmp_path, args, source):
    path = fixture(tmp_path) / 'work/sequence.md'
    _, baseline = sequence_payload(tmp_path, *args)
    if source == 'fence_flood':
        raw = b'```\n' * 524288
        path.write_bytes(raw)
    else:
        path.write_text(EXAMPLE)
        with path.open('ab') as stream:
            stream.truncate(128 * 1024**2 if source == 'oversized' else 2 * 1024**2 + 1)
    result = subprocess.run(['bash', '-c', 'ulimit -v 65536 && exec "$@"', 'index',
                             sys.executable, str(SCRIPT), '--json', *args, str(path.parent)],
                            capture_output=True, text=True)
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    del data['generated_at']
    seq = data.pop('sequence')
    assert_invalid_sequence(seq)
    if source == 'fence_flood':
        assert seq['revision'] == hashlib.sha256(raw).hexdigest()
    else:
        assert seq['revision'] is None and seq['planRevision'] is None
    assert data == baseline


def write_run(work, batches, steps, progress=None):
    doc = '```sequence\n' + json.dumps(dict(version=1, batches=batches, steps=steps)) + '\n```\n'
    if progress is not None:
        doc += '```progress\n' + json.dumps(progress) + '\n```\n'
    (work / 'sequence.md').write_text(doc)


def project_run(work, capsys):
    assert WORK_INDEX.main(['--json', '--no-history', str(work)]) == 0
    return json.loads(capsys.readouterr().out)['sequence']


def ready_names(work, names):
    (work / "2-active/025-dashboard-data/plan.md").write_text(ACTIVE.replace("Ready for agent: yes", ""))
    ready = work / '1-ready'
    ready.mkdir(exist_ok=True)
    for name in names:
        (ready / f'{name}.md').write_text('# Test\nBlocked by: nothing\n')
    (work / 'order.md').write_text(''.join(f'{i}. {name}\n' for i, name in enumerate(names, 1)))


NAMES = ['012-intro', '018-index', '021-map', '1000-c++']


@pytest.mark.parametrize('definition, expected', [
    (dict(items=['012-readme.md']), ['012-readme.md']),
    (dict(live=dict(folder='ready', take=1)), ['011-test']),
])
def test_sequence_exact_index_names(tmp_path, capsys, definition, expected):
    work = fixture(tmp_path) / 'work'
    ready_names(work, ['011-test', '012-readme.md'])
    write_run(work, dict(batch=definition), [])
    seq = project_run(work, capsys)
    assert not seq['diagnostics']
    assert seq['batches']['batch']['items'] == expected


# Generate public names, not filenames. Bias toward extension-like suffixes.
slug = st.text(st.characters(exclude_characters=' /\\:,', exclude_categories=('C', 'Z')), min_size=1, max_size=16)
index_name = st.builds('{}-{}{}'.format, st.from_regex(r'[0-9]{3,10}', fullmatch=True), slug, st.sampled_from(['', '.md']))
occupied = {'001-base', '002-gone', '025-dashboard-data', '030-waiting', '999-new'}
index_names = st.lists(index_name.filter(lambda name: name not in occupied), min_size=4, max_size=4, unique=True)


@settings(max_examples=40, suppress_health_check=[HealthCheck.function_scoped_fixture])
@example(['000-0.md', '001-0.md', '002-0', '003-0'], [3, 2, 1, 0], 1, [])
@given(index_names, st.permutations(range(4)), st.integers(0, 2), st.sampled_from([
    [], [1], ['012'], ['012-'], ['012-a\\b'], ['012-a', '012-a'], ['012-../x'], ['a:012-a']]))
def test_sequence_membership(tmp_path_factory, capsys, ranked, order, divider, bad):
    fixed = [ranked[i] for i in order]
    work = fixture(tmp_path_factory.mktemp('membership')) / 'work'
    ready_names(work, ranked)
    batches = dict(saved=dict(items=fixed), next=dict(live=dict(folder='ready', take=2, exclude=[ranked[0]])))
    steps = [dict(id=f'd{i}', kind='deliver', batch='next', items=[ranked[i]]) for i in (1, 2)]
    steps.insert(divider, dict(id='pause', kind='break'))
    write_run(work, batches, steps)
    seq = project_run(work, capsys)
    assert seq['status'] == 'ready' and not seq['diagnostics']
    assert seq['batches'] == dict(saved=dict(mode='fixed', items=fixed), next=dict(mode='live', items=ranked[1:3]))
    write_run(work, dict(batches, saved=dict(items=bad)), steps)
    assert_invalid_sequence(project_run(work, capsys))
    write_run(work, batches, [*steps, dict(id='extra', kind='deliver', batch='next', items=[ranked[1]])])
    assert_invalid_sequence(project_run(work, capsys))


@settings(max_examples=20, suppress_health_check=[HealthCheck.function_scoped_fixture])
@example(['000-0.md', '001-0', '002-0', '003-0'], '3-done', 1)
@given(index_names, st.sampled_from(['3-done', '2-active', '1-drafts']), st.integers(0, 2))
def test_sequence_freeze(tmp_path_factory, capsys, ranked, folder, divider):
    work = fixture(tmp_path_factory.mktemp('freeze')) / 'work'
    ready_names(work, ranked)
    query = dict(live=dict(folder='ready', take=2))
    batches = dict(fixed=dict(items=ranked[:2]), pinned=query, preview=query)
    prep = dict(id='prep', kind='plan', batch='pinned')
    parts = [dict(id=f'd{i}', kind='deliver', batch='pinned', items=[ranked[i]]) for i in range(2)]
    parts.insert(divider, dict(id='pause', kind='break'))
    progress = dict(INITIAL, frozen=dict(pinned=ranked[:2]), current=dict(
        id='prep', assignment=dict(step=prep, batch=query, items=ranked[:2])))
    write_run(work, batches, [prep, *parts], progress)
    assert project_run(work, capsys)['status'] == 'running'
    ready_names(work, ['999-new', *ranked[::-1]])
    (work / folder).mkdir(exist_ok=True)
    moved = (work / '1-ready' / (ranked[0] + '.md')).rename(work / folder / (ranked[0] + '.md'))
    seq = project_run(work, capsys)
    assert not seq['diagnostics']
    assert seq['batches'] == dict(fixed=dict(mode='fixed', items=ranked[:2]),
                                  pinned=dict(mode='frozen', items=ranked[:2]),
                                  preview=dict(mode='live', items=['999-new', ranked[-1]]))
    delivery = next(part for part in parts if part['kind'] == 'deliver')
    revised = [prep, delivery, *[p for p in parts if p != delivery]]
    progress.update(completed=[dict(progress['current'], outcome='planned')], current=dict(
        id=delivery['id'], assignment=dict(step=delivery, batch=query, items=ranked[:2])))
    write_run(work, batches, revised, progress)
    assert project_run(work, capsys)['status'] == 'running'
    moved.unlink()
    seq = project_run(work, capsys)
    assert {d['id'] for d in seq['diagnostics']} == {'fixed', 'pinned', 'preview'}
    assert seq['batches']['pinned']['items'] == ranked[:2]
    progress['current']['assignment']['items'] = ranked[1::-1]
    write_run(work, batches, revised, progress)
    assert project_run(work, capsys)['status'] == 'conflict'


@settings(max_examples=30, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.lists(st.sampled_from(['a', 'b', 'c']), unique=True), st.booleans(),
       st.sampled_from(['decision', 'evidence', 'accepted', 'findings', 'id', 'text']))
def test_sequence_results(tmp_path, capsys, accepted, opted, mutation):
    work = fixture(tmp_path) / 'work'
    first = dict(id='one', kind='investigate', text='Check links', acceptAll=opted)
    second = dict(id='two', kind='investigate', text='Check links')
    act = {'id': 'fix', 'kind': 'act', 'from': 'one', 'text': 'Plan accepted repairs'}
    steps = [first, second, act]
    result = dict(findings=[dict(id=k, text='Fix ' + k) for k in 'abc'], evidence='report',
                  decision='preapproved' if opted else 'reviewed', accepted=list('abc') if opted else accepted)
    other = dict(findings=[dict(id='a', text='Different')], evidence='other', decision='reviewed', accepted=[])
    completed = [dict(id=s['id'], assignment=dict(step=s), outcome='checked') for s in steps[:2]]
    progress = dict(INITIAL, completed=completed, results=dict(one=result, two=other),
                    current=dict(id='fix', assignment=dict(step=act, result=result)))
    write_run(work, {}, steps, progress)
    seq = project_run(work, capsys)
    assert seq['status'] == 'running' and seq['progress'] == progress
    write_run(work, {}, [first, second, {**act, 'from': 'two'}], progress)
    assert project_run(work, capsys)['status'] == 'conflict'
    write_run(work, {}, [dict(first, acceptAll=not opted), second, act], progress)
    assert project_run(work, capsys)['status'] == 'conflict'
    for wrong in [other, dict(result, findings=other['findings']), dict(result, evidence='changed')]:
        progress['current']['assignment']['result'] = wrong
        write_run(work, {}, steps, progress)
        assert project_run(work, capsys)['status'] == 'conflict'
    bad = dict(decision='unknown', evidence=' ', accepted=['z'], findings=[*result['findings'], result['findings'][0]],
               id='BAD', text='')
    if mutation in ('id', 'text'):
        result['findings'][0][mutation] = bad[mutation]
    else:
        result[mutation] = bad[mutation]
    progress['current']['assignment']['result'] = result
    write_run(work, {}, steps, progress)
    assert_invalid_sequence(project_run(work, capsys))


def test_sequence_pending(tmp_path, capsys):
    work = fixture(tmp_path) / 'work'
    step = dict(id='check', kind='investigate', text='Check')
    act = {'id': 'fix', 'kind': 'act', 'from': 'check', 'text': 'Fix'}
    result = dict(findings=[dict(id='a', text='Repair')], decision='pending', accepted=[], evidence='report')
    current = dict(id='check', assignment=dict(step=step))
    progress = dict(INITIAL, current=current, results=dict(check=result))
    write_run(work, {}, [step, act], progress)
    assert project_run(work, capsys)['status'] == 'running'
    progress.update(completed=[dict(current, outcome='done')], current=dict(id='fix', assignment=dict(step=act, result=result)))
    for decision, ids, opt in [('pending', [], False), ('pending', ['a'], False), ('preapproved', ['a'], False),
                              ('preapproved', [], True), ('reviewed', ['a', 'a'], False)]:
        step['acceptAll'] = opt
        result.update(decision=decision, accepted=ids)
        write_run(work, {}, [step, act], progress)
        assert project_run(work, capsys)['status'] in ('invalid', 'conflict')


@pytest.mark.parametrize('args', [(), ('--no-history',)])
def test_sequence_published_batch_example(tmp_path, args):
    work = fixture(tmp_path) / 'work'
    ready_names(work, NAMES)
    example = SCRIPT.with_name('work-data.md').read_text().split('```sequence\n')[2].split('```')[0]
    (work / 'sequence.md').write_text('```sequence\n' + example + '```\n')
    seq, _ = sequence_payload(tmp_path, *args)
    assert seq['status'] == 'ready' and not seq['diagnostics']
    assert seq['batches'] == dict(docs=dict(mode='fixed', items=NAMES[:2]), later=dict(mode='live', items=NAMES[:2]))
    assert [s['id'] for s in seq['steps']] == ['read', 'prep', 'first', 'pause', 'second', 'links', 'fix', 'finish']
    # Ambiguity even outside the first N: no trusting a candidate with multiple lifecycle records.
    duplicate = work / '3-done/1000-c++.md'
    duplicate.write_text(DONE)
    seq, _ = sequence_payload(tmp_path, *args)
    assert seq['status'] == 'ready' and seq['batches']['later']['items'] is None
    assert [d['id'] for d in seq['diagnostics']] == ['later']
    duplicate.unlink()
    (work / '1-ready/012-intro.md').rename(work / '1-ready/012-other.md')
    seq, data = sequence_payload(tmp_path, *args)
    assert seq['status'] == 'ready' and data['warnings']
    assert seq['batches']['docs']['items'] == NAMES[:2] and seq['batches']['later']['items'] is None
    assert {d['id'] for d in seq['diagnostics']} == {'docs', 'later'}


@settings(suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.sampled_from(['ready', 'draft']), st.integers(1, 10**30), st.sampled_from([0, -1, 1.5, True, None, '2']),
       st.sampled_from(['task', 'plan', 'deliver', 'break', 'act']))
def test_sequence_grammar(tmp_path, capsys, folder, count, bad, kind):
    work = fixture(tmp_path) / 'work'
    live = dict(folder=folder, take=count)
    batches = dict(b=dict(live=live))
    investigation = dict(id='source', kind='investigate', text='Check')
    act = {'id': 'fix', 'kind': 'act', 'from': 'source', 'text': 'Fix'}
    write_run(work, batches, [investigation, act])
    seq = project_run(work, capsys)
    assert seq['status'] == 'ready' and seq['batches']['b']['items'] is None
    assert [d['id'] for d in seq['diagnostics']] == ['b']
    for query in [dict(live, take=bad), dict(live, folder='active'), dict(live, exclude=[bad]), dict(live, other=0)]:
        write_run(work, dict(b=dict(live=query)), [])
        assert_invalid_sequence(WORK_INDEX.read_sequence(work / 'sequence.md'))
    wrong = dict(id='wrong', kind=kind, text='Wrong', acceptAll=True)
    if kind in ('plan', 'deliver'):
        wrong['batch'] = 'b'
    if kind == 'act':
        wrong['from'] = 'source'
    write_run(work, batches, [investigation, wrong])
    assert_invalid_sequence(WORK_INDEX.read_sequence(work / 'sequence.md'))


def test_sequence_grammar_invalid_steps(tmp_path, capsys):
    work = fixture(tmp_path) / 'work'
    batches = dict(b=dict(live=dict(folder='ready', take=1)))
    investigation = dict(id='source', kind='investigate', text='Check')
    act = {'id': 'fix', 'kind': 'act', 'from': 'source', 'text': 'Fix'}
    for steps in [[dict(investigation, acceptAll=1)], [act, investigation],
                  [dict(investigation, kind='task'), act], [act], [dict(act, **{'from': 'fix'})],
                  [dict(id='prep', kind='plan', batch='missing')]]:
        write_run(work, batches, steps)
        assert_invalid_sequence(project_run(work, capsys))


def test_sequence_partition_errors(tmp_path, capsys):
    work = fixture(tmp_path) / 'work'
    batch = dict(b=dict(items=NAMES[:2]))
    for parts in [[None, None], [None, NAMES[:1]], [[]], [NAMES[:1]], [NAMES[1:3]], [NAMES[:1], NAMES[:1]]]:
        steps = [dict(id=str(i), kind='deliver', batch='b') for i in range(len(parts))]
        for step, part in zip(steps, parts):
            if part is not None:
                step['items'] = part
        write_run(work, batch, steps)
        assert_invalid_sequence(project_run(work, capsys))
    write_run(work, dict(b=dict(items=NAMES, live=dict(folder='ready', take=1))), [])
    assert_invalid_sequence(project_run(work, capsys))


def test_sequence_preview_budget(tmp_path, capsys, monkeypatch):
    work = fixture(tmp_path) / 'work'
    ready_names(work, NAMES)
    query = dict(live=dict(folder='ready', take=2))
    write_run(work, dict(a=query, b=query), [])
    monkeypatch.setattr(WORK_INDEX, 'MAX_PREVIEW_BYTES', 128)
    assert_invalid_sequence(project_run(work, capsys))


@settings(max_examples=30, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(st.permutations(['a', 'b', 'c']), st.integers(0, 2),
       st.sampled_from(['break', 'blocked', 'decision', 'finished']), st.booleans())
def test_sequence_handoff(tmp_path_factory, capsys, ids, position, kind, pinned):
    work = fixture(tmp_path_factory.mktemp('handoff')) / 'work'
    steps = [dict(id=i, kind='task', text='Same') for i in ids]
    if kind == 'break':
        steps[position]['kind'] = 'break'
    if kind == 'finished':
        steps = steps[:position + 1]
    done = position + (kind in ('break', 'finished'))
    completed = [dict(id=s['id'], assignment=dict(step=s), outcome='checked') for s in steps[:done]]
    current = None
    if pinned and done == position:
        current = dict(id=ids[position], assignment=dict(step=steps[position]))
    stop = dict(kind=kind, at=ids[position], reason='evidence', next=steps[done]['id'] if done < len(steps) else None)
    progress = dict(INITIAL, completed=completed, current=current, stop=stop)
    write_run(work, {}, steps, progress)
    seq = project_run(work, capsys)
    assert seq['status'] == kind and seq['progress'] == progress
    assert seq['steps'] == [dict(id=s['id'], status='completed' if i < done else
                                'current' if current and i == done else 'upcoming') for i, s in enumerate(steps)]
    progress['seen'] = seq['planRevision']
    protected = done + bool(current)
    revised = steps[:protected] + [dict(id='new', kind='task', text='Added')]
    write_run(work, {}, revised, progress)
    seq = project_run(work, capsys)
    assert seq['pending'] and seq['status'] == kind and seq['progress'] == progress
    assert [s['id'] for s in seq['steps']] == [s['id'] for s in revised]
    stop['at'] = 'wrong'
    write_run(work, {}, steps, progress)
    assert project_run(work, capsys)['status'] == 'conflict'
    stop['reason'] = ' '
    write_run(work, {}, steps, progress)
    assert_invalid_sequence(project_run(work, capsys))


@settings(max_examples=20, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(index_names, st.permutations(range(4)), st.integers(1, 3),
       st.sampled_from(['missing', 'duplicate', 'empty', 'reason', 'foreign']))
def test_sequence_advice(tmp_path_factory, capsys, ranked, order, split, mutation):
    work = fixture(tmp_path_factory.mktemp('advice')) / 'work'
    ready_names(work, ranked)
    batch = dict(items=ranked)
    step = dict(id='prep', kind='plan', batch='docs')
    record = dict(id='prep', assignment=dict(step=step, batch=batch, items=ranked), outcome='planned')
    names = [ranked[i] for i in order]
    groups = [names[:split], names[split:]]
    advice = dict(groups=groups, reason='Dependencies first')
    progress = dict(INITIAL, completed=[record], suggestions=dict(docs=advice))
    write_run(work, dict(docs=batch), [step], progress)
    seq = project_run(work, capsys)
    assert seq['status'] == 'ready' and seq['progress'] == progress
    assert seq['batches'] == dict(docs=dict(mode='fixed', items=ranked))
    if mutation == 'missing':
        groups.pop()
    elif mutation == 'duplicate':
        groups.append(groups[0])
    elif mutation == 'empty':
        groups.append([])
    elif mutation == 'reason':
        advice['reason'] = '  '
    else:
        progress['suggestions'] = dict(other=advice)
    write_run(work, dict(docs=batch), [step], progress)
    expected = 'invalid' if mutation in ('reason', 'empty') else 'conflict'
    assert project_run(work, capsys)['status'] == expected


@pytest.mark.parametrize('bad', [dict(), dict(step={}), dict(step=dict(id='read', kind='task', text=' ')),
                                  dict(step=dict(id='read', kind='task', text='Read'), extra=True)])
def test_sequence_malformed_snapshot(tmp_path, capsys, bad):
    work = fixture(tmp_path) / 'work'
    progress = dict(INITIAL, current=dict(id='read', assignment=bad))
    write_run(work, {}, [dict(id='read', kind='task', text='Read')], progress)
    assert_invalid_sequence(project_run(work, capsys))


def test_sequence_stop_boundaries(tmp_path, capsys):
    work = fixture(tmp_path) / 'work'
    read = dict(id='read', kind='task', text='Read')
    pause = dict(id='pause', kind='break')
    later = dict(id='later', kind='task', text='Next')
    last = dict(id='last', kind='break')
    completed = [dict(id=s['id'], assignment=dict(step=s), outcome='checked') for s in (read, pause)]
    stop = dict(kind='break', at='pause', reason='rest', next='later')
    progress = dict(INITIAL, completed=completed, stop=stop)

    def project(steps, saved):
        write_run(work, {}, steps, saved)
        return project_run(work, capsys)

    original = [read, pause, later, last]
    progress['seen'] = project(original, progress)['planRevision']
    for suffix in ([last, later], [], [dict(later, text='Changed')]):
        seq = project([read, pause, *suffix], progress)
        assert seq['status'] == 'break' and seq['progress'] == progress and seq['pending']
    for bad in (dict(stop, next='last'), dict(stop, at='read'), dict(stop, kind='finished')):
        assert project(original, dict(progress, stop=bad))['status'] == 'conflict'
    for bad in (dict(stop, next=1), dict(stop, kind='wait'), dict(stop, extra=True), {}, []):
        assert_invalid_sequence(project(original, dict(progress, stop=bad)))
    for steps in ([pause, read], [read], [dict(read, text='Changed'), pause], [read, dict(pause, id='new')]):
        assert project(steps, progress)['status'] == 'conflict'
    finished = dict(kind='finished', at=None, next=None, reason='empty')
    assert project([], dict(INITIAL, stop=finished))['status'] == 'finished'
    assert project([], INITIAL)['status'] == 'ready'


@pytest.mark.parametrize('args', [(), ('--no-history',)])
def test_sequence_client_vectors(tmp_path, args):
    work = fixture(tmp_path) / 'work'
    vectors = json.loads(Path(__file__).with_name('sequence-v1.json').read_text())
    _, baseline = sequence_payload(tmp_path, *args)
    lock = work / 'sequence.md.lock'
    lock.write_bytes(b'other writer')
    for name, vector in vectors.items():
        raw = vector['markdown'].encode()
        path = work / 'sequence.md'
        path.write_bytes(raw)
        seq, ordinary = sequence_payload(tmp_path, *args)
        assert ordinary == baseline and seq == vector['sequence'], name
        assert path.read_bytes() == raw and lock.read_bytes() == b'other writer'
        assert seq['revision'] == hashlib.sha256(raw).hexdigest()
        assert seq['planRevision'] == hashlib.sha256(raw.split(b'```sequence\n')[1].split(b'```')[0]).hexdigest()
    before, pin, edit, done = [vectors[k]['sequence'] for k in ('before', 'pin', 'edit', 'done')]
    assert before['planRevision'] == pin['planRevision'] != edit['planRevision'] == done['planRevision']
    assert before['revision'] != pin['revision'] and edit['revision'] != done['revision']
    assert pin['progress'] == edit['progress'] and edit['plan'] == done['plan']
    assert done['pending'] and not pin['pending'] and edit['pending']
    assert vectors['drift']['sequence']['status'] == 'conflict'
    assert vectors['decision']['sequence']['status'] == 'decision'
    assert vectors['act']['sequence']['status'] == 'running'


@pytest.mark.parametrize('vector,path,replacement,status', [
    ('batch', 'progress.completed.0.outcome', ' ', 'invalid'),
    ('batch', 'progress.completed.1.id', 'prep', 'conflict'),
    ('batch', 'progress.completed.0.assignment.batch.live.folder', 'draft', 'conflict'),
    ('batch', 'progress.completed.0.assignment.batch.live.take', True, 'invalid'),
    ('batch', 'progress.frozen.docs', ['001-base', '025-dashboard-data'], 'conflict'),
    ('batch', 'progress.frozen', {}, 'conflict'),
    ('before', 'progress.frozen', {'extra': ['001-base']}, 'conflict'),
    ('decision', 'progress.current.id', 'fix', 'conflict'),
    ('decision', 'progress.stop.at', 'fix', 'conflict'),
    ('decision', 'progress.current', None, 'conflict'),
    ('act', 'progress.results.check.decision', 'pending', 'conflict'),
    ('act', 'progress.results.check.accepted', [], 'conflict'),
    ('act', 'progress.current.assignment.result.evidence', 'different', 'conflict'),
    ('act', 'progress.current.assignment.result.findings.0.text', '', 'invalid'),
])
def test_sequence_raw_edit(tmp_path, capsys, vector, path, replacement, status):
    work = fixture(tmp_path) / 'work'
    data = json.loads(Path(__file__).with_name('sequence-v1.json').read_text())[vector]['sequence']
    target = data
    *parts, field = path.split('.')
    for part in parts:
        target = target[int(part) if part.isdigit() else part]
    target[field] = replacement
    write_run(work, data['plan']['batches'], data['plan']['steps'], data['progress'])
    seq = project_run(work, capsys)
    assert seq['status'] == status and seq['diagnostics'] and seq['steps'] == []
    assert seq['progress'] is None and seq['plan'] is None


def test_attribution_uses_first_header_value_only(tmp_path):
    fixture(tmp_path)
    labels = ("Plan driver", "Planned by", "Build driver", "Built by", "Reviewed by")
    expected = {}
    for label in labels:
        for lines, value in ((f"## Notes\n{label}: bad value", None), (f"{label}:  \n", None),
                             (f"{label}: Model\n{label}: other", "Model"),
                             (f"{label}: Model \n## Notes\n{label}: bad value", "Model")):
            name = f"{100 + len(expected)}-sample"
            (tmp_path / f"work/2-active/{name}.md").write_text(f"# Sample\n{lines}\n")
            expected[name] = {key: value if key == label else None for key in labels}
    data = json.loads(run(tmp_path, "--json", "--no-history").stdout)
    for sample in data["items"]:
        if sample["name"] in expected:
            header = sample["header"]
            assert header["extra"] == {}
            for label, value in expected.pop(sample["name"]).items():
                assert header[label.lower().replace(" ", "_")] == value
    assert not expected
