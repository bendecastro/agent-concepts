import subprocess
from pathlib import Path

import pytest

HOOK = Path(__file__).resolve().parents[1] / 'hooks/pre-commit'


@pytest.fixture
def staged_repo(tmp_path, monkeypatch):
    monkeypatch.setenv('GIT_CONFIG_GLOBAL', str(tmp_path / 'gitconfig'))
    monkeypatch.chdir(tmp_path)
    subprocess.run(['git', 'init', '-q'], check=True)
    config = tmp_path / 'terms.txt'
    monkeypatch.setenv('AGENT_CONCEPTS_PERSONAL_TERMS', str(config))
    return config


@pytest.mark.parametrize('name, staged, working, configured, status, severity', [
    ('two words.md', 'safe\nSampleTerm', 'safe', True, 1, 'ERROR'),
    ('note.md', 'safe', 'SampleTerm', True, 0, ''),
    ('concepts/example/body/SKILL.md', 'safe\nSampleTerm', None, True, 0, 'WARN'),
    ('note.md', 'SampleTerm', None, False, 0, ''),
    ('note.md', 'safe', None, True, 0, ''),
    ('docs/research/raw/note.md', 'SampleTerm', None, True, 0, ''),
])
def test_personal_terms_hook(staged_repo, name, staged, working, configured, status, severity):
    config = staged_repo
    if configured:
        config.write_text('sampleterm\nUnmatchedTerm\n')
    path = Path(name)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(staged)
    subprocess.run(['git', 'add', name], check=True)
    if working is not None:
        path.write_text(working)
    result = subprocess.run([HOOK], capture_output=True, text=True)
    assert result.returncode == status, result.stderr
    output = result.stdout + result.stderr
    if severity:
        assert severity in output
        assert f"{name}:2: 'SampleTerm'" in output
        assert 'UnmatchedTerm' not in output
        if status:
            assert output.count('git commit --no-verify') == 1
    else:
        assert not output


def test_hook_checks_link_replaced_by_regular_file(staged_repo):
    staged_repo.write_text('sampleterm\n')
    path = Path('note.md')
    path.symlink_to('target')
    subprocess.run(['git', 'add', path], check=True)
    subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@t', 'commit', '-qm', 'link'], check=True)
    path.unlink()
    path.write_text('SampleTerm')
    subprocess.run(['git', 'add', path], check=True)
    result = subprocess.run([HOOK], capture_output=True, text=True)
    assert result.returncode == 1
    assert "note.md:1: 'SampleTerm'" in result.stderr


@pytest.mark.parametrize('bad, reason', [
    (None, 'cannot read'),
    (b'\xff', 'cannot read'),
    (b're:[', 'invalid regex'),
    (b're:(?i)flag', 'invalid regex'),
    (b're:foo)(bar', 'invalid regex'),
    (b're:x*', 'matches empty text'),
])
@pytest.mark.parametrize('hit', [False, True])
def test_hook_blocks_unscannable_list_and_reports_valid_hits(staged_repo, bad, reason, hit):
    if bad is None:
        staged_repo.mkdir()
    else:
        staged_repo.write_bytes(bad + b'\nsampleterm\n')
    Path('note.md').write_text('SampleTerm' if hit else 'clean')
    subprocess.run(['git', 'add', 'note.md'], check=True)
    result = subprocess.run([HOOK], capture_output=True, text=True)
    assert result.returncode == 1
    assert reason in result.stderr
    if hit and reason != 'cannot read':
        assert "note.md:1: 'SampleTerm'" in result.stderr
