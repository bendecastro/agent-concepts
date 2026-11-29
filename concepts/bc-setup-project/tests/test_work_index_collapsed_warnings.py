"""work_index.py --check: more than three warnings of one kind collapse to one line; --verbose prints each; errors stay last."""
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[3]
SCRIPTS = [ROOT / "concepts/bc-setup-project/body/work_index.py", ROOT / ".bc-agent/scripts/work_index.py"]
AGENTS = "# demo\n\nStages: now, next, later\n"
README = "# Work\n\n<!-- work-index:start -->\n<!-- work-index:end -->\n"
NAMES = ["001-one", "002-two", "003-three", "004-four", "005-five"]
WARNING = "work-index: warning: "


@pytest.fixture(params=SCRIPTS, ids=["body", "copy"])
def script(request):
    return request.param


@pytest.fixture
def root(tmp_path):
    return tmp_path / "project"


def item(extra="", blocked="nothing"):
    return f"# Item\n\nWhy: w.\nBlocked by: {blocked}\n{extra}\n## Steps\n\n- [ ] First step.\n\n## Outcome\n\n"


def project(root, files):
    files = {".bc-agent/AGENTS.md": AGENTS, "work/README.md": README, "work/0-ideas.md": "# Ideas\n", **files}
    for rel, text in files.items():
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(text)


def run(script, root, *flags):
    return subprocess.run([sys.executable, str(script), *flags, str(root / "work")], capture_output=True, text=True)


def prepare(script, root, files):
    """Write the project and generate work/README.md, so --check sees only the warnings under test."""
    project(root, files)
    written = run(script, root)
    assert written.returncode == 0, written.stderr


def unplanned(names):
    return {f"work/1-planned/{name}.md": item() for name in names}


def warnings_of(result):
    return [line for line in result.stderr.splitlines() if line.startswith(WARNING)]


def test_five_unplanned_items_collapse_to_one_line_naming_all_five(root, script):
    prepare(script, root, unplanned(NAMES))
    result = run(script, root, "--check")
    assert result.returncode == 0, result.stderr
    lines = warnings_of(result)
    assert len(lines) == 1, result.stderr
    line = lines[0]
    assert "warning: 5 items have no Planned: line" in line
    assert all(name in line for name in NAMES)
    assert "1-planned/" not in line and ".md" not in line
    assert "bc-plan-to-pipeline" in line


@pytest.mark.parametrize("count, expected_lines", [(2, 2), (3, 3), (4, 1)])
def test_more_than_three_collapse_and_three_or_fewer_print_as_before(root, script, count, expected_lines):
    prepare(script, root, unplanned(NAMES[:count]))
    result = run(script, root, "--check")
    assert result.returncode == 0, result.stderr
    lines = warnings_of(result)
    assert len(lines) == expected_lines, result.stderr
    if expected_lines == count:
        for name in NAMES[:count]:
            assert sum(f"1-planned/{name}.md has no Planned: line" in line for line in lines) == 1, result.stderr


def test_verbose_prints_every_unplanned_warning_on_its_own_line(root, script):
    prepare(script, root, unplanned(NAMES))
    result = run(script, root, "--check", "--verbose")
    assert result.returncode == 0, result.stderr
    lines = warnings_of(result)
    assert len(lines) == 5, result.stderr
    for name in NAMES:
        assert sum(f"1-planned/{name}.md has no Planned: line" in line for line in lines) == 1, result.stderr


def test_malformed_held_by_warnings_collapse_too(root, script):
    files = {f"work/2-active/{name}.md": item("Held by: someone, yesterday\n") for name in NAMES[:4]}
    prepare(script, root, files)
    result = run(script, root, "--check")
    lines = warnings_of(result)
    assert len(lines) == 1, result.stderr
    assert "warning: 4 items have a malformed Held by: line" in lines[0]
    assert all(name in lines[0] for name in NAMES[:4])


def test_missing_dependencies_warnings_collapse_too(root, script):
    files = {f"work/1-planned/{name}.md": item("Planned: bc-plan-to-pipeline 2026-11-01\nReady for agent: yes\n")
             for name in NAMES[:4]}
    prepare(script, root, files)
    result = run(script, root, "--check")
    lines = warnings_of(result)
    assert len(lines) == 1, result.stderr
    assert "4 items are ready for an agent but have no Dependencies: line" in lines[0]
    assert all(name in lines[0] for name in NAMES[:4])


def test_error_still_exits_non_zero_and_is_the_last_line(root, script):
    files = unplanned(NAMES)
    # Planned after the dependency check started, so a missing Dependencies: line is an error, not a warning.
    files["work/1-planned/006-broken.md"] = item("Planned: bc-plan-to-pipeline 2026-11-29\nReady for agent: yes\n")
    prepare(script, root, files)
    result = run(script, root, "--check")
    assert result.returncode == 1, result.stderr
    lines = result.stderr.splitlines()
    assert "006-broken" in lines[-1] and "Dependencies" in lines[-1], result.stderr
    assert sum("006-broken" in line for line in lines) == 1, result.stderr
