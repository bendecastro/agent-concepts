"""Ideas review data, work index and optional reminder."""
import importlib.util
import json
from datetime import date, timedelta
from pathlib import Path

import pytest
from hypothesis import example, given, strategies as st

SCRIPT = Path(__file__).resolve().parents[1] / "body/work_index.py"
REPO_SCRIPT = SCRIPT.parents[3] / ".bc-agent/scripts/work_index.py"
REVIEWED = date(2026, 11, 1)


@pytest.fixture
def cli(tmp_path, monkeypatch, capsys):
    spec = importlib.util.spec_from_file_location("work_index", SCRIPT)
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    work = tmp_path / "work"
    work.mkdir()

    def run(today, *args):
        class Clock(date):
            @classmethod
            def today(cls):
                return today

        monkeypatch.setattr(script, "date", Clock, raising=False)
        status = script.main([*args, str(work)])
        out, err = capsys.readouterr()
        assert status == 0, (out, err)
        assert not err
        return out

    return run


def write_ideas(work, count, reviewed_count):
    metadata = f"\nLast reviewed: {REVIEWED} ({reviewed_count} ideas)\n" if reviewed_count is not None else ""
    (work / "0-ideas.md").write_text("# Ideas\n" + metadata + "\n" + "- An idea\n" * count)


def test_ideas_review_not_due_with_no_ideas(tmp_path, cli):
    write_ideas(tmp_path / "work", 0, 0)
    data = json.loads(cli(REVIEWED + timedelta(days=90), "--json"))
    assert data.get("ideas") == {"count": 0, "items": [], "last_reviewed": "2026-11-01", "review_due": False}


def test_ideas_review_due_at_30_days_with_new_line(tmp_path, cli):
    write_ideas(tmp_path / "work", 2, 1)
    data = json.loads(cli(REVIEWED + timedelta(days=30), "--json"))
    assert data.get("ideas") == {"count": 2, "items": ["An idea", "An idea"], "last_reviewed": "2026-11-01", "review_due": True}


def test_ideas_review_accepts_singular_metadata(tmp_path, cli):
    @given(reviewed=st.dates(min_value=date(2000, 1, 1), max_value=REVIEWED))
    @example(reviewed=date(2000, 1, 1))
    def rule(reviewed):
        (tmp_path / "work/0-ideas.md").write_text(f"# Ideas\n\nLast reviewed: {reviewed} (1 idea)\n\n- An idea\n")
        data = json.loads(cli(reviewed + timedelta(days=30), "--json"))
        assert data["ideas"] == {"count": 1, "items": ["An idea"], "last_reviewed": str(reviewed), "review_due": False}

    rule()


def test_ideas_reminder_prints_at_most_once_in_seven_days(tmp_path, cli):
    write_ideas(tmp_path / "work", 14, 13)
    expected = "14 ideas have not been reviewed since 2026-11-01; run /bc-work-sync\n"
    today = REVIEWED + timedelta(days=30)
    assert cli(today, "--ideas-reminder") == expected
    for days in range(7):
        assert cli(today + timedelta(days=days), "--ideas-reminder") == ""
    assert cli(today + timedelta(days=7), "--ideas-reminder") == expected


def write_readme(work):
    readme = work / "README.md"
    readme.write_text("# Work\n\n<!-- work-index:start -->\n<!-- work-index:end -->\n")
    return readme


def test_ideas_readme_has_fixed_facts_on_two_different_days(tmp_path, cli):
    work = tmp_path / "work"
    write_ideas(work, 2, 1)
    readme = write_readme(work)
    cli(REVIEWED + timedelta(days=29))
    before = readme.read_bytes()
    cli(REVIEWED + timedelta(days=30))
    assert readme.read_bytes() == before
    assert b"- [Ideas](0-ideas.md): 2, last reviewed 2026-11-01\n" in before


@pytest.mark.parametrize(("count", "reviewed_count", "age", "due"), [
    pytest.param(2, 1, 29, False, id="under-30-days"),
    pytest.param(1, 1, 30, False, id="30-days-with-no-new-line"),
    pytest.param(1, 2, 89, False, id="89-days-with-fewer-lines"),
    pytest.param(1, 2, 90, True, id="90-days-with-fewer-lines"),
    pytest.param(1, 1, 90, True, id="90-days-with-the-same-count"),
    pytest.param(2, 1, 90, True, id="90-days-with-new-line"),
    pytest.param(1, None, 0, True, id="missing-last-reviewed"),
])
def test_ideas_review_due_thresholds(tmp_path, cli, count, reviewed_count, age, due):
    write_ideas(tmp_path / "work", count, reviewed_count)
    today = REVIEWED + timedelta(days=age)
    data = json.loads(cli(today, "--json"))
    assert data.get("ideas") == {"count": count, "items": ["An idea"] * count, "review_due": due,
                                 "last_reviewed": str(REVIEWED) if reviewed_count is not None else None}
    if not due:
        assert cli(today, "--ideas-reminder") == ""


def test_ideas_review_due_stays_due_after_the_first_eligible_day(tmp_path, cli):
    @given(count=st.integers(1, 30), reviewed_count=st.integers(0, 30), later=st.integers(0, 365))
    def rule(count, reviewed_count, later):
        write_ideas(tmp_path / "work", count, reviewed_count)
        first_day = REVIEWED + timedelta(days=30 if count > reviewed_count else 90)
        for today, expected in ((first_day - timedelta(days=1), False),
                                (first_day + timedelta(days=later), True)):
            assert json.loads(cli(today, "--json"))["ideas"]["review_due"] is expected

    rule()


def test_check_stays_clean_when_reminder_becomes_due(tmp_path, cli):
    work = tmp_path / "work"
    write_ideas(work, 2, 1)
    readme = write_readme(work)
    today = REVIEWED + timedelta(days=30)
    cli(today - timedelta(days=1))
    before = readme.read_bytes()
    assert cli(today, "--check") == ""
    assert cli(today, "--ideas-reminder") == "2 ideas have not been reviewed since 2026-11-01; run /bc-work-sync\n"
    assert cli(today, "--check") == ""
    assert readme.read_bytes() == before


def test_ideas_reminder_silent_when_its_record_cannot_be_written(tmp_path, cli, monkeypatch):
    write_ideas(tmp_path / "work", 1, None)
    record = (tmp_path / ".ideas-review-reminder").resolve()
    record.write_text("2026-10-01\n")
    write_text = Path.write_text

    def reject_record_write(path, *args, **kwargs):
        if path == record:
            raise PermissionError("record is not writable")
        return write_text(path, *args, **kwargs)

    monkeypatch.setattr(Path, "write_text", reject_record_write)
    assert cli(REVIEWED, "--ideas-reminder") == ""


def test_canonical_and_scaffold_work_index_scripts_are_byte_identical():
    # Repository invariant, not a behaviour test.
    assert REPO_SCRIPT.read_bytes() == SCRIPT.read_bytes()
