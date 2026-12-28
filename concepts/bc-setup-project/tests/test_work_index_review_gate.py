"""work_index.py `Review:` and `Gate:` lines in a step's Notes: --json parses them per step; --check warns on bad ones."""
import json
from pathlib import Path
import subprocess
import sys

SCRIPT = Path(__file__).resolve().parents[1] / "body/work_index.py"
AGENTS = "# demo\n\nStages: now, next, later\n"
README = "# Work\n\n<!-- work-index:start -->\n<!-- work-index:end -->\n"
STEPS = """- [x] First step.
  Notes: done 2026-11-25.
  Review: changes requested by reviewer-subagent 2026-11-24
  Review: approved by reviewer-subagent 2026-11-25
  Gate: pass python3 -m pytest tests at 0123abc 2026-11-25
- [x] Second step. Notes: Gate: fail make check at 0123456789abcdef0123456789abcdef01234567 2026-11-25
- [ ] Third step.
"""
BAD = """- [x] First step.
  Notes: done.
  Review: looks good to me
  Gate: passed yesterday
- [x] Second step.
  Notes: Review: approved by owner 2026-11-25
"""


def plan(steps):
    return f"# Item\n\nWhy: w.\nBlocked by: nothing\n\n## Steps\n\n{steps}\n## Outcome\n\n"


def project(root, **files):
    for rel, text in {".bc-agent/AGENTS.md": AGENTS, "work/README.md": README, "work/0-ideas.md": "# Ideas\n", **files}.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text)


def run(root, *flags):
    return subprocess.run([sys.executable, str(SCRIPT), *flags, str(root / "work")], capture_output=True, text=True)


def test_json_parses_review_and_gate_lines_per_step(tmp_path):
    project(tmp_path, **{"work/2-active/001-thing.md": plan(STEPS)})
    result = run(tmp_path, "--json")
    assert result.returncode == 0, result.stderr
    first, second, third = json.loads(result.stdout)["items"][0]["steps"]
    assert first["review"] == [
        {"result": "changes requested", "reviewer": "reviewer-subagent", "date": "2026-11-24",
         "text": "changes requested by reviewer-subagent 2026-11-24"},
        {"result": "approved", "reviewer": "reviewer-subagent", "date": "2026-11-25",
         "text": "approved by reviewer-subagent 2026-11-25"},
    ]
    assert first["gate"] == [{"result": "pass", "command": "python3 -m pytest tests", "commit": "0123abc",
                              "date": "2026-11-25", "text": "pass python3 -m pytest tests at 0123abc 2026-11-25"}]
    assert first["notes"].startswith("done 2026-11-25.")
    assert second["review"] == []
    assert second["gate"][0]["result"] == "fail" and second["gate"][0]["command"] == "make check"
    assert second["gate"][0]["commit"] == "0123456789abcdef0123456789abcdef01234567"
    assert third["review"] == [] and third["gate"] == []


def test_json_keeps_malformed_lines_with_null_fields(tmp_path):
    project(tmp_path, **{"work/2-active/001-thing.md": plan(BAD)})
    first, second = json.loads(run(tmp_path, "--json").stdout)["items"][0]["steps"]
    assert first["review"] == [{"result": None, "reviewer": None, "date": None, "text": "looks good to me"}]
    assert first["gate"] == [{"result": None, "command": None, "commit": None, "date": None, "text": "passed yesterday"}]
    assert second["review"][0]["reviewer"] == "owner"


def test_check_warns_on_malformed_review_and_gate_without_changing_exit(tmp_path):
    project(tmp_path, **{"work/2-active/001-bad.md": plan(BAD), "work/2-active/002-good.md": plan(STEPS),
                         "work/3-done/2026-11/003-done.md": plan(BAD) + "Shipped.\n"})
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 0, result.stderr
    warnings = [line for line in result.stderr.splitlines() if "Review:" in line or "Gate:" in line]
    assert any("001-bad" in w and "Review:" in w and "malformed" in w for w in warnings), result.stderr
    assert any("001-bad" in w and "Gate:" in w and "malformed" in w for w in warnings), result.stderr
    assert any("003-done" in w for w in warnings)
    assert not any("002-good" in w for w in warnings)
    assert len(warnings) == 4, result.stderr


def test_closeout_only_note_forms_require_closeout_config(tmp_path):
    notes = """- [ ] Build.
  Notes:
  - Review: looks good
  - Gate: passed
  Base: main
  Review: also looks good
"""
    project(tmp_path, **{"work/2-active/001-thing.md": plan(notes)})
    assert run(tmp_path).returncode == 0
    result = run(tmp_path, "--check")
    assert result.returncode == 0
    assert result.stderr.splitlines() == [
        "work-index: warning: 2-active/001-thing.md step 1 has a malformed Review: line; "
        "write `Review: <approved | changes requested> by <reviewer> <YYYY-MM-DD>`"
    ]
    step = json.loads(run(tmp_path, "--json").stdout)["items"][0]["steps"][0]
    assert [record["text"] for record in step["review"]] == ["also looks good"]
    assert step["gate"] == [] and "base" not in step

    (tmp_path / ".bc-agent/work-index.toml").write_text('[closeout]\nfull_gate = "make verify"\n')
    warnings = run(tmp_path, "--check").stderr
    assert warnings.count("malformed Review:") == 2
    assert "malformed Gate:" in warnings and "malformed Base:" in warnings
    assert "at <base>..<commit>" in warnings
    step = json.loads(run(tmp_path, "--json").stdout)["items"][0]["steps"][0]
    assert [record["text"] for record in step["review"]] == ["looks good", "also looks good"]
    assert step["gate"][0]["text"] == "passed" and step["base"][0]["text"] == "main"


def test_ranged_review_and_tree_gate_parse_without_closeout_config(tmp_path):
    notes = """- [ ] Build.
  Notes:
  Review: approved by reviewer at 1111111..2222222 2026-12-09
  Gate: pass make verify at 2222222 (tree 3333333) 2026-12-09
"""
    project(tmp_path, **{"work/2-active/001-thing.md": plan(notes)})
    assert run(tmp_path).returncode == 0
    assert "malformed" not in run(tmp_path, "--check").stderr
    step = json.loads(run(tmp_path, "--json").stdout)["items"][0]["steps"][0]
    review = step["review"][0]
    assert (review["reviewer"], review["base"], review["commit"]) == ("reviewer", "1111111", "2222222")
    assert step["gate"][0]["commit"] == "2222222"


def test_json_keeps_fixed_findings_distinct_from_approval(tmp_path):
    text = "findings fixed by builder at 1234567..abcdef1 2026-12-28"
    project(tmp_path, **{"work/2-active/001-thing.md": plan(f"- [x] Build. Notes: Review: {text}\n")})
    step = json.loads(run(tmp_path, "--json").stdout)["items"][0]["steps"][0]
    assert step["review"] == [{"result": "findings fixed", "reviewer": "builder", "base": "1234567",
                               "commit": "abcdef1", "date": "2026-12-28", "text": text}]
