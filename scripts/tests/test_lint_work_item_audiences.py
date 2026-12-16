"""Lint warns only for ready/active items that mention public instructions without an audience."""

import importlib.util
import json
import sys
from pathlib import Path

from hypothesis import HealthCheck, example, given, settings, strategies as st


SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
spec = importlib.util.spec_from_file_location("lint_work_item_audiences_under_test", SCRIPTS / "lint.py")
lint = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = lint
spec.loader.exec_module(lint)


def write_items(tmp_path, slug):
    skill = f"bc-{slug}"
    concepts = tmp_path / "concepts"
    kernel = concepts / "agent-kernel" / "body" / "AGENT-KERNEL.md"
    kernel.parent.mkdir(parents=True, exist_ok=True)
    kernel.write_text("# Kernel\n")
    (concepts / "public-skills.json").write_text(json.dumps({"skills": {skill: []}}))
    (concepts / "relationships.json").write_text('{"edges": []}\n')
    (tmp_path / "package.json").write_text('{"version": "1.0.0"}\n')
    items = {
        "1-ready/001-path.md": "Update `concepts/custom/body/SKILL.md`.",
        "2-active/002-skill/plan.md": f"Update `/skill:{skill}`.",
        "2-active/003-covered.md": f"Update {skill}.\nWho else runs this: a docs team; a data service.",
        "1-ready/004-other.md": f"Update {skill}-extra and vendor-concepts/custom.",
        "1-drafts/005-draft.md": f"Update {skill}.",
        "3-done/2026-01/006-done.md": f"Update {skill}.",
        "4-dropped/2026-01/007-dropped.md": f"Update {skill}.",
    }
    for name, body in items.items():
        item = tmp_path / "work" / name
        item.parent.mkdir(parents=True, exist_ok=True)
        item.write_text(f"# Work item\n\n{body}\n")


AUDIENCE_WARNINGS = [
    "WARN: work/1-ready/001-path.md: missing Who else runs this:",
    "WARN: work/2-active/002-skill/plan.md: missing Who else runs this:",
]


def test_lint_cli_reports_missing_audiences_as_warnings(tmp_path, monkeypatch, capsys):
    write_items(tmp_path, "tracer")
    monkeypatch.setattr(lint, "ROOT", tmp_path)
    monkeypatch.setattr(sys, "argv", ["lint.py"])
    lint.main()
    assert [line for line in capsys.readouterr().out.splitlines() if "Who else runs this:" in line] == AUDIENCE_WARNINGS


@settings(deadline=None, suppress_health_check=[HealthCheck.function_scoped_fixture])
@given(slug=st.from_regex(r"[a-z][a-z0-9]{0,15}", fullmatch=True))
@example(slug="a")
def test_audience_warning_requires_open_stage_instruction_reference_and_missing_line(tmp_path, monkeypatch, slug):
    write_items(tmp_path, slug)
    monkeypatch.setattr(lint, "ROOT", tmp_path)
    issues = []
    lint.lint_work_item_audiences(issues)
    assert [f"{issue.severity}: {issue.message}" for issue in issues] == AUDIENCE_WARNINGS


def test_shelf_links_follow_open_item_rules_without_requiring_audience(tmp_path, monkeypatch, capsys):
    write_items(tmp_path, 'tracer')
    shelf = tmp_path / 'work/1-shelved/008-saved.md'
    shelf.parent.mkdir(parents=True)
    shelf.write_text('Update bc-tracer. [missing](missing.md)\n\n## Outcome\n[ideas](../../0-ideas.md)\n')
    (tmp_path / 'work/0-ideas.md').write_text('# Ideas\n')
    monkeypatch.setattr(lint, 'ROOT', tmp_path)
    monkeypatch.setattr(sys, 'argv', ['lint.py'])
    lint.main()
    assert [line for line in capsys.readouterr().out.splitlines() if '008-saved' in line] == [
        'ERROR: broken markdown link in work/1-shelved/008-saved.md: missing.md']
