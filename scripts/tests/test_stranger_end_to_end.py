"""The npm stranger soak starts installing only after the pinned tarball downloads."""

import os
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / "stranger_end_to_end.sh"
VERSION = "0.13.0"
PACKAGE = f"agent-concepts@{VERSION}"
TARBALL = f"https://example.invalid/agent-concepts-{VERSION}.tgz"


@pytest.fixture
def npm_soak(tmp_path):
    with TemporaryDirectory(dir=tmp_path) as directory:
        scratch = Path(directory)
        auth = scratch / "auth.json"
        auth.write_text('{"fake": {}}')
        commands = scratch / "bin"
        commands.mkdir()
        for name, body in {
            "git": '''
if [[ "$*" == *"rev-parse main" ]]; then
    if [[ -e $FAKE_STATE/phases ]]; then echo landed; else echo initial; fi
fi
''',
            "npm": f'[[ " $* " == *" view {PACKAGE} dist.tarball "* ]] || exit 99\necho {TARBALL}',
            "curl": f'''
[[ " $* " == *" {TARBALL} "* ]] || exit 99
[[ $TARBALL_PROPAGATES == yes ]] || exit 22
if [[ ! -e $FAKE_STATE/pending ]]; then
    touch "$FAKE_STATE/pending"
    exit 22
fi
touch "$FAKE_STATE/ready"
''',
            "bwrap": '''
while [[ $1 != -- ]]; do shift; done
shift
case "$*" in
    "python3 /box/rpc_driver.py build "*) echo build >> "$FAKE_STATE/phases" ;;
    *"-I - initial landed "*) echo clean >> "$FAKE_STATE/phases"; echo 'clean evidence' ;;
    "python3 /box/fixture.py --review-loop "*) echo seed >> "$FAKE_STATE/phases" ;;
esac
case "$1 $2" in
    "npm install"|"pi install")
        echo "$*" >> "$FAKE_STATE/installs"
        [[ -e $FAKE_STATE/ready ]] || exit 99
        ;;
esac
''',
        }.items():
            command = commands / name
            command.write_text(f"#!/usr/bin/env bash\n{body}\n")
            command.chmod(0o755)

        def run(*, propagates, wait_seconds):
            env = {
                **os.environ,
                "PATH": f"{commands}:{os.environ['PATH']}",
                "TMPDIR": directory,
                "FAKE_STATE": directory,
                "TARBALL_PROPAGATES": "yes" if propagates else "no",
                "EVIDENCE": str(scratch / "evidence"),
                "MODEL": "fake/model",
                "THINKING": "low",
                "STRANGER_AUTH": str(auth),
                "STRANGER_SOURCE": "npm",
                "STRANGER_VERSION": VERSION,
                "STRANGER_NPM_WAIT_SECONDS": str(wait_seconds),
            }
            result = subprocess.run(
                ["bash", str(SCRIPT)], env=env, capture_output=True, text=True, timeout=15,
            )
            installs = scratch / "installs"
            return result, installs.read_text() if installs.exists() else ""

        run.folder = scratch
        yield run


def test_waits_for_pinned_tarball_before_installing(npm_soak):
    result, installs = npm_soak(propagates=True, wait_seconds=10)
    assert result.returncode == 0, (result.stderr, installs)
    assert f"Waiting for npm tarball for {PACKAGE}" in result.stderr
    assert f"pi install npm:{PACKAGE}" in installs


def test_times_out_without_attempting_install(npm_soak):
    result, installs = npm_soak(propagates=False, wait_seconds=1)
    assert result.returncode != 0
    assert not installs, installs
    assert f"Timed out after 1s waiting for npm tarball for {PACKAGE}" in result.stderr


def test_clean_check_between_build_and_seed(npm_soak):
    result, _ = npm_soak(propagates=True, wait_seconds=10)
    assert result.returncode == 0, result.stderr
    phases = (npm_soak.folder / 'phases').read_text().splitlines()
    assert phases == ['build', 'clean', 'seed']
    evidence = npm_soak.folder / 'evidence'
    assert (evidence / 'build-clean.json').read_text().strip() == 'clean evidence'
    assert (evidence / 'build-start.txt').read_text().strip() == 'initial'
    assert (evidence / 'build-tip.txt').read_text().strip() == 'landed'
