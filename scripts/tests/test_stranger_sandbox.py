#!/usr/bin/env python3
"""The stranger sandbox's box() hides host paths from processes inside it."""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "stranger_end_to_end.sh"

pytestmark = pytest.mark.skipif(
    not sys.platform.startswith("linux") or shutil.which("bwrap") is None,
    reason="bwrap sandbox needs Linux with bubblewrap installed",
)


def box_function() -> str:
    """The box() definition exactly as stranger_end_to_end.sh declares it."""
    match = re.search(r"^box\(\) \{\n.*?^\}\n", SCRIPT.read_text(), re.S | re.M)
    assert match, "box() not found in stranger_end_to_end.sh"
    return match.group(0)


def run_in_box(scratch: Path, home: Path, command: str) -> subprocess.CompletedProcess:
    script = box_function() + 'box /box bash -c "$1"\n'
    env = {**os.environ, "scratch": str(scratch), "HOME": str(home), "MODEL": "m", "THINKING": "t"}
    return subprocess.run(
        ["bash", "-c", script, "box-test", command],
        env=env, capture_output=True, text=True, timeout=60,
    )


def test_box_mounts_scratch_writable_and_hides_host_paths(tmp_path):
    home = tmp_path / "home-owner"
    scratch = home / "scratch-dir"
    scratch.mkdir(parents=True)
    result = run_in_box(
        scratch, home,
        'echo hi > /box/written && cat /proc/[0-9]*/cmdline 2>/dev/null | tr "\\0" " "',
    )
    assert result.returncode == 0, result.stderr
    assert (scratch / "written").read_text() == "hi\n"
    assert "bwrap" in result.stdout, "expected to read the sandbox's own cmdlines"
    assert str(scratch) not in result.stdout
    assert str(home) not in result.stdout


def test_proc1_cmdline_omits_host_paths(tmp_path):
    home = tmp_path / "home-owner"
    scratch = home / "scratch-dir"
    scratch.mkdir(parents=True)
    result = run_in_box(scratch, home, 'tr "\\0" " " < /proc/1/cmdline')
    assert result.returncode == 0, result.stderr
    assert result.stdout.strip(), "/proc/1/cmdline unreadable"
    assert str(scratch) not in result.stdout
    assert str(home) not in result.stdout
