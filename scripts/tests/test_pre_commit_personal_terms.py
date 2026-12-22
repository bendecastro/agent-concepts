import subprocess
from pathlib import Path

import pytest

HOOK = Path(__file__).resolve().parents[1] / 'hooks/pre-commit'


@pytest.mark.parametrize('name, staged, working, configured, status, severity', [
    ('two words.md', 'safe\nSampleTerm', 'safe', True, 1, 'ERROR'),
    ('note.md', 'safe', 'SampleTerm', True, 0, ''),
    ('concepts/example/body/SKILL.md', 'safe\nSampleTerm', None, True, 0, 'WARN'),
    ('note.md', 'SampleTerm', None, False, 0, ''),
    ('note.md', 'safe', None, True, 0, ''),
    ('docs/research/raw/note.md', 'SampleTerm', None, True, 0, ''),
])
def test_personal_terms_hook(tmp_path, monkeypatch, name, staged, working, configured, status, severity):
    monkeypatch.chdir(tmp_path)
    subprocess.run(['git', 'init', '-q'], check=True)
    config = tmp_path / 'terms.txt'
    monkeypatch.setenv('AGENT_CONCEPTS_PERSONAL_TERMS', str(config))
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
