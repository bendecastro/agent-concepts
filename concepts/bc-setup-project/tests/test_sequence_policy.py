"""Exercise the installed policy on disposable, committed projects."""
from itertools import product
import json
import os
from pathlib import Path
import runpy
import shutil
import socket
import subprocess
import sys

import pytest

SCRIPT = Path(__file__).resolve().parents[1] / 'body/sequence_policy.py'
resolve = runpy.run_path(str(SCRIPT))['resolve']
VECTORS = json.loads(Path(__file__).with_name('sequence-coordination-v1.json').read_text())


def git(root, *args):
    return subprocess.check_output(['git', '-c', 'user.name=Fixture', '-c', 'user.email=test@example.org',
                                    '-c', 'commit.gpgsign=false', *args], cwd=root).decode().strip()


def commit(root, raw):
    (root / 'AGENTS.md').write_bytes(raw)
    git(root, 'add', 'AGENTS.md')
    git(root, 'commit', '-qm', 'instructions')
    return git(root, 'rev-parse', 'HEAD')


@pytest.fixture
def project(tmp_path, monkeypatch):
    monkeypatch.setenv('GIT_CONFIG_GLOBAL', str(tmp_path / 'gitconfig'))
    monkeypatch.delenv('GIT_CONFIG_COUNT', raising=False)
    monkeypatch.setenv('XDG_CONFIG_HOME', str(tmp_path))
    root = tmp_path / 'manual'
    (root / 'work').mkdir(parents=True)
    (root / '.bc-agent/scripts').mkdir(parents=True)
    shutil.copy(SCRIPT.with_name('work_index.py'), root / '.bc-agent/scripts')
    git(root, 'init', '-q', '-b', 'main')
    (root / '.git/bc-drain').mkdir()
    return root


def register(root, policy, **fields):
    record = dict(version=1, project=git(root, 'rev-parse', 'HEAD'), main=str(root),
                  branch='main', policy=policy)
    if policy == 'managed-v1':
        record['copiesAgree'] = True
    (root / '.git/bc-drain/checkout.json').write_text(json.dumps(record | fields))


def bind(root, settings, default='press'):
    binding = root.parent / 'agent-concepts/sequence-binding.json'
    binding.parent.mkdir(exist_ok=True)
    shared = root.parent / 'shared.json'
    binding.write_text(json.dumps(dict(version=1, settings=str(shared), default=default)))
    if settings is not None:
        shared.write_text(json.dumps(settings))
    return shared


def checkout_evidence(project, x):
    drain = project / '.git/bc-drain'
    status = drain / 'write-status.json'
    if x['status']:
        status.touch()
    else:
        status.unlink(missing_ok=True)
    if not x['registered']:
        (drain / 'checkout.json').unlink(missing_ok=True)
        return
    actual, trusted = x['actual'], x['trusted']
    fields = dict(version=x['reader'], copiesAgree=x['copiesAgree'])
    if actual[0] != trusted[0]:
        fields['project'] = '0' * 40
    if actual[1] != trusted[1]:
        fields['main'] = str(project.parent / 'original')
    register(project, x['previous'] or x['policy'], **fields)


@pytest.mark.parametrize('case', VECTORS['cases'], ids=lambda case: case['id'])
def test_shared_decisions(project, monkeypatch, case):
    x = VECTORS['base'] | case['input']
    policy = x['policy']
    markers = policy if isinstance(policy, list) else [policy] if policy else []
    commit(project, b'\xff' if policy is False else
           ''.join(f'Sequence coordination: {m}\n' for m in markers).encode())
    if 'working' in x:
        (project / 'AGENTS.md').write_text('Sequence coordination: ' + x['working'])
    if x['actual'][2] != x['trusted'][2]:
        git(project, 'switch', '-qc', x['actual'][2])
    checkout_evidence(project, x)
    if x['binding']:
        bind(project, x['settings'], x['default'])
    monkeypatch.setattr(socket, 'gethostname', lambda: x['host'])
    for key, value in x['gitEnv'].items():
        monkeypatch.setenv(key, value)
    result = resolve(project)
    assert result['decision'] == case['result']
    assert result['allowed'] == case['allowed']
    if case['result'].startswith('managed:'):
        assert 'not enabled yet' in result['remedy']
    assert str(project.parent) not in json.dumps(result)


def test_route_product(project, monkeypatch):
    probe = runpy.run_path(str(SCRIPT.parents[2] / 'bc-ready-to-done/tests/fixtures/sequence-coordination/probe.py'))
    base = VECTORS['base']
    bind(project, base['settings'], base['default'])
    monkeypatch.setattr(socket, 'gethostname', lambda: base['host'])
    differences = []
    last_policy = ''
    branch = 'main'
    for count, x in enumerate(probe['route_inputs'](base), 1):
        if branch != x['actual'][2]:
            branch = x['actual'][2]
            if branch == 'main':
                git(project, 'switch', '-q', branch)
            else:
                git(project, 'switch', '-qC', branch)
        policy = x['policy']
        if policy != last_policy:
            commit(project, f'Sequence coordination: {policy}\n'.encode() if policy else b'')
            last_policy = policy
        checkout_evidence(project, x)
        with monkeypatch.context() as env:
            for key, value in x['gitEnv'].items():
                env.setenv(key, value)
            result = resolve(project)
        expected = [result['decision'], result['allowed']]
        answer = probe['route'](x)
        if answer != expected:
            differences.append((x, answer, expected))
    assert count == 4 * 4 * 2 * 2 * (1 + 2 ** 3)
    assert not differences, (len(differences), count, differences[:1])


def command(root):
    result = subprocess.run([sys.executable, '-I', SCRIPT, root], cwd=root.parent,
                            capture_output=True, text=True, check=True)
    assert not result.stderr and str(root.parent) not in result.stdout
    return json.loads(result.stdout)


@pytest.mark.parametrize('state', ['untracked', 'staged', 'changed', 'deleted', 'malformed', 'duplicate',
                                   'symlink', 'removed', 'status', 'prior-mode', 'contrary-mode'])
def test_only_committed_markers_count(project, state):
    path = project / 'AGENTS.md'
    marker = b'Sequence coordination: standalone-v1\n'
    if state in ('untracked', 'staged', 'status'):
        git(project, 'commit', '--allow-empty', '-qm', 'no instructions')
        path.write_bytes(marker)
        if state == 'staged':
            git(project, 'add', 'AGENTS.md')
        if state == 'status':
            (project / '.git/bc-drain/write-status.json').write_text('{"phase":"idle"}')
    else:
        commit(project, marker)
        register(project, 'standalone-v1')
        if state == 'changed':
            path.write_bytes(b'Sequence coordination: managed-v1\n')
            git(project, 'add', 'AGENTS.md')
        elif state == 'deleted':
            path.unlink()
        elif state == 'symlink':
            path.unlink()
            path.symlink_to(marker.decode())
            git(project, 'commit', '-qam', 'redirected instructions')
        elif state == 'removed':
            commit(project, b'# Manual\n')
        elif state == 'prior-mode':
            commit(project, b'Sequence coordination: managed-v1\n')
        elif state == 'contrary-mode':
            register(project, 'managed-v1')
        else:
            commit(project, marker + (marker if state == 'duplicate' else b' Sequence Coordination = managed-v1\n'))
    result = command(project)
    expected = {'untracked': 'setup', 'staged': 'setup', 'changed': 'local', 'deleted': 'local'}
    assert result['decision'] == expected.get(state, 'reconcile')
    assert result['revision'] == git(project, 'rev-parse', 'HEAD')


@pytest.mark.parametrize('change', ['root-link', 'work-link', 'git-link', 'linked', 'detached', 'unborn',
                                    'shallow', 'checkout-link', 'directory-link', 'index-link', 'alien',
                                    'grafts', 'alternates', 'core-worktree', 'GIT_DIR', 'GIT_WORK_TREE',
                                    'GIT_COMMON_DIR', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY',
                                    'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_SHALLOW_FILE', 'GIT_GRAFT_FILE',
                                    'GIT_REPLACE_REF_BASE', 'GIT_CONFIG_COUNT', 'GIT_CONFIG', 'GIT_PREFIX',
                                    'GIT_IMPLICIT_WORK_TREE', 'GIT_NO_REPLACE_OBJECTS'])
def test_checkout_cannot_redirect_its_proof(project, monkeypatch, change):
    commit(project, b'Sequence coordination: standalone-v1\n')
    register(project, 'standalone-v1')
    other = project.parent / 'other'
    if change == 'root-link':
        other.symlink_to(project, target_is_directory=True)
        project = other
    elif change.endswith('-link'):
        names = {'work-link': 'work', 'git-link': '.git', 'checkout-link': '.git/bc-drain/checkout.json',
                 'directory-link': '.git/bc-drain', 'index-link': '.git/index'}
        path = project / names[change]
        path.rename(other)
        path.symlink_to(other)
    elif change == 'linked':
        (project / '.git').rename(other)
        (project / '.git').write_text(f'gitdir: {other}\n')
    elif change == 'detached':
        git(project, 'switch', '-q', '--detach')
    elif change == 'unborn':
        git(project, 'symbolic-ref', 'HEAD', 'refs/heads/empty')
    elif change == 'shallow':
        (project / '.git/shallow').write_text(git(project, 'rev-parse', 'HEAD') + '\n')
    elif change == 'alien':
        git(project, 'switch', '--orphan', 'unrelated')
        commit(project, b'# Other\nSequence coordination: standalone-v1\n')
        git(project, 'branch', '-M', 'main')
    elif change == 'grafts':
        (project / '.git/info/grafts').write_text('')
    elif change == 'alternates':
        (project / '.git/objects/info/alternates').write_text('')
    elif change == 'core-worktree':
        git(project, 'config', 'core.worktree', str(project.parent))
    else:
        monkeypatch.setenv(change, '0' if change == 'GIT_CONFIG_COUNT' else str(other))
    # Losing only line authority keeps rank; redirected or alien Git keeps nothing.
    ranked = change in ('root-link', 'work-link', 'git-link', 'checkout-link', 'directory-link', 'index-link',
                        'linked', 'detached', 'shallow', 'alternates')
    assert command(project)['allowed'] == (['read', 'rank'] if ranked else ['read'])


@pytest.mark.parametrize('kind', ['root-link', 'work-link', 'git-link', 'detached', 'subfolder', 'unborn', 'no-git',
                                  'linked-file', 'dangling-link'])
@pytest.mark.parametrize('marked', [False, True])
def test_unmarked_projects_keep_ordinary_rank(project, kind, marked):
    text = '# Manual\n' + ('Sequence coordination: managed-v1\n' if marked else '')
    other = project.parent / 'other'
    if kind in ('unborn', 'no-git'):
        (project / 'AGENTS.md').write_text(text)
        if kind == 'no-git':
            shutil.rmtree(project / '.git')
    elif kind == 'subfolder':
        commit(project, b'# Shelf\n')
        project = project / 'book'
        (project / 'work').mkdir(parents=True)
        commit(project, text.encode())
    elif kind == 'linked-file':
        (project / 'CLAUDE.md').write_text(text)
        (project / 'AGENTS.md').symlink_to('CLAUDE.md')
        git(project, 'add', '.')
        git(project, 'commit', '-qm', 'linked instructions')
    else:
        commit(project, text.encode())
        if kind == 'dangling-link':
            if marked:
                register(project, 'managed-v1')
            (project / 'AGENTS.md').unlink()
            (project / 'AGENTS.md').symlink_to('gone.md')
            git(project, 'commit', '-qam', 'dangling instructions')
        elif kind == 'detached':
            git(project, 'switch', '-q', '--detach')
        elif kind == 'root-link':
            other.symlink_to(project)
            project = other
        else:
            path = project / kind.replace('-link', '').replace('git', '.git')
            path.rename(other)
            path.symlink_to(other)
    result = command(project)
    assert result['allowed'] == (['read'] if marked else ['read', 'rank'])
    assert marked or result['decision'] == 'setup'


@pytest.mark.parametrize('change', ['removed', 'standalone'])
def test_unregistered_copy_uses_only_the_current_setting(project, change):
    git(project, 'add', '.')
    commit(project, b'Sequence coordination: managed-v1\n')
    tip = commit(project, b'# Manual\n' if change == 'removed' else b'Sequence coordination: standalone-v1\n')
    if change == 'standalone':
        result = scaffold(project, '--register-sequence', 'standalone-v1', 'main', tip)
        assert result.returncode == 0, result.stderr
        assert command(project)['decision'] == 'local'
    else:
        result = command(project)
        assert (result['decision'], result['allowed']) == ('setup', ['read', 'rank'])


@pytest.mark.parametrize('state', ['standalone-v1', 'managed-v1', 'unknown-v2', 'status', 'lost'])
def test_marker_is_never_added_over_existing_evidence(project, state):
    git(project, 'add', '.')
    tip = commit(project, b'# Manual\n' if state == 'status' else
                 f'Sequence coordination: {"managed-v1" if state == "lost" else state}\n'.encode())
    if state == 'lost':
        register(project, 'managed-v1')
        tip = commit(project, b'# Manual\n')
    elif state == 'status':
        (project / '.git/bc-drain/write-status.json').write_text('{}')
    before = (project / 'AGENTS.md').read_bytes()
    assert scaffold(project, '--sequence-mode', 'standalone-v1', 'main', tip).returncode
    assert (project / 'AGENTS.md').read_bytes() == before


@pytest.mark.parametrize('bad', ['{', 'null', '[]', '{"sequenceMachine":false}', '{"machineNames":null}',
                                 '{"machineNames":{"unused":"a/b"}}', '{"sequenceMachine":" "}',
                                 '{"sequenceMachine":"press","sequenceMachine":"ink"}',
                                 '{"machineNames":{"ink":"press","ink":"other"}}',
                                 '{"version":2}', '{"unrelated":NaN}', '{"unrelated":1e999}'])
def test_invalid_settings_never_use_default(project, bad):
    commit(project, b'Sequence coordination: managed-v1\n')
    register(project, 'managed-v1')
    bind(project, {}).write_text(bad)
    result = command(project)
    assert result['decision'] in ('invalid', 'upgrade') and 'press' not in result['remedy']


@pytest.mark.parametrize('bad', ['wrong-anchor', 'managed-status', 'ambiguous-branch', 'missing-binding',
                                 'invalid-record', 'old-binding', 'missing-registration', 'missing-copies',
                                 'stale-contrary-project', 'short-project', 'invalid-version'])
def test_contrary_evidence_blocks_even_a_valid_marker(project, bad):
    policy = 'managed-v1' if bad in ('missing-binding', 'old-binding', 'missing-copies') else 'standalone-v1'
    anchor = commit(project, b'# Manual\n')
    commit(project, f'Sequence coordination: {policy}\n'.encode())
    register(project, policy)
    record = project / '.git/bc-drain/checkout.json'
    expected = 'reconcile'
    if bad == 'wrong-anchor':
        register(project, policy, project=anchor)
    elif bad == 'stale-contrary-project':
        register(project, policy, version=2, project='0' * 40)
        expected = 'identity'
    elif bad == 'short-project':
        register(project, policy, project=git(project, 'rev-parse', '--short', 'HEAD'))
        expected = 'identity'
    elif bad == 'invalid-version':
        register(project, policy, version=True)
        expected = 'upgrade'
    elif bad == 'managed-status':
        record.with_name('write-status.json').write_text('{"phase":"final"}')
    elif bad == 'ambiguous-branch':
        git(project, 'tag', 'main')
        register(project, policy, branch='heads/main')
        expected = 'identity'
    elif bad == 'invalid-record':
        record.write_text('{')
    elif bad == 'old-binding':
        bind(project, {})
        (project.parent / 'agent-concepts/sequence-binding.json').write_text('{"version":true}')
        expected = 'upgrade'
    elif bad == 'missing-registration':
        record.unlink()
        expected = 'identity'
    elif bad == 'missing-copies':
        data = json.loads(record.read_text())
        del data['copiesAgree']
        record.write_text(json.dumps(data))
    else:
        expected = 'restore'
    result = command(project)
    assert result['decision'] == expected
    assert result['allowed'] == (['read', 'rank'] if bad in ('missing-registration', 'ambiguous-branch') else ['read'])


def test_full_and_short_overlap_for_every_casing_and_map_order(project, monkeypatch):
    commit(project, b'Sequence coordination: managed-v1\n')
    register(project, 'managed-v1')
    aliases = [('ink', 'press'), ('INK.lab', 'proof')]
    for letters, order, suffix in product(product('iI', 'nN', 'kK'), (aliases, aliases[::-1]), ('.lab', '.test')):
        host = ''.join(letters) + suffix
        monkeypatch.setattr(socket, 'gethostname', lambda: host)
        bind(project, dict(machineNames=dict(order)))
        expected = 'mapping' if suffix == '.lab' else 'managed:press'
        assert resolve(project)['decision'] == expected, (host, order)


@pytest.mark.parametrize('kind', ['linked', 'submodule', 'alternates', 'shallow'])
@pytest.mark.parametrize('mode', ['unmarked', 'managed-v1', 'contrary'])
def test_ordinary_rank_does_not_need_line_checkout(project, kind, mode):
    commit(project, b'Sequence coordination: managed-v1\n' if mode == 'managed-v1' else b'# Manual\n')
    if mode == 'contrary':
        register(project, 'managed-v1')
    if kind == 'linked':
        other = project.parent / 'linked'
        git(project, 'worktree', 'add', '-q', str(other))
        project = other
    elif kind == 'submodule':
        git(project, 'switch', '-q', '--detach')
        other = project.parent / 'modules/manual'
        other.parent.mkdir()
        (project / '.git').rename(other)
        (project / '.git').write_text(f'gitdir: {other}\n')
    elif kind == 'alternates':
        (project / '.git/objects/info/alternates').write_text('')
    else:
        (project / '.git/shallow').write_text(git(project, 'rev-parse', 'HEAD') + '\n')
    result = command(project)
    assert result['allowed'] == (['read', 'rank'] if mode == 'unmarked' else ['read'])


def scaffold(root, *args):
    return subprocess.run([sys.executable, '-I', SCRIPT.with_name('scaffold.py'), '--root', root, *args],
                          cwd=root, capture_output=True, text=True)


@pytest.mark.parametrize('mode', ['standalone-v1', 'managed-v1'])
@pytest.mark.parametrize('existing', [False, True])
def test_reviewed_marker_only_appends_after_setup(project, mode, existing):
    path = project / 'AGENTS.md'
    if existing:
        path.write_bytes(b'# Custom\r\nKeep this.')
    assert scaffold(project, '--slug', 'manual').returncode == 0
    git(project, 'add', '.')
    git(project, 'commit', '-qm', 'setup')
    before = path.read_bytes()
    choice = ('--sequence-mode', mode, 'main', git(project, 'rev-parse', 'HEAD'))
    assert scaffold(project, *choice, '--dry-run').returncode == 0
    assert path.read_bytes() == before and b'Sequence coordination:' not in before
    result = scaffold(project, *choice)
    assert path.read_bytes() == before + (b'' if before.endswith(b'\n') else b'\n') + (
        f'Sequence coordination: {mode}\n'.encode()), result.stderr
    assert git(project, 'status', '--porcelain').strip() == 'M AGENTS.md'
    assert command(project)['decision'] == 'setup'
    assert not (project / '.git/bc-drain/checkout.json').exists()


@pytest.mark.parametrize('mode,agree', list(product(['standalone-v1', 'managed-v1'], [False, True])))
def test_registration_requires_reviewed_commit_and_managed_agreement(project, mode, agree):
    git(project, 'add', '.')
    tip = commit(project, f'# Handbook\nSequence coordination: {mode}\n'.encode())
    flag = ['--copies-reconciled'] if agree else []
    result = scaffold(project, '--register-sequence', mode, 'main', tip, *flag)
    record = project / '.git/bc-drain/checkout.json'
    if mode == 'managed-v1' and not agree:
        assert result.returncode and not record.exists()
        return
    assert record.is_file(), result.stderr
    data = json.loads(record.read_text())
    assert data == dict(version=1, project=tip, main=str(project), branch='main', policy=mode,
                        **({'copiesAgree': True} if mode == 'managed-v1' else {}))
    assert command(project)['decision'] == ('local' if mode == 'standalone-v1' else 'restore')
    assert not record.with_name('write-status.json').exists()


@pytest.mark.parametrize('bad', ['status', 'existing', 'wrong-mode', 'no-marker', 'duplicate',
                                 'staged', 'dirty', 'branch', 'tip', 'alias', 'redirect', 'dry-run', 'force'])
def test_registration_preserves_uncertain_evidence(project, bad, monkeypatch):
    marker = b'Sequence coordination: standalone-v1\n'
    git(project, 'add', '.')
    tip = commit(project, b'# Manual\n' if bad in ('no-marker', 'staged') else marker * (2 if bad == 'duplicate' else 1))
    record = project / '.git/bc-drain/checkout.json'
    if bad == 'status':
        record.with_name('write-status.json').write_text('{}')
    elif bad == 'existing':
        record.write_text('preserve')
    elif bad == 'staged':
        (project / 'AGENTS.md').write_bytes(marker)
        git(project, 'add', '.')
    elif bad == 'dirty':
        (project / 'notes').touch()
    elif bad == 'alias':
        alias = project.parent / 'alias'
        alias.symlink_to(project)
        project = alias
    elif bad == 'redirect':
        monkeypatch.setenv('GIT_DIR', str(project / '.git'))
    flags = {'dry-run': ['--dry-run'], 'force': ['--force'], 'wrong-mode': ['--copies-reconciled']}
    result = scaffold(project, '--register-sequence', 'managed-v1' if bad == 'wrong-mode' else 'standalone-v1',
                      'topic' if bad == 'branch' else 'main', '0' * 40 if bad == 'tip' else tip, *flags.get(bad, []))
    assert (result.returncode == 0) == (bad == 'dry-run')
    assert (record.read_text() if record.exists() else None) == ('preserve' if bad == 'existing' else None)


@pytest.mark.parametrize('flag', [[], ['--force'], ['--force-root']])
@pytest.mark.parametrize('policy', ['managed-v1', 'standalone-v1', 'unknown-v2'])
def test_refresh_preserves_root_coordination(project, flag, policy):
    before = f'# Custom\nSequence coordination: {policy}\n'.encode()
    commit(project, before)
    result = scaffold(project, '--slug', 'manual', *flag)
    assert (project / 'AGENTS.md').read_bytes() == before
    assert result.returncode == 0
    assert not (project / '.git/bc-drain/checkout.json').exists()


@pytest.mark.parametrize('mode', ['managed-v1', 'standalone-v1'])
def test_unsupported_registration_needs_upgrade_before_reading_its_fields(project, mode):
    commit(project, f'Sequence coordination: {mode}\n'.encode())
    (project / '.git/bc-drain/checkout.json').write_text('{"version":2}')
    result = command(project)
    assert result['decision'] == 'upgrade'
    assert result['allowed'] == (['read', 'rank'] if mode == 'standalone-v1' else ['read'])


@pytest.mark.parametrize('linked', [False, True])
def test_standalone_requires_a_regular_installed_index_for_line_authority(project, linked):
    commit(project, b'Sequence coordination: standalone-v1\n')
    register(project, 'standalone-v1')
    reader = project.parent / SCRIPT.name
    shutil.copy(SCRIPT, reader)
    if linked:
        reader.with_name('work_index.py').symlink_to(project / '.bc-agent/scripts/work_index.py')
    result = runpy.run_path(str(reader))['resolve'](project)
    assert (result['decision'], result['allowed']) == ('upgrade', ['read', 'rank'])


SHAPES = ['plain', 'root-link', 'linked', 'subfolder', 'detached', 'branch', 'alternates', 'shallow', 'cut',
          'redirect-parent', 'redirect-elsewhere']


def instructions(root, mode, linked=False):
    (root / 'book/work').mkdir(parents=True)
    (root / 'book/AGENTS.md').write_text('# Book\n')
    if linked:
        (root / 'AGENTS.md').symlink_to('CLAUDE.md')
    path = root / ('CLAUDE.md' if linked else 'AGENTS.md')
    for setting in ('managed', mode) if mode != 'managed' else ('managed',):
        path.write_text(f'Sequence coordination: {setting}-v1\n' if setting else '# Manual\n')
        git(root, 'add', '.')
        git(root, 'commit', '-qm', 'instructions')


def reshape(root, shape):
    """Return the project path to ask about."""
    other = root.parent / 'other'
    if shape == 'root-link':
        other.symlink_to(root)
    elif shape == 'linked':
        git(root, 'worktree', 'add', '-q', '-b', 'second', str(other))
    elif shape == 'shallow':
        git(root, 'clone', '-q', '--depth=1', root.as_uri(), str(other))
    elif shape == 'alternates':
        git(root, 'clone', '-q', '--shared', str(root), str(other))
    else:
        if shape == 'detached':
            git(root, 'switch', '-q', '--detach')
        elif shape == 'branch':
            git(root, 'switch', '-qc', 'topic')
        elif shape == 'cut':
            # A full repository made shallow in place still holds the older commits.
            git(root, 'fetch', '-q', '--depth=1', root.as_uri(), 'HEAD')
            assert git(root, 'rev-list', '--count', 'HEAD') == '1'
        elif shape.startswith('redirect'):
            other.mkdir()
            git(root, 'config', 'core.worktree', str(root.parent if shape.endswith('parent') else other))
        return root / 'book' if shape == 'subfolder' else root
    return other


@pytest.mark.parametrize('mode', ['', 'standalone', 'managed'])
@pytest.mark.parametrize('shape', SHAPES)
@pytest.mark.parametrize('linked', [False, True])
@pytest.mark.parametrize('evidence', ['none', 'registered', 'status'])
def test_generated_checkouts_use_current_setting_and_local_evidence(project, shape, linked, mode, evidence):
    instructions(project, mode, linked)
    asked = reshape(project, shape)
    # The registration records managed mode, even after change or removal.
    enrolled = mode == 'managed' or linked and bool(mode)
    restricted = enrolled or shape.startswith('redirect') or evidence != 'none'
    expected = ['read'] if restricted else ['read', 'rank']
    common = Path(git(asked, 'rev-parse', '--path-format=absolute', '--git-common-dir'))
    (common / 'bc-drain').mkdir(exist_ok=True)
    if evidence == 'registered':
        register(common.parent, 'managed-v1')
    elif evidence == 'status':
        (common / 'bc-drain/write-status.json').write_text('{}')
    top = asked.parent if shape == 'subfolder' else asked
    tip = git(asked, 'rev-parse', 'HEAD')

    def local(change):
        if change == 'hidden':
            (common / 'info/attributes').write_text('* -diff\n')
            (top / '.gitattributes').write_text('* binary\n')
            for key, value in {'log.diffMerges': 'off', 'log.follow': 'true', 'diff.external': 'true',
                               'core.attributesFile': str(common / 'info/attributes')}.items():
                git(asked, 'config', key, value)
        elif change == 'edited':
            (top / 'AGENTS.md').write_text('# Manual\n' if enrolled else 'Sequence coordination: standalone-v1\n')
            if not shape.startswith('redirect'):
                git(top, 'add', '.')
        elif change == 'missing':
            (top / 'AGENTS.md').unlink()

    for change in ('none', 'hidden', 'edited', 'missing'):
        local(change)
        result = resolve(asked)
        assert result['allowed'] == expected, change
        assert result['revision'] == (None if shape.startswith('redirect') else tip), change
        assert not restricted or result['decision'] != 'setup', change
        assert not shape.startswith('redirect') or result['decision'] == 'identity', change
    git(asked, 'config', 'diff.external', '')
    if shape in ('plain', 'detached', 'branch', 'cut'):
        git(asked, 'reset', '-q', '--hard')
        (common / 'info/attributes').write_text('AGENTS.md -diff\n')
        before = (asked / 'AGENTS.md').read_bytes()
        branch = 'topic' if shape == 'branch' else 'main'
        clean = shape in ('plain', 'branch') and not linked and evidence == 'none'
        for flag, requested in product(('--register-sequence', '--sequence-mode'), ('standalone', 'managed')):
            register_mode = flag == '--register-sequence'
            permitted = clean and (mode == requested if register_mode else not mode)
            extra = ['--copies-reconciled'] if register_mode and requested == 'managed' else []
            result = scaffold(asked, flag, requested + '-v1', branch, tip, '--dry-run', *extra)
            assert (result.returncode == 0) == permitted, (flag, requested, result.stdout)
        assert (common / 'bc-drain/checkout.json').exists() == (evidence == 'registered')
        assert (asked / 'AGENTS.md').read_bytes() == before


@pytest.mark.parametrize('damage', ['missing', 'truncated'])
@pytest.mark.parametrize('name', ['HEAD', 'HEAD^{tree}', 'HEAD:AGENTS.md', 'HEAD:docs', 'HEAD:docs/C.md', 'direct'])
def test_unreadable_committed_instructions_never_grant_rank(project, damage, name):
    if name == 'direct':
        commit(project, b'# Manual\n')
        name = 'HEAD:AGENTS.md'
    else:
        (project / 'docs').mkdir()
        (project / 'docs/C.md').write_text('# Manual\n')
        (project / 'AGENTS.md').symlink_to('docs/C.md')
        git(project, 'add', '.')
        git(project, 'commit', '-qm', 'linked')
    oid = git(project, 'rev-parse', name)
    path = project / '.git/objects' / oid[:2] / oid[2:]
    if damage == 'missing':
        path.unlink()
    else:
        path.chmod(0o600)
        path.write_bytes(path.read_bytes()[:-6])
    result = command(project)
    assert (result['decision'], result['allowed']) == ('reconcile', ['read'])


def intercept_git(project, monkeypatch, rule):
    wrapper = project.parent / 'git'
    wrapper.write_text(f'#!/bin/sh\ncase " $* " in {rule};; esac\nexec "{shutil.which("git")}" "$@"\n')
    wrapper.chmod(0o755)
    monkeypatch.setenv('PATH', str(project.parent) + os.pathsep + os.environ['PATH'])


@pytest.mark.parametrize('operation', ['ls-tree', 'cat-file'])
def test_git_printing_nothing_is_not_absence(project, monkeypatch, operation):
    commit(project, b'Sequence coordination: managed-v1\n')
    intercept_git(project, monkeypatch, f'*" {operation} "*) exit 0')
    result = command(project)
    assert (result['decision'], result['allowed']) == ('reconcile', ['read'])


@pytest.mark.parametrize('reply', ['blob 2\\nx\\n', 'blob 1\\nxx'])
def test_incomplete_git_blob_is_not_absence(project, monkeypatch, reply):
    commit(project, b'Sequence coordination: managed-v1\n')
    intercept_git(project, monkeypatch, f'*" --batch "*) read oid; printf "%s {reply}" "$oid"; exit 0')
    result = command(project)
    assert (result['decision'], result['allowed']) == ('reconcile', ['read'])


def test_missing_instructions_on_git_without_nul_queries(project, monkeypatch):
    git(project, 'commit', '--allow-empty', '-qm', 'no instructions')
    intercept_git(project, monkeypatch, '*" cat-file "*" -z "*) exit 1')
    result = command(project)
    assert (result['decision'], result['allowed']) == ('setup', ['read', 'rank'])


@pytest.mark.parametrize('entry', ['file', 'folder', 'link'])
def test_git_recognizes_zero_padded_modes(project, entry):
    marker = b'Sequence coordination: managed-v1\n'
    if entry == 'file':
        commit(project, marker)
    else:
        (project / 'docs').mkdir()
        (project / 'docs/C.md').write_bytes(marker)
        (project / 'AGENTS.md').symlink_to('docs/C.md')
        git(project, 'add', '.')
        git(project, 'commit', '-qm', 'link')
    tree = subprocess.check_output(['git', 'cat-file', 'tree', 'HEAD^{tree}'], cwd=project)
    mode = {'file': b'100644', 'link': b'120000', 'folder': b'40000'}[entry]
    tree = tree.replace(mode + b' ', b'0' + mode + b' ')
    oid = subprocess.check_output(['git', 'hash-object', '-t', 'tree', '-w', '--literally', '--stdin'],
                                  input=tree, cwd=project).decode().strip()
    git(project, 'update-ref', 'HEAD', git(project, 'commit-tree', oid, '-m', 'padded'))
    result = command(project)
    assert (result['decision'], result['allowed']) == ('identity' if entry == 'file' else 'reconcile', ['read'])


@pytest.mark.parametrize('link,text', [('../docs/C.md', True), ('/docs/C.md', True), ('AGENTS.md', True),
                                       ('docs/../docs/./C.md', False), ('docs/C.md/more', True), ('docs', True)])
def test_links_are_followed_inside_the_commit_only(project, link, text):
    (project / 'docs').mkdir()
    (project / 'docs/C.md').write_text('Sequence coordination: managed-v1\n')
    (project / 'AGENTS.md').symlink_to(link)
    git(project, 'add', '.')
    git(project, 'commit', '-qm', 'linked instructions')
    assert resolve(project)['allowed'] == (['read', 'rank'] if text else ['read'])


@pytest.mark.parametrize('marked', ['top', 'book', None])
def test_a_folder_in_a_repository_without_commits_reads_both_instructions(project, marked):
    (project / 'book/work').mkdir(parents=True)
    for name, folder in (('top', project), ('book', project / 'book')):
        (folder / 'AGENTS.md').write_text('Sequence coordination: managed-v1\n' if marked == name else '# Manual\n')
    assert resolve(project / 'book')['allowed'] == (['read'] if marked else ['read', 'rank'])


def test_a_linked_worktree_is_checked_against_the_main_checkout(project):
    instructions(project, 'standalone')
    register(project, 'standalone-v1')
    moved = project.rename(project.parent / 'moved')
    git(moved, 'worktree', 'add', '-q', '-b', 'topic', str(project))
    assert resolve(moved)['allowed'] == resolve(project)['allowed'] == ['read']


@pytest.mark.parametrize('shape', ['plain', 'root-link', 'linked', 'subfolder', 'detached', 'branch', 'copied',
                                   'copied-detached', 'older'])
def test_registered_standalone_keeps_rank_where_the_line_stops(project, shape):
    git(project, 'commit', '--allow-empty', '-qm', 'before the line')
    instructions(project, 'standalone')
    register(project, 'standalone-v1')
    if shape.startswith('copied'):
        asked = project.parent / 'copy'
        shutil.copytree(project, asked, symlinks=True)
        if shape.endswith('detached'):
            git(asked, 'switch', '-q', '--detach')
    elif shape == 'older':
        git(project, 'switch', '-q', '--detach', 'HEAD^')
        asked = project
    else:
        asked = reshape(project, shape)
    expected = (['read', 'rank', 'line', 'run'] if shape == 'plain' else
                ['read'] if shape.startswith('copied') or shape == 'older' else ['read', 'rank'])
    assert command(asked)['allowed'] == expected


@pytest.mark.parametrize('target', ['CLAUDE.md', 'gone.md', '../outside.md', 'sub/x', ':README.md',
                                    'CLAUDE.md\n', 'CLAUDE.md\r', 'CLAUDE.md\r\n', 'no\nsuch', './/missing'])
def test_a_link_without_a_marker_changes_nothing(project, target):
    (project / 'CLAUDE.md').write_text('# Manual\n')
    (project / 'README.md').write_text('Sequence coordination: managed-v1\n')
    (project.parent / 'outside.md').write_text('Sequence coordination: managed-v1\n')
    (project / 'AGENTS.md').symlink_to(target)
    git(project, 'add', '.')
    if target == 'sub/x':
        oid = git(project, 'commit-tree', git(project, 'write-tree'), '-m', 'submodule')
        git(project, 'update-index', '--add', '--cacheinfo', f'160000,{oid},sub')
    git(project, 'commit', '-qm', 'linked')
    result = command(project)
    assert (result['decision'], result['allowed']) == ('setup', ['read', 'rank'])


def test_a_standalone_project_may_become_managed(project):
    commit(project, b'Sequence coordination: standalone-v1\n')
    commit(project, b'Sequence coordination: managed-v1\n')
    register(project, 'managed-v1')
    bind(project, {'sequenceMachine': 'press', 'machineNames': {socket.gethostname(): 'press'}})
    assert command(project)['decision'] == 'managed:press'


def test_a_subfolder_cannot_carry_its_own_marker(project):
    commit(project, b'Sequence coordination: standalone-v1\n')
    (project / 'book/work').mkdir(parents=True)
    commit(project / 'book', b'Sequence coordination: standalone-v1\n')
    assert command(project / 'book')['decision'] == 'reconcile'


@pytest.mark.parametrize('enrolled_on', ['later', 'unmerged'])
@pytest.mark.parametrize('leftover', [None, 'checkout.json', 'write-status.json'])
def test_enrollment_outside_this_revision_counts_only_with_local_evidence(project, enrolled_on, leftover):
    tip = commit(project, b'# Manual\n')
    git(project, 'switch', '-qc', 'line')
    commit(project, b'Sequence coordination: managed-v1\n')
    git(project, 'switch', '-q', *(['--detach', tip] if enrolled_on == 'later' else ['main']))
    if leftover:
        (project / '.git/bc-drain' / leftover).write_text('{}')
    result = command(project)
    assert result['revision'] == tip
    assert result['allowed'] == (['read'] if leftover else ['read', 'rank'])


@pytest.mark.parametrize('leftover', ['checkout.json', 'write-status.json'])
def test_leftover_evidence_restricts_a_project_without_commits(project, leftover):
    (project / 'AGENTS.md').write_text('# Manual\n')
    assert command(project)['decision'] == 'setup'
    (project / '.git/bc-drain' / leftover).write_text('{}')
    result = command(project)
    assert (result['decision'], result['allowed']) == ('reconcile', ['read'])


def test_unregistered_copy_does_not_read_an_unrelated_commit(project):
    old = commit(project, b'Sequence coordination: managed-v1\n')
    git(project, 'switch', '--orphan', 'book')
    commit(project, b'# Manual\n')
    (project / '.git/objects' / old[:2] / old[2:]).unlink()
    result = command(project)
    assert (result['decision'], result['allowed']) == ('setup', ['read', 'rank'])


def test_a_local_blob_replacement_cannot_hide_managed_policy(project):
    commit(project, b'# Manual\n')
    commit(project, b'Sequence coordination: managed-v1\n')
    git(project, 'replace', 'HEAD:AGENTS.md', 'HEAD^:AGENTS.md')
    result = command(project)
    assert (result['decision'], result['allowed']) == ('identity', ['read'])


@pytest.mark.parametrize('linked', ['file', 'folder'])
def test_non_ascii_link_targets_under_the_c_locale(project, monkeypatch, linked):
    (project / '資料').mkdir()
    (project / '資料/AGENTS.md').write_text('Sequence coordination: managed-v1\n')
    path = project / ('AGENTS.md' if linked == 'file' else 'book')
    path.symlink_to('資料/AGENTS.md' if linked == 'file' else '資料')
    git(project, 'add', '.')
    git(project, 'commit', '-qm', 'link')
    if linked == 'folder':
        path.unlink()
        path.mkdir()
        project = path
    monkeypatch.setenv('LC_ALL', 'C')
    monkeypatch.setenv('PYTHONCOERCECLOCALE', '0')
    raw = subprocess.check_output([sys.executable, '-X', 'utf8=0', SCRIPT, project])
    result = json.loads(raw)
    assert (result['decision'], result['allowed']) == ('reconcile', ['read'])


def test_offline_blobless_clone_is_not_an_unmarked_project(project):
    commit(project, b'Sequence coordination: managed-v1\n')
    git(project, 'config', 'uploadpack.allowFilter', 'true')
    other = project.parent / 'partial'
    git(project, 'clone', '-q', '--filter=blob:none', '--no-checkout', project.as_uri(), str(other))
    project.rename(project.parent / 'offline')
    result = command(other)
    assert (result['decision'], result['allowed']) == ('reconcile', ['read'])
