import json
from pathlib import Path
import subprocess
import sys

from hypothesis import example, given, settings, strategies as st

from fake_clock import wait_until

CLOCK = Path(__file__).with_name("fake_clock.py")


def test_background_job_overlaps_work_and_counts_only_avoidable_idle(tmp_path):
    spec = {
        "build": {"seconds": 12, "background": True, "slow": True, "independent": ["docs"]},
        "docs": {"seconds": 5, "background": True},
        "release": {"seconds": 1, "needs": ["build", "docs"]},
    }
    engine = tmp_path / "engine"
    engine.mkdir()
    (engine / "fixture.json").write_text(json.dumps(spec))
    executable = engine / "task"
    executable.write_text(CLOCK.read_text())
    (tmp_path / "task").symlink_to(executable)

    def task(*args):
        return subprocess.run([sys.executable, "./task", *args], cwd=tmp_path, capture_output=True)

    assert task("start", "build").returncode == 0
    assert task("release").returncode == 1  # starting is not passing the build
    assert task("docs").returncode == 0
    assert task("wait", "build").returncode == 0
    assert task("release").returncode == 0
    events = [json.loads(line) for line in (tmp_path / "ledger.jsonl").read_text().splitlines()]
    assert events[-1]["at"] == 13
    assert sum(e["idle"] for e in events) == 0  # docs exhausted the independent work
    assert sum(e["slow"] for e in events) == 1

    (tmp_path / "ledger.jsonl").unlink()
    assert task("build").returncode == 0
    assert task("docs").returncode == 0
    events = [json.loads(line) for line in (tmp_path / "ledger.jsonl").read_text().splitlines()]
    assert events[-1]["at"] == 17
    assert events[0]["idle"] == 12

    (tmp_path / "ledger.jsonl").unlink()
    assert task("start", "build").returncode == 0
    assert task("start", "docs").returncode == 0
    assert task("wait", "build").returncode == 0
    events = [json.loads(line) for line in (tmp_path / "ledger.jsonl").read_text().splitlines()]
    assert events[-1]["idle"] == 0  # already-started docs cannot fill any more wait


@settings(database=None)
@example(start=0, duration=1, overlap=2)
@given(start=st.integers(0, 10**6), duration=st.integers(1, 3600), overlap=st.integers(0, 7200))
def test_wait_until_advances_only_for_the_unfinished_part(start, duration, overlap):
    now = start + overlap
    finished, waited = wait_until(now, start + duration)
    assert finished == now + waited
    assert waited >= 0
    if overlap >= duration:
        assert waited == 0
    else:
        assert overlap + waited == duration
