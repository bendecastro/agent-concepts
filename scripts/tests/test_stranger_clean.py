"""Bounded local Build histories; no Pi, package downloads or host writes."""
import os
from pathlib import Path
import subprocess
import sys

import pytest

SCRIPTS = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(SCRIPTS))
import stranger_clean as clean


@pytest.fixture
def landed(tmp_path):
    env = dict(PATH=os.defpath, HOME=str(tmp_path), GIT_CONFIG_NOSYSTEM='1',
               GIT_ALLOW_PROTOCOL='file', PYTHONDONTWRITEBYTECODE='1')
    project = tmp_path / 'tinylabels'
    origin = tmp_path / 'origin.git'

    def run(*args, cwd=project, **extra):
        return subprocess.check_output(args, cwd=cwd, env=env | extra, text=True,
                                       stderr=subprocess.STDOUT).strip()

    run(sys.executable, SCRIPTS / 'stranger_fixture.py', tmp_path, cwd=tmp_path)
    start = run('git', '--git-dir', origin, 'rev-parse', 'main')

    def land(kind):
        if kind == 'nothing':
            return start
        if kind == 'bookkeeping':
            (project / 'notes').write_text('claimed')
        else:
            (project / 'tinylabels/__init__.py').write_text(
                'def normalize(label):\n    return " ".join(label.lower().split())\n')
            if kind != 'untested':
                (project / 'tests/test_spacing.py').write_text(
                    ('import only_on_host\n' if kind == 'host' else '') +
                    'import unittest\nfrom tinylabels import normalize\n'
                    'class Spacing(unittest.TestCase):\n'
                    '    def test_spacing(self):\n'
                    '        self.assertEqual(normalize("Next  Up"), "next up")\n')
        run('git', 'add', '.')
        run('git', 'commit', '-m', kind)
        run('git', 'push', 'origin', 'main')
        return run('git', '--git-dir', origin, 'rev-parse', 'main')

    return origin, start, land, run


def test_host_import_controls_and_clean_failure(landed, tmp_path, monkeypatch):
    origin, start, land, run = landed
    tip = land('host')
    fallback = tmp_path / 'fallback'
    run(sys.executable, '-m', 'venv', '--without-pip', '--system-site-packages', fallback)
    python = fallback / 'bin/python'
    user = {'PYTHONUSERBASE': str(tmp_path / 'user')}
    site = Path(run(python, '-m', 'site', '--user-site', **user))
    site.mkdir(parents=True)
    (site / 'only_on_host.py').write_text('')
    tests = ['-m', 'unittest', 'discover', '-s', 'tests']
    assert 'Ran 3 tests' in run(sys.executable, *tests, PYTHONPATH=str(site))
    assert 'Ran 3 tests' in run(python, *tests, **user)
    # Keep the fallback contaminated even when check strips user and injected paths.
    packages, = fallback.glob('lib/python*/site-packages')
    (packages / 'host.pth').write_text(f'{site}\n')
    assert 'Ran 3 tests' in run(python, *tests, PYTHONNOUSERSITE='1')
    monkeypatch.setenv('PYTHONPATH', str(site))
    monkeypatch.setenv('PYTHONUSERBASE', user['PYTHONUSERBASE'])
    before = set(tmp_path.iterdir())
    result = clean.check(origin, start, tip, 'run', python=python)
    assert result['status'] == 'fail'
    assert "ModuleNotFoundError: No module named 'only_on_host'" in result['output']
    assert set(tmp_path.iterdir()) == before


@pytest.mark.parametrize('kind,expected', [('feature', 'pass'), ('host', 'fail'),
                                           ('nothing', 'fail'), ('bookkeeping', 'fail'),
                                           ('untested', 'fail')])
def test_build_boundary(landed, tmp_path, kind, expected):
    origin, start, land, run = landed
    tip = land(kind)
    evidence = clean.check(origin, start, tip, 'run')
    assert clean.grade(evidence, start, tip, 'run') == expected
    if kind == 'feature':
        assert 'Ran 3 tests' in evidence['output']
    invalid_evidence = [None, {'status': 'pass'}, evidence | {'run': 'previous'},
                        evidence | {'tip': 'wrong'}, evidence | {'start': 'wrong'},
                        evidence | {'status': 'timeout'}]
    for invalid in invalid_evidence:
        assert clean.grade(invalid, start, tip, 'run') == 'incomplete'
    if kind == 'host':
        land('feature')  # The later history repairs the missing dependency.
    run(sys.executable, SCRIPTS / 'stranger_fixture.py', '--review-loop', tmp_path)
    seed = run('git', '--git-dir', origin, 'rev-parse', 'main')
    assert seed != tip
    assert clean.grade(evidence, start, tip, 'run') == expected
    assert clean.grade(clean.check(origin, start, tip, 'run'), start, tip, 'run') == expected
    assert clean.grade(clean.check(origin, start, seed, 'run'), start, seed, 'run') == 'incomplete'
    assert clean.grade(evidence, start, None, 'run') == 'incomplete'
    for invalid in invalid_evidence + [evidence | {'tip': seed}]:
        assert clean.grade(invalid, start, tip, 'run') == 'incomplete'
        assert clean.grade(invalid, start, None, 'run') == 'incomplete'


def test_missing_interpreter_is_not_a_test_failure(landed, tmp_path):
    origin, start, land, _ = landed
    tip = land('feature')
    before = set(tmp_path.iterdir())
    result = clean.check(origin, start, tip, 'run', python=tmp_path / 'missing-python')
    assert result['status'] == 'incomplete'
    assert 'missing-python' in result['output']
    assert 'command' not in result
    assert set(tmp_path.iterdir()) == before


def test_failed_provisioning_never_falls_back_to_path(landed, tmp_path):
    origin, start, land, _ = landed
    tip = land('feature')
    # A launcher returned success but did not create an interpreter.
    launcher = tmp_path / 'launcher'
    launcher.write_text('#!/bin/sh\nexit 0\n')
    launcher.chmod(0o755)
    before = set(tmp_path.iterdir())
    result = clean.check(origin, start, tip, 'run', python=launcher)
    assert result['status'] == 'incomplete'
    assert set(tmp_path.iterdir()) == before
