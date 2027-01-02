"""work_index.py --check: a ready item needs a `Dependencies:` line (error when planned on or after the ship date)."""
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPTS = [Path(__file__).resolve().parents[1] / "body/work_index.py",
           Path(__file__).resolve().parents[3] / ".bc-agent/scripts/work_index.py"]
AGENTS = "# demo\n\nStages: now, next, later\n"
README = "# Work\n\n<!-- work-index:start -->\n<!-- work-index:end -->\n"


def plan(header):
    return f"# Item\n\nWhy: w.\nBlocked by: nothing\n{header}\n## Steps\n\n- [ ] First step.\n\n## Outcome\n\n"


def check(tmp_path, script, header):
    for rel, text in {".bc-agent/AGENTS.md": AGENTS, "work/README.md": README, "work/0-ideas.md": "# Ideas\n",
                      "work/order.md": "# Order\n\n1. 001-thing\n", "work/1-planned/001-thing.md": plan(header)}.items():
        (tmp_path / rel).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / rel).write_text(text)
    subprocess.run([sys.executable, str(script), str(tmp_path / "work")], check=True)
    return subprocess.run([sys.executable, str(script), "--check", str(tmp_path / "work")], capture_output=True, text=True)


@pytest.mark.parametrize("script", SCRIPTS)
def test_new_ready_item_without_dependencies_fails(tmp_path, script):
    result = check(tmp_path, script, "Planned: bc-plan-to-pipeline 2026-11-28\nReady for agent: yes\n")
    assert result.returncode == 1
    assert "001-thing.md" in result.stderr and "Dependencies:" in result.stderr


@pytest.mark.parametrize("script", SCRIPTS)
def test_new_ready_item_with_dependencies_passes(tmp_path, script):
    result = check(tmp_path, script, "Planned: bc-plan-to-pipeline 2026-12-01\nReady for agent: yes\nDependencies: none new\n")
    assert result.returncode == 0, result.stderr
    assert "Dependencies" not in result.stderr


@pytest.mark.parametrize("script", SCRIPTS)
def test_older_ready_item_without_dependencies_only_warns(tmp_path, script):
    result = check(tmp_path, script, "Planned: bc-plan-to-pipeline 2026-11-27\nReady for agent: yes\n")
    assert result.returncode == 0, result.stderr
    assert "warning" in result.stderr and "Dependencies:" in result.stderr


@pytest.mark.parametrize("header", ["Planned: bc-plan-to-pipeline 2026-11-28\n",
                                    "Planned: bc-plan-to-pipeline 2026-11-28\nWaiting on owner: which package\n"])
@pytest.mark.parametrize("script", SCRIPTS)
def test_parked_item_is_not_checked(tmp_path, script, header):
    result = check(tmp_path, script, header)
    assert result.returncode == 0, result.stderr
    assert "Dependencies" not in result.stderr


@pytest.mark.parametrize('value', [
    'api-v2:1000-schema', ':001-a', 'api:', 'A:001-a', '-a:001-a', 'a-:001-a',
    'a_b:001-a', 'a:001', 'a:01-x', 'a:001-', 'a:001-x:y', 'a:001-x/../z',
    r'a:001-x\z', 'a:001-..', 'a:001-x,', ',a:001-x', 'nothing,a:001-x',
])
def test_qualified_blocker_syntax_is_offline(tmp_path, value):
    script = SCRIPTS[0]
    check(tmp_path, script, '')
    work = tmp_path / 'work'
    (work / '1-planned/001-thing.md').write_text(plan('').replace('nothing', value))
    result = subprocess.run([sys.executable, str(script), '--check', '--no-history', str(work)],
                            capture_output=True, text=True)
    if value == 'api-v2:1000-schema':
        assert result.returncode == 0, result.stderr
    else:
        assert result.returncode == 1 and 'invalid Blocked by' in result.stderr


@pytest.mark.parametrize('args', [[], ['bad'], ['a:001-a, b:002-b'], ['a:001-a', '--place'], ['a:001-a', 'extra']])
def test_invalid_reverse_never_generates_readme(tmp_path, args):
    (tmp_path / 'README.md').write_text(README)
    result = subprocess.run([sys.executable, SCRIPTS[0], '--reverse', *args, tmp_path], capture_output=True)
    assert result.returncode and b'--reverse' in result.stderr
    assert (tmp_path / 'README.md').read_text() == README
