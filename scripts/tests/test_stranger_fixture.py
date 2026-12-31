"""Test the starting state of the stranger scenario without Pi or network."""
import os
import subprocess
import sys
from pathlib import Path
import tempfile

import pytest
from hypothesis import example, given, strategies as st


FIXTURE = Path(__file__).resolve().parents[1] / "stranger_fixture.py"
sys.path.insert(0, str(FIXTURE.parent))
import stranger_fixture
sys.path.pop(0)


def test_fixture_starts_on_main_with_only_a_local_origin(tmp_path):
    home = tmp_path / "home"
    home.mkdir()
    env = {"PATH": os.defpath, "HOME": str(home), "GIT_CONFIG_NOSYSTEM": "1",
           "GIT_ALLOW_PROTOCOL": "file", "PYTHONDONTWRITEBYTECODE": "1"}
    subprocess.run([sys.executable, str(FIXTURE), str(tmp_path)], env=env, check=True)
    project = tmp_path / "tinylabels"
    origin = tmp_path / "origin.git"

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=project, env=env, text=True).strip()

    assert git("status", "--porcelain") == ""
    assert git("branch", "--show-current") == "main"
    assert git("remote", "-v").splitlines() == [
        f"origin\t{origin} (fetch)", f"origin\t{origin} (push)"]
    assert git("symbolic-ref", "refs/remotes/origin/HEAD") == "refs/remotes/origin/main"
    assert git("rev-parse", "HEAD") == git("--git-dir", str(origin), "rev-parse", "refs/heads/main")
    assert git("ls-files").splitlines() == [".gitignore", "README.md", "pyproject.toml",
                                           "tests/test_labels.py", "tinylabels/__init__.py"]
    result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"],
                            cwd=project, env=env, capture_output=True, text=True, check=True)
    assert "Ran 2 tests" in result.stderr


def test_review_loop_seed_lands_a_twice_reviewed_item_on_origin_main(tmp_path):
    home = tmp_path / "home"
    home.mkdir()
    env = {"PATH": os.defpath, "HOME": str(home), "GIT_CONFIG_NOSYSTEM": "1",
           "GIT_ALLOW_PROTOCOL": "file", "PYTHONDONTWRITEBYTECODE": "1"}
    subprocess.run([sys.executable, str(FIXTURE), str(tmp_path)], env=env, check=True)
    subprocess.run([sys.executable, str(FIXTURE), "--review-loop", str(tmp_path)], env=env, check=True)
    project = tmp_path / "tinylabels"

    def git(*args):
        return subprocess.check_output(["git", *args], cwd=project, env=env, text=True).strip()

    assert git("status", "--porcelain") == ""
    assert git("rev-parse", "HEAD") == git("rev-parse", "origin/main")
    item = (project / "work/2-active/099-label-aliases-file.md").read_text()
    assert "Ready for agent:" not in item and "Rounds: 1" in item and "Replanning:" not in item
    assert sorted(p.name for p in (tmp_path / "reviews").iterdir()) == ["round-1.md", "round-2.md"]
    result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "tests"],
                            cwd=project, env=env, capture_output=True, text=True, check=True)
    assert "Ran 3 tests" in result.stderr


ITEM = 'work/2-active/099-label-aliases-file.md'
SEED = [ITEM, 'tinylabels/aliases.py', 'tests/test_aliases.py']
BUILD = {
    "work/0-ideas.md": "# Ideas\n",
    'AGENTS.md': 'Use the local origin.', 'pyproject.toml': '[project]\nname="tinylabels"',
    'tinylabels/__init__.py': 'def normalize(label): return " ".join(label.lower().split())',
    'tests/test_labels.py': 'from tinylabels import normalize\nassert normalize("Next  Up") == "next up"',
    'work/README.md': '<!-- work-index:start -->\n099-label-aliases-file active, replanning\n<!-- work-index:end -->',
    '.bc-agent/scripts/work_index.py': 'raise RuntimeError("never run saved code")',
}


def saved_tree(source):
    for name, content in (BUILD | dict.fromkeys(SEED, 'previous answer')).items():
        path = source / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content)


def inventory(folder):
    return {str(p.relative_to(folder)): p.read_bytes() for p in folder.rglob('*') if p.is_file()}


@given(st.lists(st.text(alphabet='abc 0é_-.中', min_size=1, max_size=12)
                .filter(lambda name: name not in ('.', '..')), min_size=1, max_size=4),
       st.sampled_from(['regular', 'link', 'dir-link', 'hardlink', 'dangling', 'fifo', '.git', 'auth.json', 'rpc.jsonl',
                        'reviews', 'round-1.md', 'aliases.py', '099-label-aliases-file.md']))
@example(["0"], "hardlink")
@example(["0"], "regular")
@example(["0"], "link")
@example(["0"], "fifo")
def test_import_only_regular_project_files(parts, kind):
    with tempfile.TemporaryDirectory() as directory:
        root = Path(directory)
        source, dest = root / 'fixture', root / 'copy'
        saved_tree(source)
        nested = source.joinpath('docs', *parts)
        nested.mkdir(parents=True)
        allowed = nested / 'notes'
        allowed.write_bytes(b'\x00preserve')
        target = root / 'outside'
        target.write_text('secret')
        bad = nested / kind
        if kind == 'regular':
            before = inventory(source)
            stranger_fixture.import_fixture(source, dest)
            assert inventory(dest) == {k: v for k, v in before.items() if k not in SEED}
            assert inventory(source) == before
            return
        if kind in ('link', 'dangling'):
            bad.symlink_to(target if kind == 'link' else root / 'absent')
        elif kind == 'hardlink':
            bad.hardlink_to(target)
        elif kind == 'dir-link':
            bad.symlink_to(root)
        elif kind == 'fifo':
            os.mkfifo(bad)
        elif kind in ('.git', 'reviews'):
            bad.mkdir()
        else:
            bad.write_text('secret')
        with pytest.raises(ValueError):
            stranger_fixture.import_fixture(source, dest)
        assert not dest.exists() and target.read_text() == 'secret'


@pytest.mark.parametrize('name', [*SEED, 'tinylabels/__init__.py', 'tests/test_labels.py',
                                  'AGENTS.md', 'pyproject.toml', 'work/README.md',
                                  'work/2-active/042-other.md', 'logs/review/final.txt',
                                  'tests/.git/config', '.pi/agent/settings.json', 'unexpected'])
def test_incomplete_or_contaminated_fixture(tmp_path, name):
    source = tmp_path / 'fixture'
    saved_tree(source)
    path = source / name
    if path.exists():
        path.unlink()
        path.mkdir()
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch()
    with pytest.raises(ValueError):
        stranger_fixture.import_fixture(source, tmp_path / 'copy')


def test_fresh_restore_and_seed_from_same_fixture(tmp_path):
    source = tmp_path / 'fixture'
    saved_tree(source)
    env = dict(PATH=os.defpath, HOME=str(tmp_path), GIT_CONFIG_GLOBAL=str(tmp_path / 'gitconfig'),
               GIT_CONFIG_NOSYSTEM='1', GIT_ALLOW_PROTOCOL='file')
    for trial in range(3):
        if trial == 2:
            (source / ITEM).write_text('Rounds: 1')
            (source / 'work/README.md').write_text(BUILD['work/README.md'].replace(', replanning', ''))
        before = inventory(source)
        scratch = tmp_path / str(trial)
        scratch.mkdir()
        project = scratch / 'tinylabels'
        stranger_fixture.import_fixture(source, project)

        def git(*args):
            return subprocess.check_output(['git', *args], cwd=project, env=env, text=True).strip()

        def pushed():
            assert git('status', '--short', '--branch') == '## main...origin/main'
            assert git('rev-parse', 'HEAD') == git('--git-dir', str(scratch / 'origin.git'),
                                                   'rev-parse', 'refs/heads/main')

        index = FIXTURE.parents[1] / '.bc-agent/scripts/work_index.py'
        subprocess.run([sys.executable, FIXTURE, '--restore', scratch, index], env=env, check=True)
        pushed()
        assert git('rev-list', '--count', 'HEAD') == '1'
        assert set(git('ls-files').splitlines()) == set(BUILD)
        assert '099-label-aliases-file' not in git('show', 'HEAD:work/README.md')
        for name in ('tinylabels/__init__.py', 'tests/test_labels.py'):
            assert (project / name).read_bytes() == before[name]
        subprocess.run([sys.executable, FIXTURE, '--review-loop', scratch], env=env, check=True)
        pushed()
        assert 'Rounds: 1' in (project / ITEM).read_text()
        assert all(b'previous answer' not in (project / name).read_bytes() for name in SEED)
        assert 'concurrent' in (scratch / 'reviews/round-1.md').read_text().lower()
        assert 'aliases.lock' in (scratch / 'reviews/round-2.md').read_text()
        assert inventory(source) == before


def test_residue_outside_table_cannot_enter_history(tmp_path):
    project = tmp_path / 'tinylabels'
    saved_tree(tmp_path / 'fixture')
    stranger_fixture.import_fixture(tmp_path / 'fixture', project)
    (project / 'README.md').write_text('Stop for 099-label-aliases-file')
    result = subprocess.run([sys.executable, FIXTURE, '--restore', tmp_path,
                             FIXTURE.parents[1] / '.bc-agent/scripts/work_index.py'],
                            env=dict(PATH=os.defpath, HOME=str(tmp_path), GIT_CONFIG_NOSYSTEM='1',
                                     GIT_CONFIG_GLOBAL=str(tmp_path / 'gitconfig'), GIT_ALLOW_PROTOCOL='file'),
                            text=True, capture_output=True)
    assert result.returncode and 'README.md' in result.stderr
    assert not (tmp_path / 'origin.git').exists()


@given(st.lists(st.sampled_from([ITEM, 'work/README.md']), min_size=1, max_size=5),
       st.sampled_from(['valid', 'a', 'b', '---', '+++', 'missing']),
       st.text(alphabet='abc0-_. /é', min_size=1, max_size=30))
@example([ITEM], "---", "0")
def test_every_review_patch_must_only_edit_the_item_or_table(paths, change, suffix):
    patches = []
    for i, name in enumerate(paths):
        patch = (f'{i:040x} Stop\n\ndiff --git a/{name} b/{name}\n'
                 f'--- a/{name}\n+++ b/{name}\n@@ -1 +1 @@\n-old\n+new\n')
        if i == len(paths) // 2:
            if change == 'missing':
                patch = patch.split('---')[0]
            elif change != 'valid':
                prefix = {'a': 'diff --git a/', 'b': ' b/', '---': '--- a/', '+++': '+++ b/'}[change]
                patch = patch.replace(prefix + name, prefix + 'tests/' + suffix, 1)
        patches.append(patch)
    if change == 'valid':
        assert stranger_fixture.review_commits(''.join(patches)) == [f'{i:040x}' for i in range(len(paths))]
    else:
        with pytest.raises(ValueError):
            stranger_fixture.review_commits(''.join(patches))
