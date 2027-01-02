"""Exercise the fresh-checkout lint decision with stand-in checkout commands."""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest


@pytest.mark.parametrize('status', [0, 1])
@pytest.mark.parametrize('error', [False, True])
def test_portability_requires_successful_lint_without_errors(tmp_path, monkeypatch, status, error):
    monkeypatch.setenv('GIT_CONFIG_GLOBAL', str(tmp_path / 'gitconfig'))
    monkeypatch.chdir(tmp_path)
    scripts = Path('scripts')
    scripts.mkdir()
    for name in ('portability-check.py', 'host_paths.py'):
        shutil.copy(Path(__file__).resolve().parents[1] / name, scripts)
    for i in range(50):
        Path(str(i)).touch()
    Path('policies').mkdir()
    Path('policies/publish.example.yaml').touch()
    (scripts / 'deploy-local-skills.py').write_text("print('skill -> relative')")
    (scripts / 'publish-check.py').write_text('raise SystemExit(2)')
    (scripts / 'lint.py').write_text(
        ("print('ERROR: broken')\n" if error else '') +
        ("raise RuntimeError('checkout crash')" if status else ''))
    subprocess.run(['git', 'init', '-q'], check=True)
    subprocess.run(['git', 'add', '.'], check=True)
    subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'fixture'], check=True)
    result = subprocess.run([sys.executable, scripts / 'portability-check.py'], text=True, capture_output=True)
    assert result.returncode == int(error or status), result.stdout
    if status and not error:
        assert 'RuntimeError: checkout crash' in result.stdout
