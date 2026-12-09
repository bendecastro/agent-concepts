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
