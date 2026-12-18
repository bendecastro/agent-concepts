"""Work-item rules that bc-setup-project's scaffold writes into a generated `.bc-agent/AGENTS.md`."""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SCAFFOLD = ROOT / "concepts/bc-setup-project/body/scaffold.py"


@pytest.fixture
def generated_agents(tmp_path):
    root = tmp_path / "demo"
    root.mkdir()
    subprocess.run(
        [sys.executable, str(SCAFFOLD), "--root", str(root),
         "--slug", "demo", "--date", "2026-01-02", "--archetype", "code"],
        check=True, capture_output=True, text=True,
    )
    return " ".join((root / ".bc-agent/AGENTS.md").read_text(encoding="utf-8").split())


def test_promotion_to_ready_removes_old_draft_line_before_placement(generated_agents):
    assert ("When promoting a listed draft to ready, "
            "remove its old draft-tier line first, then run `--place`") in generated_agents


def test_kind_map_items_are_worked_by_planning_and_never_built(generated_agents):
    assert ("Items with `Kind: map` hold unresolved decision maps, not build work: they are worked "
            "through `bc-plan-to-pipeline` (map mode), stay in `work/1-drafts/` unless shelved, and never move to "
            "`work/1-ready/` or `work/2-active/`, nor are they claimed or built by a builder or drain") in generated_agents


def test_agent_header_lines_are_documented_and_templated(tmp_path):
    root = tmp_path / "demo"
    root.mkdir()
    subprocess.run(
        [sys.executable, str(SCAFFOLD), "--root", str(root),
         "--slug", "demo", "--date", "2026-01-02", "--archetype", "code"],
        check=True, capture_output=True, text=True,
    )
    rules = " ".join((root / ".bc-agent/AGENTS.md").read_text(encoding="utf-8").split())
    template = (root / ".bc-agent/templates/work-item.md").read_text(encoding="utf-8")
    assert "`Planned by:`, `Built by:`, and `Reviewed by:`" in rules
    assert "Planned by:" in template
    assert "Built by:" in template
    assert "Reviewed by:" in template
    lines = [line.split(":", 1)[0] for line in template.splitlines()]
    planned_by = lines.index("Planned by")
    assert lines[planned_by + 1:planned_by + 3] == ["Weight", "State model"]
    repo_template = (ROOT / ".bc-agent/templates/work-item.md").read_text(encoding="utf-8")
    for name in ("Weight:", "State model:"):
        generated = next(line for line in template.splitlines() if line.startswith(name))
        assert generated in repo_template.splitlines()
