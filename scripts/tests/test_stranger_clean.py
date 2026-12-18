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


@pytest.mark.parametrize('declared', ['extra', 'requirements', 'missing'])
def test_local_test_dependency(landed, tmp_path, declared):
    import zipfile

    origin, start, land, run = landed
    project = tmp_path / 'tinylabels'
    wheel = tmp_path / 'only_on_host-1-py3-none-any.whl'
    if declared != 'missing':
        with zipfile.ZipFile(wheel, 'w') as archive:
            archive.writestr('only_on_host.py', '')
            info = 'only_on_host-1.dist-info/'
            archive.writestr(info + 'METADATA', 'Metadata-Version: 2.1\nName: only-on-host\nVersion: 1\n')
            archive.writestr(info + 'WHEEL', 'Wheel-Version: 1.0\nRoot-Is-Purelib: true\nTag: py3-none-any\n')
            archive.writestr(info + 'RECORD', '')
    requirement = f'only-on-host @ {wheel.as_uri()}'
    if declared == 'requirements':
        (project / 'requirements-test.txt').write_text('--no-index\n' + requirement)
    else:
        with (project / 'pyproject.toml').open('a') as f:
            f.write(f'\n[project.optional-dependencies]\ntest = ["{requirement}"]\n')
    tip = land('feature' if declared == 'missing' else 'host')
    before = set(tmp_path.iterdir())
    evidence = clean.check(origin, start, tip, 'run')
    assert set(tmp_path.iterdir()) == before
    expected = 'fail' if declared == 'missing' else 'pass'
    assert clean.grade(evidence, start, tip, 'run') == expected, evidence
    assert evidence['provision'] == expected
    if expected == 'pass':
        assert 'Ran 3 tests' in evidence['output']


def test_pass_requires_complete_evidence(landed):
    origin, start, land, _ = landed
    tip = land('feature')
    evidence = clean.check(origin, start, tip, 'run')
    for key in ('start', 'tip', 'run', 'status', 'command', 'output', 'provision'):
        partial = evidence.copy()
        partial.pop(key, None)
        assert clean.grade(partial, start, tip, 'run') == 'incomplete', key
    for output in ('Ran 0 tests in 0s\n\nOK', 'Ran 3 tests in 0s\n\nOK (skipped=1)',
                   'Ran 3 tests in 0s\n\nFAILED'):
        assert clean.grade(evidence | {'output': output}, start, tip, 'run') != 'pass'


@pytest.mark.parametrize('case', ['empty', 'skipped', 'failed'])
def test_no_pass_without_running_suite(landed, tmp_path, case):
    origin, start, land, run = landed
    land('feature')
    tests = tmp_path / 'tinylabels/tests'
    if case == 'empty':
        for path in tests.glob('test*.py'):
            path.write_text('')
    else:
        with (tests / 'test_spacing.py').open('a') as f:
            f.write(f'        self.{"skipTest" if case == "skipped" else "fail"}("other reason")\n')
    run('git', 'commit', '-am', case)
    run('git', 'push', 'origin', 'main')
    tip = run('git', 'rev-parse', 'HEAD')
    result = clean.check(origin, start, tip, 'run')
    assert clean.grade(result, start, tip, 'run') == 'fail'
    assert ('Ran 0 tests' if case == 'empty' else 'Ran 3 tests') in result['output']


def test_saved_build_grade_rejects_host_command(tmp_path):
    import json

    for key in ('start', 'tip', 'run'):
        (tmp_path / f'build-{key}.txt').write_text(key + '\n')
    record = dict(start='start', tip='tip', run='run', status='pass', provision='pass',
                  output='Ran 3 tests in 0.001s\n\nOK\n')
    for prefix, expected in [('/box/scratch/venv', 'pass'), ('/usr', 'incomplete')]:
        record['command'] = prefix + '/bin/python3 -m unittest discover -s tests'
        (tmp_path / 'build-clean.json').write_text(json.dumps(record))
        result = subprocess.run([sys.executable, SCRIPTS / 'stranger_clean.py', tmp_path],
                                capture_output=True, text=True, timeout=15)
        assert result.stdout.strip() == expected
        assert result.returncode == (expected != 'pass')
