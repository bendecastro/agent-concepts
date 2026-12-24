"""Pytest plugin for a piece of a split run (the split file's entry loads it with `-p`).

It prints one line with the time of each test file, which the offload wrapper records to plan the next
split. No line means that no test ran. `scripts/gate` fails a run in which a file is in no line. A file whose
tests all skipped is in the line if another file of its piece ran a test.
"""
import json
from collections import defaultdict

_seconds: defaultdict[str, float] = defaultdict(float)
_ran = False


def pytest_runtest_logreport(report) -> None:
    global _ran
    _seconds[report.nodeid.split("::")[0]] += report.duration
    _ran = _ran or (report.when == "call" and not report.skipped)


def pytest_terminal_summary(terminalreporter) -> None:
    if _ran:
        times = {file: round(seconds * 1000) for file, seconds in _seconds.items()}
        terminalreporter.write_line("=== file times: " + json.dumps(times))
