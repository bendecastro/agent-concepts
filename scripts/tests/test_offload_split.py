"""The gate's tests run in pieces through the test command a clone configures (`gate.testrunner`)."""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


def entry() -> tuple[list[str], str]:
    """The `gate` entry of the split file: its globs and its command."""
    [split_file] = ROOT.glob(".*-split")  # named after a tool that this repository does not name
    text = split_file.read_text(encoding="utf-8")
    globs, command = re.search(r"^gate: (.+?) :: (.+)$", text, re.M).groups()
    return globs.split(), command


def lines(*command: str) -> list[str]:
    done = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, check=True)
    return sorted(done.stdout.splitlines())


def test_a_split_runs_exactly_the_files_the_gate_collects() -> None:
    # A file the entry misses is never tested in pieces; one the gate does not collect is run
    # by the pieces only. The split's `*` stays inside a folder, as git's `:(glob)` does, and
    # it takes untracked files that git does not ignore.
    globs, _ = entry()
    covered = lines("git", "ls-files", "-co", "--exclude-standard", "--", *(f":(glob){g}" for g in globs))
    collected = lines("bash", "scripts/gate", "--list")
    assert collected
    assert covered == collected


def piece(tmp_path: Path, files: dict[str, str]) -> subprocess.CompletedProcess:
    """Run one piece on these test files, with the entry's own command."""
    (tmp_path / "scripts").mkdir()
    for plugin in ROOT.glob("scripts/pytest_*.py"):
        shutil.copy(plugin, tmp_path / "scripts")
    for name, body in files.items():
        (tmp_path / name).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / name).write_text(body, encoding="utf-8")
    _, command = entry()
    env = {key: value for key, value in os.environ.items() if key not in ("PYTEST_CMD", "PYTEST_ADDOPTS")}
    env["PYTEST_CMD"] = f"{sys.executable} -m pytest -p no:cacheprovider"
    return subprocess.run(["bash", "-c", command.replace("{}", " ".join(files))], cwd=tmp_path, env=env,
                          capture_output=True, text=True)


def file_times(output: str) -> list[dict[str, int]]:
    """The lines a split reads its recorded times from."""
    return [json.loads(found) for found in re.findall(r"^=== file times: (\{.*\})$", output, re.M)]


def test_a_piece_reports_the_time_of_each_file(tmp_path: Path) -> None:
    done = piece(tmp_path, {
        "a/test_slow.py": "import time\ndef test_one():\n    time.sleep(0.3)\n",
        "b/test_fast.py": "def test_two():\n    pass\ndef test_three():\n    pass\n",
    })
    assert done.returncode == 0, done.stdout + done.stderr
    [times] = file_times(done.stdout)
    assert sorted(times) == ["a/test_slow.py", "b/test_fast.py"]
    assert times["a/test_slow.py"] >= 300 > times["b/test_fast.py"]


def test_a_piece_with_a_failing_test_fails(tmp_path: Path) -> None:
    done = piece(tmp_path, {
        "a/test_bad.py": "def test_one():\n    assert False\n",
        "b/test_good.py": "def test_two():\n    pass\n",
    })
    assert "1 failed, 1 passed" in done.stdout
    assert done.returncode != 0


@pytest.mark.parametrize("test", [
    "@pytest.mark.skip\ndef test_one():\n    pass\n", "def test_one():\n    pytest.skip()\n",
], ids=["marked", "in the test"])
def test_a_piece_in_which_no_test_ran_reports_no_times(tmp_path: Path, test: str) -> None:
    done = piece(tmp_path, {"a/test_skip.py": f"import pytest\n{test}"})
    assert done.returncode == 0, done.stdout + done.stderr
    assert file_times(done.stdout) == []


FILES = ["scripts/tests/test_a.py", "scripts/tests/test_b.py"]


def times_line(*files: str) -> str:
    return "=== file times: " + json.dumps(dict.fromkeys(files, 1))


RAN = times_line(*FILES)


class Gate:
    """A copy of `scripts/gate` in a small repository. Its stages and `split-tests`, a made-up test
    command a clone may configure, are fakes that note what they were called with."""

    def __init__(self, tmp_path: Path, *, setting: str | None = "split-tests --budget 300") -> None:
        self.root = tmp_path / "repo"
        self.log = tmp_path / "log"
        bin = tmp_path / "bin"
        for folder in (self.root / "scripts" / "tests", bin):
            folder.mkdir(parents=True)
        shutil.copy(ROOT / "scripts" / "gate", self.root / "scripts" / "gate")
        for file in FILES:
            (self.root / file).write_text("", encoding="utf-8")
        for stage in ("lint.py", "portability-check.py"):
            (self.root / "scripts" / stage).write_text(
                f"import os, sys\nopen(os.environ['CALLS'], 'a').write('{stage}\\n')\n"
                f"sys.exit(int(os.environ.get('FAIL_{stage[0].upper()}', 0)))\n", encoding="utf-8")
        # PATH holds only what the gate needs.
        for tool in ("bash", "git", "dirname", "awk", "grep"):
            (bin / tool).symlink_to(shutil.which(tool))
        (bin / "python3").symlink_to(sys.executable)
        fakes = {"pytest-fake": 'echo "pytest $*" >>"$CALLS"\nexit "${PYTEST_EXIT:-0}"',
                 "split-tests": 'echo "split-tests $*" >>"$CALLS"\n'
                                'printf "%s\\n" "$SPLIT_OUTPUT"\nexit "${SPLIT_EXIT:-0}"'}
        for name, body in fakes.items():
            (bin / name).write_text(f"#!{bin}/bash\n{body}\n", encoding="utf-8")
            (bin / name).chmod(0o755)
        self.env = {"PATH": str(bin), "CALLS": str(self.log), "PYTEST_CMD": "pytest-fake",
                    "SPLIT_OUTPUT": RAN, "HOME": str(tmp_path)}
        for args in (["init", "-q"], ["add", "-A"], *([["config", "gate.testrunner", setting]] if setting else [])):
            subprocess.run(["git", *args], cwd=self.root, env=self.env, check=True)

    def run(self, **env: str) -> subprocess.CompletedProcess:
        return subprocess.run(["bash", str(self.root / "scripts" / "gate")], env={**self.env, **env},
                              capture_output=True, encoding="utf-8", errors="surrogateescape")

    def calls(self) -> list[str]:
        return self.log.read_text(encoding="utf-8").splitlines() if self.log.exists() else []


CHECKS = ["lint.py", "portability-check.py"]


def test_the_gate_gives_its_files_to_the_configured_command_after_the_cheap_checks(tmp_path: Path) -> None:
    gate = Gate(tmp_path)
    done = gate.run()
    assert done.returncode == 0, done.stderr
    assert gate.calls() == [*CHECKS, f"split-tests --budget 300 {' '.join(FILES)}"]
    assert RAN in done.stdout


def test_a_clone_without_the_setting_runs_its_tests_whole(tmp_path: Path) -> None:
    gate = Gate(tmp_path, setting=None)
    done = gate.run()
    assert done.returncode == 0, done.stderr
    assert gate.calls() == [*CHECKS, f"pytest -q {' '.join(FILES)}"]


def test_a_failed_whole_run_fails_the_gate(tmp_path: Path) -> None:
    gate = Gate(tmp_path, setting=None)
    assert gate.run(PYTEST_EXIT="1").returncode != 0
    assert gate.calls()[-1].startswith("pytest ")


def test_output_that_is_not_utf8_does_not_fail_the_gate(tmp_path: Path) -> None:
    # macOS awk stops at such bytes under a UTF-8 locale; other systems pass either way.
    done = Gate(tmp_path).run(SPLIT_OUTPUT=f"\udcff\udcfe\n{RAN}", LC_ALL="en_US.UTF-8")
    assert done.returncode == 0, done.stderr
    assert "\udcff\udcfe" in done.stdout


def test_a_setting_that_names_no_command_fails_the_gate(tmp_path: Path) -> None:
    gate = Gate(tmp_path, setting="no-such-command --budget 300")
    done = gate.run()
    assert done.returncode != 0
    assert "gate.testrunner" in done.stderr and "no-such-command" in done.stderr
    assert gate.calls() == []


@pytest.mark.parametrize("break_list", [
    lambda repo, env: subprocess.run(["git", "read-tree", "--empty"], cwd=repo, env=env, check=True),
    lambda repo, env: (repo / ".git" / "index").write_bytes(b"not an index"),
], ids=["nothing tracked", "git fails"])
def test_an_empty_list_of_test_files_fails_the_gate(tmp_path: Path, break_list) -> None:
    gate = Gate(tmp_path)
    break_list(gate.root, gate.env)
    done = gate.run(SPLIT_OUTPUT="")
    assert done.returncode != 0
    assert "gate: git listed no test files" in done.stderr
    assert gate.calls() == []


@pytest.mark.parametrize("check", ["L", "P"], ids=["lint", "portability"])
def test_a_failed_cheap_check_starts_no_tests(tmp_path: Path, check: str) -> None:
    gate = Gate(tmp_path)
    assert gate.run(**{f"FAIL_{check}": "1"}).returncode != 0
    assert not any(call.startswith(("split-tests", "pytest")) for call in gate.calls())


# The rule: the gate passes only when the configured command succeeds and reports a time for every file.
# A split command exits non-zero for a failed, lost or never run piece.
@pytest.mark.parametrize("output, missing", [
    (RAN, []), (times_line(FILES[0]), FILES[1:]), ("", FILES), ("=== file times: nothing ran", FILES),
], ids=["ran", "files left out", "silent", "no-times"])
@pytest.mark.parametrize("status", [0, 1, 2, 4, 5, 124, 130, 255])
def test_the_gate_passes_only_a_successful_run_of_every_file(
        tmp_path: Path, status: int, output: str, missing: list[str]) -> None:
    done = Gate(tmp_path).run(SPLIT_EXIT=str(status), SPLIT_OUTPUT=output)
    assert (done.returncode == 0) == (status == 0 and not missing), done.stderr
    assert unreported(done.stderr) == missing


def unreported(stderr: str) -> list[str]:
    """The files the gate names as left out."""
    return re.findall(r"^gate: .* reported no time for (.+)$", stderr, re.M)


# Names that hold a test file's name, or most of it, but are other files.
OTHERS = ["old/scripts/tests/test_a.py", "scripts/tests/test_b.py.txt", "scripts/tests/test_b_py"]


@pytest.mark.parametrize("reported", [
    [file for bit, file in enumerate(FILES + OTHERS) if chosen >> bit & 1] for chosen in range(2 ** 5)
], ids=lambda reported: f"{len(reported)} reported")
@pytest.mark.parametrize("parts", ["one line", "a line each, twice"])
def test_the_gate_names_exactly_the_files_without_a_time(tmp_path: Path, reported: list[str], parts: str) -> None:
    output = times_line(*reported) if parts == "one line" else "\n".join(times_line(file) for file in reported * 2)
    done = Gate(tmp_path).run(SPLIT_OUTPUT=output)
    missing = [file for file in FILES if file not in reported]
    assert unreported(done.stderr) == missing
    assert (done.returncode == 0) == (not missing)
