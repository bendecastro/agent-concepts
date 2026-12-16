"""Folder-based readiness and the legacy fallback exposed by work_index.py."""
import json
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "body/work_index.py"
PLAN = "# Item\n\nWhy: Work.\nBlocked by: nothing\n"


def project(root, files):
    for rel, text in {"README.md": "<!-- work-index:start -->\n<!-- work-index:end -->\n",
                      "0-ideas.md": "# Ideas\n", **files}.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)


def run(root, *args):
    return subprocess.run([sys.executable, str(SCRIPT), *args, str(root)], capture_output=True, text=True)


@pytest.mark.parametrize("folder, line, expected", [
    ("1-ready", "Waiting on owner: Decide API", "Waiting on owner: is not allowed in 1-ready/"),
    ("1-ready", "Replanning: New scope — decides: owner", "Replanning: is not allowed in 1-ready/"),
    ("1-ready", "Kind: map", "Kind: map is not allowed in 1-ready/"),
    ("1-ready", "Ready for agent: no", "Ready for agent: is retired; remove the line"),
    ("1-drafts", "Ready for agent: yes", "Ready for agent: is retired; remove the line"),
    ("2-active", "Ready for agent: yes", "Ready for agent: is retired; remove the line"),
])
def test_check_reports_invalid_readiness_state(tmp_path, folder, line, expected):
    project(tmp_path, {f"{folder}/001-item.md": PLAN + line + "\n", "1-drafts/.gitkeep": ""})
    result = run(tmp_path, "--check")
    assert result.returncode == 1
    assert f"{folder}/001-item.md: {expected}" in result.stderr


def test_check_refuses_one_item_in_both_layouts(tmp_path):
    project(tmp_path, {"1-planned/001-item.md": PLAN, "1-ready/001-item/plan.md": PLAN})
    result = run(tmp_path, "--check")
    assert result.returncode == 1
    assert "001-item: duplicate open item in 1-planned and 1-ready" in result.stderr


def test_json_exposes_folder_readiness_without_synthesizing_a_header(tmp_path):
    project(tmp_path, {"1-planned/003-legacy.md": PLAN + "Ready for agent: yes\n",
                       "1-drafts/001-draft.md": PLAN, "1-ready/002-ready/plan.md": PLAN})
    result = run(tmp_path, "--json")
    assert result.returncode == 0, result.stderr
    data = json.loads(result.stdout)
    assert data["format_version"] == 2
    items = {item["name"]: item for item in data["items"]}
    assert {name: item["folder"] for name, item in items.items()} == {
        "001-draft": "draft", "002-ready": "ready", "003-legacy": "planned",
    }
    assert "ready_for_agent" not in items["001-draft"]["header"]
    assert "ready_for_agent" not in items["002-ready"]["header"]
    assert items["003-legacy"]["header"]["ready_for_agent"] == "yes"


def test_check_accepts_legacy_readiness_with_a_migration_warning(tmp_path):
    project(tmp_path, {"1-planned/001-item.md": PLAN + "Ready for agent: yes\nDependencies: none new\n"})
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 0, result.stderr
    assert "legacy work/1-planned/ layout" in result.stderr and "--migrate-work-layout" in result.stderr


@pytest.mark.parametrize("folder", ["1-drafts", "1-ready"])
def test_check_rejects_malformed_attribution_in_new_open_folders(tmp_path, folder):
    project(tmp_path, {f"{folder}/001-item.md": PLAN + "Built by: model-a, model-b (notes)\n",
                       "1-drafts/.gitkeep": "", "1-ready/.gitkeep": ""})
    result = run(tmp_path, "--check")
    assert result.returncode == 1
    assert f"{folder}/001-item.md: malformed Built by: line" in result.stderr


@pytest.mark.parametrize("folder, label", [
    ("1-shelved", "shelved"),
    ("1-drafts", "draft"), ("1-ready", "ready"), ("1-planned", "planned"),
    ("2-active", "active"), ("3-done/2026-11", "done"), ("4-dropped/2026-11", "dropped"),
])
def test_work_index_reads_four_digit_items_and_orders_them_numerically(tmp_path, folder, label):
    plan = PLAN + "Planned: 2026-12-01\nDependencies: none new\n\n## Outcome\n\nRecorded.\n"
    project(tmp_path, {f"{folder}/999-previous.md": plan, f"{folder}/1000-next/plan.md": plan})
    result = run(tmp_path, "--json", "--no-history")
    assert result.returncode == 0, result.stderr
    assert [(i["number"], i["slug"], i["folder"]) for i in json.loads(result.stdout)["items"]] == [
        ("999", "previous", label), ("1000", "next", label),
    ]
    if label in {"draft", "ready", "planned", "active"}:
        assert run(tmp_path).returncode == 0
        readme = (tmp_path / "README.md").read_text()
        assert readme.index("999-previous") < readme.index("1000-next")
        (tmp_path / "order.md").write_text("1. 1000-next\n2. 999-previous\n")
        assert run(tmp_path).returncode == 0
        readme = (tmp_path / "README.md").read_text()
        assert readme.index("1000-next") < readme.index("999-previous")
    else:
        assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 0, result.stderr


def test_month_shaped_item_name_is_recognized_in_open_and_month_folders(tmp_path):
    project(tmp_path, {"1-drafts/1000-01/plan.md": PLAN,
                       "3-done/2026-11/1001-02/plan.md": PLAN + "\n## Outcome\n\nRecorded.\n"})
    result = run(tmp_path, "--json", "--no-history")
    assert result.returncode == 0, result.stderr
    assert [i["name"] for i in json.loads(result.stdout)["items"]] == ["1000-01", "1001-02"]


@pytest.mark.parametrize("first, second", [
    ("1-shelved/010-first.md", "1-drafts/010-second.md"),
    ("1-shelved/010-first.md", "1-shelved/010-second/plan.md"),
    ("1-shelved/010-first.md", "3-done/2026-11/010-second.md"),
    ("1-drafts/010-first.md", "2-active/010-second/plan.md"),
    ("1-ready/010-first.md", "3-done/2026-11/010-second/plan.md"),
    ("3-done/2026-11/010-first.md", "4-dropped/2026-11/0010-second/plan.md"),
])
def test_check_rejects_duplicate_item_numbers_even_with_different_slugs(tmp_path, first, second):
    plan = PLAN + "Planned: 2026-11-01\nDependencies: none new\n\n## Outcome\n\nRecorded.\n"
    project(tmp_path, {first: plan, second: plan})
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 1, result.stderr
    assert any("duplicate item number 010" in line and first in line and second in line
               for line in result.stderr.splitlines()), result.stderr


@pytest.mark.parametrize('header, other, error', [
    ('Blocked by: 002-other', '1-shelved', 'dependency cycle'),
    ('Blocked by: 002-other', '1-drafts', 'dependency cycle'),
    ('Blocked by: 002-other', '4-dropped/2026-11', 'dropped item 002-other'),
    ('Blocked by: 001-saved', '1-ready', 'names the item itself'),
    ('Blocked by: 003-missing', '1-ready', 'unknown item 003-missing'),
    ('Blocked by: nothing\nStage: nonexistent', '1-ready', 'unknown Stage'),
    ('', '1-ready', 'missing Blocked by'),
    ('Blocked by: ', '1-ready', 'missing Blocked by'),
])
def test_work_index_validates_shelf_graph_before_placement(tmp_path, header, other, error):
    project(tmp_path, {'1-shelved/001-saved.md': f'# Saved\n\n{header}\n',
                       f'{other}/002-other.md': '# Other\n\nBlocked by: 001-saved\n', 'order.md': '# Order\n'})
    for flag in ('--check', '--place'):
        result = run(tmp_path, flag)
        assert result.returncode == 1 and error in result.stderr
        assert (tmp_path / 'order.md').read_text() == '# Order\n'


def test_work_index_refuses_to_place_conflicting_shelf_number(tmp_path):
    project(tmp_path, {'1-shelved/010-first.md': PLAN, '1-drafts/010-second.md': PLAN, 'order.md': '# Keep\n'})
    result = run(tmp_path, '--place')
    assert result.returncode == 1 and 'duplicate item number 010' in result.stderr
    assert (tmp_path / 'order.md').read_text() == '# Keep\n'
