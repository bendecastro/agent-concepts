"""Exercise the installed command against disposable, independently landed copies."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from types import SimpleNamespace

from hypothesis import HealthCheck, example, given, settings, strategies as st
import pytest


def git(root, *args):
    return subprocess.check_output(['git', '-C', root, *args]).decode().rstrip('\n')


def files(root):
    contents = {}
    for folder, dirs, names in os.walk(root):
        if '.git' in dirs:
            dirs.remove('.git')
        for name in names:
            path = Path(folder) / name
            if path.is_file():
                contents[path.relative_to(root)] = path.read_bytes()
    return contents


def inventory(c):
    return (files(c.target), files(c.builder), c.patch.read_bytes(),
            git(c.target, 'worktree', 'list', '--porcelain', '-z'),
            git(c.target, 'for-each-ref'), (c.target / '.git/index').read_bytes(),
            (c.admin / 'index').read_bytes() if c.admin.exists() else None)


@pytest.fixture
def copy(tmp_path, monkeypatch, request):
    for key in list(os.environ):
        if key.startswith('GIT_'):
            monkeypatch.delenv(key)
    monkeypatch.setenv('HOME', str(tmp_path))
    monkeypatch.setenv('XDG_CONFIG_HOME', str(tmp_path))
    monkeypatch.setenv('TMPDIR', str(tmp_path))
    t, b = tmp_path / 'project', tmp_path / 'builder copy'
    skill = tmp_path / 'installed skill'
    shutil.copytree(Path(__file__).parents[1] / 'body', skill)
    (tmp_path / 'link').symlink_to(skill, target_is_directory=True)
    variant = getattr(request, 'param', None)
    options = ['--ref-format=reftable'] if variant == 'reftable' else []
    content = variant if isinstance(variant, bytes) else b'[x]\n'
    if '--ref-format=reftable' in options and '--ref-format' not in subprocess.run(
            ['git', 'init', '-h'], capture_output=True, text=True).stdout:
        pytest.skip('Git lacks reftable support')
    git(tmp_path, 'init', *options, '-b', 'main', t)
    git(t, 'config', 'user.name', 'Fixture')
    git(t, 'config', 'user.email', 'test@example.org')
    git(t, 'config', 'status.showUntrackedFiles', 'no')
    (t / '.gitignore').write_text('out/\n')
    (t / 'old').touch()
    (t / 'step plan').write_text('[ ]\n')
    git(t, 'add', '-A')
    git(t, 'commit', '-m', 'base')
    base = git(t, 'rev-parse', 'HEAD')
    if variant == 'relative':
        git(t, 'config', 'worktree.useRelativePaths', 'true')
    git(t, 'worktree', 'add', '-b', 'build', b)
    for root in (t, b):
        (root / 'old').unlink()
        (root / 'step plan').write_bytes(content)
        (root / 'new binary').write_bytes(b'\0\xff')
    git(t, 'add', '-A')
    tree = git(t, 'write-tree')
    patch = tmp_path / 'reviewed diff'
    patch.write_bytes(subprocess.check_output(['git', '-C', t, 'diff', '--cached', '--binary']))
    (t / 'progress').touch()
    git(t, 'add', '.')
    git(t, 'commit', '-m', 'landing')
    landed = git(t, 'rev-parse', 'HEAD')
    git(t, 'commit', '--allow-empty', '-m', 'later')
    (b / 'out').mkdir()
    for name in ('exe', 'a b', 'line\nbreak'):
        (b / 'out' / name).touch()
    (b / 'out/exe').chmod(0o755)
    return SimpleNamespace(target=t, builder=b, admin=Path(git(b, 'rev-parse', '--git-dir')),
                           script=tmp_path / 'link/scripts/release-landed-copy.py', patch=patch,
                           tree=tree, args=dict(target=t, target_branch='main', builder=b,
                           branch='build', base=base, landed=landed, patch=patch,
                           sha256=hashlib.sha256(patch.read_bytes()).hexdigest()))


def run(c, mode='check', *options, **env):
    args = [v for k, value in c.args.items() for v in ('--' + k.replace('_', '-'), value)]
    result = subprocess.run([sys.executable, c.script, mode, *args, *options],
                            cwd=c.patch.parent, env={**os.environ, **env},
                            capture_output=True, text=True)
    return result.returncode, result.stdout + result.stderr


@pytest.mark.parametrize('copy', ['files', 'reftable'], indirect=True)
def test_exact(copy):
    assert_exact(copy)


def assert_exact(copy):
    before = inventory(copy)
    code, report = run(copy, 'check', '--no-protected-output')
    assert f'builder-tree={copy.tree}' in report and f'packet-tree={copy.tree}' in report, report
    assert code == 0 and 'ignored=3' in report
    assert inventory(copy) == before
    snapshot(copy)
    code, report = remove(copy)
    assert not code and 'branch=deleted' in report and not copy.builder.exists(), report
    assert files(copy.target) == before[0] and copy.patch.read_bytes() == before[2]


def snapshot(c):
    git(c.builder, 'add', '-A')
    git(c.builder, 'commit', '--no-verify', '-m', 'copy of ' + c.args['landed'])
    c.args.update(snapshot=git(c.builder, 'rev-parse', 'HEAD'), builder_tree=c.tree,
                  packet_tree=c.tree)


def remove(c, *protection):
    return run(c, 'remove', '--terminal-recorded', *(protection or ('--no-protected-output',)))


@pytest.mark.parametrize('record', [True, False])
@pytest.mark.parametrize('state', ['clean', 'dirty', 'gone'])
@pytest.mark.parametrize('branch', ['snapshot', 'advanced', 'missing'])
def test_release_decision(copy, record, state, branch):
    c = copy
    snapshot(c)  # historical proof, no earlier check in this process
    if not record:
        c.args['packet_tree'] = git(c.target, 'rev-parse', 'HEAD^{tree}')
    if state == 'gone':
        git(c.target, 'worktree', 'remove', c.builder)
    elif state == 'dirty':
        (c.builder / 'notes').touch()
    if branch == 'advanced':
        replacement = git(c.target, 'commit-tree', c.tree, '-p', c.args['base'], '-m', 'replacement')
        git(c.target, 'update-ref', 'refs/heads/build', replacement)
    elif branch == 'missing':
        git(c.target, 'update-ref', '-d', 'refs/heads/build')
    before = inventory(c)
    tip = git(c.target, 'rev-parse', 'HEAD')
    code, report = remove(c)
    assert git(c.target, 'rev-parse', 'HEAD') == tip and files(c.target) == before[0]
    assert str(c.builder) in report and 'branch=build' in report
    if record and state == 'clean' and branch == 'snapshot':
        assert code == 0, report
        assert 'worktree=removed' in report and 'branch=deleted' in report and 'ignored=3' in report
        assert not c.builder.exists() and not c.admin.exists()
        assert git(c.target, 'branch', '--format=%(refname)') == 'refs/heads/main'
        assert c.patch.read_bytes() == before[2]
    else:
        assert code and 'keep:' in report and inventory(c) == before


def retained(c, *options, **env):
    before = inventory(c)
    terminal = 'snapshot' in c.args
    mode = 'remove' if terminal else 'check'
    flags = ['--terminal-recorded'] if terminal else []
    code, report = run(c, mode, *flags, *(options or ('--no-protected-output',)), **env)
    assert code and 'keep:' in report and inventory(c) == before, report
    return report


@pytest.mark.parametrize('terminal', [False, True])
@pytest.mark.parametrize('fault', ['hash', 'landing', 'base', 'revision', 'abbrev', 'tree-object',
                                    'tracked', 'untracked', 'staged', 'patch', 'missing', 'internal'])
def test_invalid_proof(copy, terminal, fault):
    c = copy
    if terminal:
        snapshot(c)
    if fault == 'hash':
        c.args['sha256'] = '0' * 64
    elif fault == 'landing':
        c.args['landed'] = git(c.target, 'commit-tree', c.tree, '-m', 'unrelated')
    elif fault == 'base':
        c.args['base'] = git(c.target, 'commit-tree', c.args['base'] + '^{tree}', '-m', 'other')
    elif fault == 'revision':
        c.args['landed'] = 'HEAD~1'
    elif fault == 'abbrev':
        c.args['landed'] = c.args['landed'][:12]
    elif fault == 'tree-object':
        c.args['landed'] = c.tree
    elif fault == 'tracked':
        (c.builder / 'step plan').write_text('drift')
    elif fault == 'untracked':
        (c.builder / 'notes').touch()
    elif fault == 'staged':
        (c.builder / 'staged').touch()
        git(c.builder, 'add', 'staged')
        (c.builder / 'staged').unlink()
    elif fault == 'patch':
        c.patch.write_bytes(b'broken')
        c.args['sha256'] = hashlib.sha256(c.patch.read_bytes()).hexdigest()
    elif fault == 'missing':
        c.args['patch'] = c.patch.with_name('absent')
    else:
        packet = c.builder / 'out/packet'
        packet.write_bytes(c.patch.read_bytes())
        c.args['patch'] = c.patch.with_name('alias')
        c.args['patch'].symlink_to(packet)
    reasons = {'hash': 'patch hash mismatch', 'landing': 'landing not an ancestor',
               'base': 'snapshot parent mismatch' if terminal else 'builder checkout tip',
               'revision': 'expected full commit ID', 'abbrev': 'expected full commit ID',
               'tree-object': 'expected commit', 'tracked': 'tree mismatch',
               'untracked': 'tree mismatch', 'staged': 'dirty snapshot' if terminal else 'staged',
               'patch': 'git apply:', 'missing': 'absent', 'internal': 'external patch file'}
    assert reasons[fault] in retained(c).split('keep:')[-1]


@pytest.mark.parametrize('parents', [(), ('landed',), ('base', 'landed')])
def test_snapshot_needs_only_base_parent(copy, parents):
    c = copy
    snapshot(c)
    args = [v for k in parents for v in ('-p', c.args[k])]
    c.args['snapshot'] = git(c.target, 'commit-tree', c.tree, *args, '-m', 'other')
    git(c.builder, 'update-ref', 'HEAD', c.args['snapshot'])
    assert 'snapshot parent mismatch' in retained(c)


@pytest.mark.parametrize('terminal', [False, True])
@pytest.mark.parametrize('fault', ['branch', 'target_branch', 'symbolic', 'locked', 'alias', 'subdir',
                                    'detached', 'duplicate', 'main', 'foreign', 'same', 'override'])
def test_checkout_identity(copy, terminal, fault):
    c = copy
    if terminal:
        snapshot(c)
    if fault in ('branch', 'target_branch'):
        c.args[fault] = 'other'
    elif fault == 'symbolic':
        git(c.builder, 'branch', 'other')
        git(c.target, 'symbolic-ref', 'refs/heads/build', 'refs/heads/other')
    elif fault == 'locked':
        git(c.target, 'worktree', 'lock', c.builder)
    elif fault == 'alias':
        c.args['builder'] = c.patch.with_name('alias')
        c.args['builder'].symlink_to(c.builder)
    elif fault == 'subdir':
        c.args['target'] = c.target / 'subdir'
        c.args['target'].mkdir()
    elif fault == 'detached':
        git(c.builder, 'switch', '--detach')
    elif fault == 'duplicate':
        git(c.target, 'worktree', 'add', '--force', c.patch.with_name('second'), 'build')
    elif fault == 'main':
        git(c.target, 'worktree', 'add', '-b', 'new-target', c.patch.with_name('linked'))
        c.args.update(target=c.patch.with_name('linked'), target_branch='new-target',
                      builder=c.target, branch='main', base=git(c.target, 'rev-parse', 'HEAD'))
    elif fault == 'foreign':
        c.args['target'] = c.patch.with_name('clone')
        git(c.target, 'clone', c.target, c.args['target'])
    elif fault == 'same':
        c.args.update(target=c.builder, target_branch='build', landed=c.args['base'])
    else:
        decoy = c.patch.with_name('decoy')
        git(c.target, 'clone', c.target, decoy)
        admin = decoy / '.git'
        prior = (admin / 'index').read_bytes()
        for var, value in dict(DIR=admin, WORK_TREE=decoy, COMMON_DIR=admin, INDEX_FILE=admin / 'index',
                               OBJECT_DIRECTORY=admin / 'objects', NAMESPACE='other', CONFIG_COUNT='1').items():
            assert 'Git override' in retained(c, **{'GIT_' + var: str(value)})
            assert (admin / 'index').read_bytes() == prior
        return
    assert 'checkout' in retained(c).split('keep:')[-1]


@pytest.mark.parametrize('terminal', [False, True])
@pytest.mark.parametrize('operation', ['merge', 'CHERRY_PICK_HEAD', 'REVERT_HEAD', 'rebase-merge',
                                       'rebase-apply', 'sequencer', 'index.lock', 'BISECT_START', 'MERGE_RR',
                                       'MERGE_AUTOSTASH', 'UNKNOWN_STATE'])
def test_pending(copy, terminal, operation):
    c = copy
    if terminal:
        snapshot(c)
    if operation == 'merge':
        if not terminal:
            # A clean base, with no staged or unstaged bytes to expose the merge.
            git(c.builder, 'restore', '.')
            (c.builder / 'new binary').unlink()
        peer = git(c.builder, 'commit-tree', 'HEAD^{tree}', '-p', 'HEAD', '-m', 'peer')
        git(c.builder, 'merge', '--no-ff', '--no-commit', peer)
        assert not git(c.builder, 'status', '--porcelain')
        marker = c.admin / 'MERGE_HEAD'
    else:
        marker = c.admin / operation
        marker.write_text(c.args['base'] + '\n')
    saved = marker.read_bytes()
    assert marker.name in retained(c).split('keep:')[-1]
    assert marker.read_bytes() == saved


@pytest.mark.parametrize('terminal', [False, True])
@pytest.mark.parametrize('path', ['out', 'out/exe', 'out/line\nbreak', '.', '../out', '/out', ''])
def test_protected(copy, terminal, path):
    if terminal:
        snapshot(copy)
    assert 'protect' in retained(copy, '--protect', 'other', '--protect', path).split('keep:')[-1]


def test_old_folder_count(copy):
    snapshot(copy)
    # The old manifest counted out/ once. No count is passed to the command.
    (copy.builder / 'out/extra').touch()
    code, report = remove(copy, '--protect', 'out/ex')
    assert not code and 'ignored=4' in report and not copy.builder.exists()


@pytest.mark.parametrize('terminal', [False, True])
@pytest.mark.parametrize('hidden', ['sparse', 'assume-unchanged', 'skip-worktree', 'gitlink',
                                    'nested', 'filter', 'mode', 'fifo'])
def test_unsupported(copy, terminal, hidden):
    c = copy
    if terminal:
        snapshot(c)
    b = c.builder
    if hidden == 'sparse':
        git(b, 'sparse-checkout', 'init', '--cone')
    elif hidden in ('assume-unchanged', 'skip-worktree'):
        git(b, 'update-index', '--' + hidden, 'step plan')
        (b / 'step plan').write_text('hidden')
    elif hidden == 'gitlink':
        git(b, 'update-index', '--add', '--cacheinfo', '160000', c.args['base'], 'module')
    elif hidden == 'nested':
        git(b, 'init', 'out/nested')
        (b / 'out/nested/private').touch()
    elif hidden == 'filter':
        (c.target / '.git/info/attributes').write_text('* text=auto\n')
        (b / 'step plan').write_bytes(b'[x]\r\n')
        git(b, 'config', 'core.safecrlf', 'false')
    elif hidden == 'mode':
        git(b, 'config', 'core.filemode', 'false')
        (b / 'step plan').chmod(0o755)
    else:
        os.mkfifo(b / 'out/pipe')
    assert 'keep: unsupported' in retained(c)


def intercept(c, monkeypatch, action):
    """Change real Git state at command boundaries, without replacing Git's decision."""
    wrapper = c.patch.with_name('git')
    monkeypatch.setenv('REAL', shutil.which('git'))
    monkeypatch.setenv('PATH', str(wrapper.parent) + os.pathsep + os.environ['PATH'])
    wrapper.write_text('#!/bin/sh\nset -eu\n' + action + '\nexec "$REAL" "$@"\n')
    wrapper.chmod(0o755)


@pytest.mark.parametrize('fault', ['ref-lock', 'dirty', 'symbolic', 'checkout', 'replacement'])
def test_interruption(copy, monkeypatch, fault):
    c = copy
    snapshot(c)
    git(c.target, 'branch', 'other', c.args['snapshot'])
    ref = c.target / '.git/refs/heads/build'
    if fault == 'ref-lock':
        ref.with_suffix('.lock').touch()
    else:
        actions = {'dirty': 'touch "$3/late"; exec "$REAL" "$@"',
                   'symbolic': '"$REAL" symbolic-ref refs/heads/build refs/heads/other',
                   'checkout': '"$REAL" worktree add ../replacement build 2>/dev/null',
                   'replacement': 'ln -s missing "$3"'}
        intercept(c, monkeypatch, f'''
if [ "$1 ${{2-}}" = "worktree remove" ]; then
    {actions[fault] if fault == 'dirty' else ''}
    "$REAL" "$@"
    {actions[fault]}
    exit 0
fi''')
    code, report = remove(c)
    assert code and 'keep:' in report and 'branch=not-deleted' in report, report
    assert git(c.target, 'rev-parse', 'build') == c.args['snapshot']
    if fault == 'dirty':
        assert (c.builder / 'late').exists() and 'worktree=intact registration=present' in report
    else:
        assert not c.admin.exists()
        if fault == 'symbolic':
            assert git(c.target, 'symbolic-ref', 'refs/heads/build') == 'refs/heads/other'
        if fault == 'ref-lock':
            assert 'worktree=removed' in report
            ref.with_suffix('.lock').unlink()
            retained(c)  # orphan, even after the lock clears
            git(c.target, 'update-ref', 'refs/heads/build', c.args['landed'])
            retained(c)  # same branch name, different work


def test_cli(copy):
    help_text = subprocess.check_output([sys.executable, copy.script, '--help'], text=True)
    assert 'Git 2.39' in help_text
    assert 'check' in help_text and 'remove' in help_text and '--terminal-recorded' in help_text
    snapshot(copy)
    before = inventory(copy)
    for options in ((), ('--terminal-recorded',), ('--no-protected-output',),
                    ('--terminal-recorded', '--protect', 'out', '--no-protected-output'),
                    ('--terminal-recorded', '--no-protected-output', '--branch', 'build')):
        code, report = run(copy, 'remove', *options)
        assert code and 'error:' in report and inventory(copy) == before
    for field in list(copy.args):
        value = copy.args.pop(field)
        code, report = remove(copy)
        assert code and 'error:' in report and inventory(copy) == before
        copy.args[field] = value


@pytest.mark.parametrize('operation', ['read-tree HEAD', 'add -A', 'write-tree', 'read-tree base',
                                       'apply --cached --whitespace=nowarn', 'write-tree packet'])
def test_failed_index_command(copy, monkeypatch, operation):
    c = copy
    snapshot(c)
    before = set(c.patch.parent.iterdir())
    command = operation.replace('base', c.args['base']).removesuffix(' packet')
    which = 'packet' if operation.endswith('packet') or command.startswith(('apply', 'read-tree ' + c.args['base'])) else 'live'
    intercept(c, monkeypatch, f'''
if [ "$*" = "{command}" ] && [ "${{GIT_INDEX_FILE##*/}}" = "{which}" ]; then
    touch "$GIT_INDEX_FILE.lock"
    echo 'index failure' >&2
    exit 1
fi''')
    assert 'index failure' in retained(c)
    assert set(c.patch.parent.iterdir()) == before | {c.patch.with_name('git')}


def test_intent_to_add(copy):
    git(copy.builder, 'add', '-N', 'new binary')
    assert 'staged' in retained(copy)


@pytest.mark.parametrize('marker', ['head-name', 'update-refs'])
def test_reserved_branch(copy, marker):
    snapshot(copy)
    peer = copy.patch.with_name('peer')
    git(copy.target, 'worktree', 'add', '--detach', peer)
    pending = Path(git(peer, 'rev-parse', '--git-dir')) / 'rebase-merge'
    pending.mkdir()
    (pending / marker).write_text('refs/heads/build\n')
    assert 'branch reserved' in retained(copy)


@pytest.mark.parametrize('fault', ['bad-tree', 'changed-proof', 'target-patch', 'linked-patch',
                                    'nested-root', 'nonregular', 'unsafe-temp'])
def test_record_revalidation(copy, fault):
    c = copy
    snapshot(c)
    if fault == 'bad-tree':
        c.args['builder_tree'] = c.args['base']
    elif fault == 'changed-proof':
        c.args['snapshot'] = c.args['landed']
    elif fault == 'target-patch':
        c.args['patch'] = c.target / 'review'
        shutil.copy(c.patch, c.args['patch'])
    elif fault == 'linked-patch':
        c.args['patch'] = c.builder / 'out/packet'
        c.args['patch'].symlink_to(c.patch)
    elif fault == 'nested-root':
        nested = c.target / 'builder'
        git(c.target, 'worktree', 'move', c.builder, nested)
        c.builder = c.args['builder'] = nested
    elif fault == 'nonregular':
        c.args['patch'] = c.patch.parent
    else:
        assert 'temporary' in retained(c, TMPDIR=str(c.builder / 'out'))
        return
    reason = {'bad-tree': 'recorded tree mismatch', 'changed-proof': 'builder checkout tip',
              'nested-root': 'overlapping checkouts'}.get(fault, 'external patch file')
    assert reason in retained(c).split('keep:')[-1]


@pytest.mark.parametrize('copy', ['files', 'reftable'], indirect=True)
@pytest.mark.parametrize('ref', ['CHERRY_PICK_HEAD', 'MERGE_AUTOSTASH', 'refs/bisect/bad',
                                 'refs/rewritten/topic', 'refs/worktree/private'])
def test_private_work(copy, ref):
    snapshot(copy)
    (copy.builder / '.gitignore').write_text('out/\nprivate\n')
    saved = git(copy.builder, 'stash', 'create')
    git(copy.builder, 'restore', '.gitignore')
    git(copy.builder, 'update-ref', ref, saved)
    assert ref in retained(copy).split('keep:')[-1]
    assert git(copy.builder, 'rev-parse', ref) == saved


@pytest.mark.parametrize('copy', [b'[x]  \n', b'[x]\n\n', b'[x]\r\n'], indirect=True)
@pytest.mark.parametrize('policy', ['warn', 'fix', 'error', 'error-all', 'nowarn'])
def test_whitespace(copy, policy):
    git(copy.builder, 'config', 'apply.whitespace', policy)
    code, report = run(copy, 'check', '--no-protected-output')
    assert not code and f'packet-tree={copy.tree}' in report, report
    snapshot(copy)
    assert remove(copy)[0] == 0


def test_harness_environment(copy, monkeypatch):
    for key in ('EDITOR', 'PAGER', 'TERMINAL_PROMPT', 'AUTHOR_NAME', 'AUTHOR_EMAIL'):
        monkeypatch.setenv('GIT_' + key, '0')
    assert_exact(copy)


@pytest.mark.parametrize('registered', [True, False])
@pytest.mark.parametrize('left', ['intact', 'partial', 'removed'])
def test_failed_removal(copy, monkeypatch, registered, left):
    snapshot(copy)
    intercept(copy, monkeypatch, f'''
if [ "$1 ${{2-}}" = "worktree remove" ]; then
    mv "$3" ../saved
    if [ "{registered}" = False ]; then "$REAL" worktree prune --expire now; fi
    if [ "{left}" != removed ]; then mv ../saved "$3"; fi
    if [ "{left}" = partial ]; then mv "$3/step plan" ../lost; fi
    exit 1
fi''')
    code, report = remove(copy)
    status = 'present' if registered else 'absent'
    assert code and f'worktree={left} registration={status}' in report, report
    assert 'branch=not-deleted' in report and copy.admin.exists() == registered
    assert git(copy.target, 'rev-parse', 'build') == copy.args['snapshot']


@pytest.mark.parametrize('copy', ['relative'], indirect=True)
def test_relative(copy):
    if Path((copy.admin / 'gitdir').read_text().strip()).is_absolute():
        pytest.skip('Git lacks relative worktree paths')
    assert_exact(copy)


@pytest.mark.parametrize('setting', ['splitIndex', 'fsmonitor', 'sparseCheckout'])
def test_local_config(copy, setting):
    marker = copy.patch.with_name('monitor-called')
    value = 'true' if setting == 'splitIndex' else 'false'
    if setting == 'fsmonitor':
        hook = copy.patch.with_name('monitor')
        hook.write_text(f'#!/bin/sh\ntouch "{marker}"\n')
        hook.chmod(0o755)
        value = str(hook)
    git(copy.builder, 'config', 'core.' + setting, value)
    code, report = run(copy, 'check', '--no-protected-output')
    assert not list(copy.admin.glob('sharedindex.*')) and not marker.exists()
    assert code == 0, report


def test_old_git(copy, monkeypatch):
    intercept(copy, monkeypatch, '''
if [ "$1" = --version ]; then echo 'git version 2.38.1'; exit; fi
if [ "$1" = symbolic-ref ]; then echo 'usage: symbolic-ref' >&2; exit 129; fi''')
    assert retained(copy).splitlines()[-1] == 'keep: Git 2.39 or newer required'


@pytest.mark.parametrize('copy', ['files', 'reftable'], indirect=True)
@pytest.mark.parametrize('state', ['MERGE_RR', 'AUTO_MERGE', 'REBASE_HEAD', 'work-index-closeout-cache'])
def test_finished(copy, state):
    c, b = copy, copy.builder
    if state == 'work-index-closeout-cache':
        Path(git(b, 'rev-parse', '--git-path', state)).write_text('cached proof\n')
    elif state == 'MERGE_RR':
        git(b, 'config', 'rerere.enabled', 'true')
        assert run(c, 'check', '--no-protected-output')[0] == 0
        snapshot(c)
        assert (c.admin / state).read_bytes() == b''
        code, report = remove(c)
        assert not code and 'branch=deleted' in report, report
        return
    else:
        git(b, 'reset', '--hard', c.args['landed'])
        (b / 'step plan').write_text('conflict\n')
        if state == 'AUTO_MERGE':
            git(b, 'stash', 'push')
            git(b, 'reset', '--hard', c.args['base'])
            with pytest.raises(subprocess.CalledProcessError):
                git(b, 'stash', 'pop')
        else:
            git(b, 'commit', '-am', 'conflicting change')
            with pytest.raises(subprocess.CalledProcessError):
                git(b, 'rebase', '--onto', c.args['base'], c.args['landed'])
            git(b, 'checkout', '--ours', 'step plan')
            git(b, 'add', 'step plan')
            git(b, '-c', 'core.editor=true', 'rebase', '--continue')
        # Resolve to exactly the reviewed bytes without clearing leftover refs.
        git(b, 'read-tree', '--reset', '-u', c.tree)
        git(b, 'read-tree', c.args['base'])
        assert git(b, 'rev-parse', '--verify', state)
    assert_exact(c)


def test_finished_fsmonitor(copy):
    b = copy.builder
    daemon = subprocess.run(['git', '-C', b, 'fsmonitor--daemon', 'status'], capture_output=True)
    if b'not supported' in daemon.stderr.lower():
        pytest.skip('Git lacks a built-in filesystem monitor')
    assert daemon.returncode != 0
    git(b, 'config', 'extensions.worktreeConfig', 'true')
    git(b, 'config', '--worktree', 'core.fsmonitor', 'true')
    try:
        git(b, 'status')
        git(b, 'fsmonitor--daemon', 'status')
        code, report = run(copy, 'check', '--no-protected-output')
        assert not code, report
    finally:
        try:
            git(b, 'config', '--worktree', 'core.fsmonitor', 'false')
        finally:
            git(b, 'fsmonitor--daemon', 'stop')
    assert (copy.admin / 'fsmonitor--daemon').exists()
    snapshot(copy)
    code, report = remove(copy)
    assert not code and 'branch=deleted' in report and not b.exists(), report


@pytest.mark.parametrize('copy', ['files', 'reftable'], indirect=True)
@pytest.mark.parametrize('ref', ['MERGE_AUTOSTASH', 'CHERRY_PICK_HEAD', 'REVERT_HEAD',
                                 'refs/worktree/private', 'FUTURE_HEAD'])
def test_retained_state(copy, ref):
    c, b = copy, copy.builder
    snapshot(c)
    if ref == 'MERGE_AUTOSTASH':
        (b / '.gitignore').write_text('out/\nprivate\n')
        git(b, 'merge', '--squash', '--autostash', 'main')
    elif ref == 'REVERT_HEAD':
        git(b, 'revert', '--no-commit', c.args['landed'])
        git(b, 'read-tree', '--reset', '-u', 'HEAD')
    elif ref == 'CHERRY_PICK_HEAD':
        empty = git(b, 'commit-tree', 'HEAD^{tree}', '-p', 'HEAD', '-m', 'empty')
        with pytest.raises(subprocess.CalledProcessError):
            git(b, 'cherry-pick', '--no-edit', empty)
    else:
        git(b, 'update-ref', ref, 'HEAD')
    saved = git(b, 'rev-parse', '--verify', ref)
    report = retained(c)
    assert ref in report, report
    if ref == 'FUTURE_HEAD':
        assert 'unknown Git state: FUTURE_HEAD' in report
    assert git(b, 'rev-parse', '--verify', ref) == saved


@pytest.mark.parametrize('copy', ['files', 'reftable'], indirect=True)
@pytest.mark.parametrize('ref', ['AUTO_MERGE', 'REBASE_HEAD'])
def test_wrong_leftover_type(copy, ref):
    snapshot(copy)
    git(copy.builder, 'update-ref', ref, 'HEAD' if ref == 'AUTO_MERGE' else 'HEAD^{tree}')
    assert ref in retained(copy)


@pytest.mark.parametrize('terminal', [False, True])
def test_unsaved_edit(copy, terminal):
    plan = copy.builder / 'step plan'
    reviewed = plan.read_bytes()
    plan.write_text('draft\n')
    editor = '''sh -c 'sed "s/^-\\[ \\]/-missing/" "$1" > "$1.tmp" && mv "$1.tmp" "$1"' edit'''
    result = subprocess.run(['git', '-C', copy.builder, 'add', '-e'],
                            env={**os.environ, 'GIT_EDITOR': editor}, capture_output=True)
    patch = copy.admin / 'ADD_EDIT.patch'
    saved = patch.read_bytes()
    assert result.returncode and b'-missing' in saved and b'+draft' in saved
    plan.write_bytes(reviewed)
    if terminal:
        snapshot(copy)
    assert patch.name in retained(copy)
    assert patch.read_bytes() == saved


def test_private_folder(copy):
    # test_finished, test_retained_state and test_wrong_leftover_type exercise
    # real operation leftovers (MERGE_RR, REBASE_HEAD, AUTO_MERGE) and refs;
    # test_private_work covers refs/bisect, refs/rewritten and refs/worktree.
    # test_exact uses a real reftable store on Git versions that support it.
    snapshot(copy)
    keep = (
        'MERGE_HEAD', 'MERGE_MODE', 'MERGE_MSG', 'SQUASH_MSG', 'CHERRY_PICK_HEAD',
        'REVERT_HEAD', 'BISECT_START', 'NOTES_MERGE_WORKTREE', 'rebase-merge',
        'rebase-apply', 'sequencer', 'MERGE_AUTOSTASH', '_SAVED', '-SAVED',
        'index.lock', 'next-index-123.lock', 'MERGE_RR', 'ADD_EDIT.patch',
        'CHECKOUT_AUTOSTASH_HEAD', 'EDIT_DESCRIPTION', 'REPLACE_EDITOBJ',
        'TAG_EDITMSG', 'NOTES_EDITMSG', 'GITGUI_MSG', 'GITGUI_BCK', 'GITGUI_EDITMSG',
        'PREPARE_COMMIT_MSG', 'Git_123', 'FUTURE.state', 'addp-hunk-edit.diff',
        'history-split.index', 'index.stash.123', 'rebased-patches', 'ref_migration.tmp',
        'fast_import_crash_123', '.gitsendemail.tmp', 'modules', 'locked',
    )
    for name in keep:
        entry = copy.admin / name
        entry.write_text('saved work\n')
        report = retained(copy)
        assert name in report.split('keep:')[-1], report
        assert entry.read_text() == 'saved work\n'
        entry.unlink()

    release = (
        'COMMIT_EDITMSG', 'HEAD', 'ORIG_HEAD', 'FETCH_HEAD', 'index', 'sharedindex.abc',
        'sharedindex_abc', 'gitdir', 'commondir', 'logs', 'refs',
        'config.worktree', 'info', 'fsmonitor--daemon', 'fsmonitor--daemon.ipc',
        'gc.log', 'subtree-cache', 'gitweb', 'pid', 'mime.types', 'gitk.cache',
        '.gitk-tmp.123', 'archimport', 'cvs-authors', 'cvs-revisions', 'gitcvs.tmp',
        'work-index-closeout-cache',
    )
    for name in release:
        entry = copy.admin / name
        if not entry.exists():
            entry.touch()
    code, report = remove(copy)
    assert not code and 'branch=deleted' in report and not copy.builder.exists(), report


# Batch mode. Every copy holds the same landed change, so one patch proves each builder.

# Runs the installed command with only the clock and the pressure file replaced.
# The real constants stay out of reach of options and environment variables.
PACED = """
import importlib.util, os, pathlib, sys, time
spec = importlib.util.spec_from_file_location('installed', sys.argv[1])
command = importlib.util.module_from_spec(spec)
spec.loader.exec_module(command)
pressure = command.PRESSURE = pathlib.Path(sys.argv[2])
hook, naps = compile(sys.argv[3], 'hook', 'exec'), 0
def sleep(seconds):
    global naps
    naps += 1
    print(f'slept={seconds}')  # unflushed: a kill here shows what the command itself flushed
    exec(hook)
time.sleep = sleep
sys.argv[1:] = sys.argv[4:]
command.main()
"""


def level(value):
    return (f'some avg10=99.00 avg60=99.00 avg300=99.00 total=1\n'
            f'full avg10={value} avg60=99.00 avg300=99.00 total=1\n')


@pytest.fixture
def drain(copy):
    copy.root = copy.patch.with_name('drain run')
    copy.pressure = copy.patch.with_name('pressure')
    copy.pressure.write_text(level('0.00'))
    return copy


def builder(c, name):
    """A live builder that holds the landed change, and its attested row."""
    path = c.root / name
    branch = 'b' + hashlib.sha256(os.fsencode(name)).hexdigest()[:8]
    git(c.target, 'worktree', 'add', '-b', branch, path, c.args['base'])
    (path / 'old').unlink()
    (path / 'step plan').write_bytes(b'[x]\n')
    (path / 'new binary').write_bytes(b'\0\xff')
    (path / 'out').mkdir()
    (path / 'out/exe').touch()
    return dict(run='run-1', path=str(path), role='builder', branch=branch, tip=c.args['base'],
                landed=c.args['landed'], terminal=True, base=c.args['base'], patch=str(c.patch),
                sha256=c.args['sha256'], protect=[], uninterrupted=True)


def recorded(c, name):
    """A builder snapshotted by hand, as an older driver did, and its full record."""
    row = builder(c, name)
    del row['uninterrupted']
    git(row['path'], 'add', '-A')
    git(row['path'], 'commit', '-m', 'snapshot')
    return dict(row, tip=git(row['path'], 'rev-parse', 'HEAD'), builder_tree=c.tree, packet_tree=c.tree)


def clean(c, name):
    """A committed copy that is no builder, at a commit the target already has."""
    path, branch = c.root / name, 'c' + hashlib.sha256(os.fsencode(name)).hexdigest()[:8]
    git(c.target, 'worktree', 'add', '-b', branch, path, c.args['landed'])
    return dict(run='run-1', path=str(path), role='clean', branch=branch, tip=c.args['landed'],
                landed=c.args['landed'], terminal=True, owned=True)


def paced(c, *args, hook='', stdin=b'', **env):
    result = subprocess.run([sys.executable, '-c', PACED, c.script, c.pressure, hook, *args],
                            input=stdin, cwd=c.patch.parent, env={**os.environ, **env}, capture_output=True)
    return result.returncode, result.stdout.decode('ascii'), result.stderr.decode()


def scope(c, **changed):
    given = {'--target': c.target, '--target-branch': 'main', '--drain-root': c.root,
             '--run-id': 'run-1', **{'--' + key.replace('_', '-'): value for key, value in changed.items()}}
    return [part for option, value in given.items() if value is not None for part in (option, value)]


def batch(c, rows, *options, hook='', changed={}, **env):
    stdin = rows if isinstance(rows, bytes) else json.dumps(rows).encode()
    return paced(c, 'batch', *scope(c, **changed), *options, hook=hook, stdin=stdin, **env)


def preview(c, rows, *options, **given):
    code, out, err = batch(c, rows, *options, **given)
    assert code == 0, out + err
    return out, next(line.removeprefix('digest=') for line in out.splitlines()
                     if line.startswith('digest='))


def records(out):
    return [json.loads(line.removeprefix('record=')) for line in out.splitlines()
            if line.startswith('record=')]


def everything(c):
    """All bytes, indexes, registrations, refs and leftover scratch that a run could change."""
    indexes = {p: p.read_bytes() for p in (c.target / '.git').glob('**/index')}
    return (files(c.target), files(c.root), indexes, git(c.target, 'worktree', 'list', '--porcelain', '-z'),
            git(c.target, 'for-each-ref', '--format=%(refname) %(objectname) %(symref)'),
            {p.name for p in c.patch.parent.iterdir()} - {'git', 'calls', 'count'})


def steps(out, *names):
    """The result lines of interest, in order."""
    return [line for line in out.splitlines() if line.startswith(names)]


def branches(c):
    return set(git(c.target, 'branch', '--format=%(refname:short)').split('\n'))


def test_batch_snapshots_then_removes_a_proved_list(drain):
    c = drain
    first, second, mismatch, unrecorded = (builder(c, n) for n in ('one', 'two', 'three', 'four'))
    (c.root / 'three/step plan').write_text('unlanded work\n')
    git(c.root / 'four', 'add', '-A')
    git(c.root / 'four', 'commit', '-m', 'snapshot nobody recorded')
    unrecorded['tip'] = git(c.root / 'four', 'rev-parse', 'HEAD')
    del unrecorded['uninterrupted']
    rows = [first, mismatch, second, unrecorded]
    kept = files(c.root / 'three'), files(c.root / 'four')

    out, listed = preview(c, rows)
    assert out.count('action=snapshot') == 2 and out.count('action=keep') == 2, out
    code, out, err = batch(c, rows, '--take-snapshots', listed)
    assert code == 0, out + err
    made = records(out)
    assert [r['path'] for r in made] == [first['path'], second['path']]
    for row in made:
        path = Path(row['path'])
        assert git(path, 'log', '-1', '--format=%H %P %T') == (
            f"{row['tip']} {c.args['base']} {c.tree}")
        assert c.args['landed'] in git(path, 'log', '-1', '--format=%B')
        assert not git(path, 'status', '--porcelain')
        assert row['builder_tree'] == row['packet_tree'] == c.tree and row['ignored'] == 1

    rows = [made[0], mismatch, made[1], unrecorded]  # the driver recorded and resupplied them
    assert batch(c, rows, '--remove', listed)[0] == 1
    assert (c.root / 'one').exists() and (c.root / 'two').exists()
    out, listed = preview(c, rows)
    assert out.count('action=remove') == 2 and out.count('action=keep') == 2, out
    code, out, err = batch(c, rows, '--remove', listed)
    assert code == 0, out + err
    assert out.count('worktree=removed') == out.count('branch=deleted') == 2
    assert not (c.root / 'one').exists() and not (c.root / 'two').exists()
    assert branches(c) == {'main', 'build', mismatch['branch'], unrecorded['branch']}
    assert (files(c.root / 'three'), files(c.root / 'four')) == kept


def test_batch_refuses_bad_input_whole(drain):
    c = drain
    good, row, tidy = recorded(c, 'good'), recorded(c, 'row'), clean(c, 'tidy')
    (c.root / 'alias').symlink_to(c.root / 'tidy')
    kept = dict(run='run-1', path=tidy['path'], keep='live')
    def without(source, *keys):
        return {k: v for k, v in source.items() if k not in keys}
    cases = [(without(tidy, key), 'role must be' if key == 'role' else 'missing or unexpected')
             for key in ('path', 'role', 'branch', 'tip', 'landed', 'terminal', 'run')]
    cases += [
        (without(kept, 'run'), 'missing or unexpected'),
        (dict(tidy, keep='live'), 'missing or unexpected'),
        (dict(tidy, surprise=1), 'missing or unexpected'),
        (dict(tidy, base=row['base']), 'missing or unexpected'),  # a builder passed off as clean
        (dict(kept, keep=''), 'bad value for keep'),
        (dict(tidy, role='planner'), 'role must be'),
        (dict(tidy, terminal='yes'), 'bad value for terminal'),
        (dict(tidy, owned=1), 'bad value for owned'),
        (dict(row, protect='out'), 'bad value for protect'),
        (dict(row, protect=[1]), 'bad value for protect'),
        (dict(row, ignored=True), 'bad value for ignored'),
        (dict(row, patch='reviewed diff'), 'patch path not absolute'),
        (dict(row, uninterrupted=True), 'contradicts uninterrupted'),
        (dict(tidy, run='run-2'), 'belongs to another run'),
        (dict(kept, run='run-2'), 'belongs to another run'),
        (dict(tidy, path='drain run/tidy'), 'path not absolute'),
        (dict(tidy, path=str(c.root / 'row/../tidy')), 'aliased'),
        (dict(tidy, path=str(c.root / 'alias')), 'aliased'),
        (dict(kept, path=good['path']), 'two rows for one path'),
        (dict(tidy, branch=good['branch']), 'two rows for one branch'),
        (dict(kept, path=good['path'] + '/out'), 'overlapping'),
        (dict(kept, path=str(c.root)), 'overlapping'),
        (dict(kept, path=str(c.target)), 'overlapping'),
        (dict(kept, path=str(c.target / 'inside')), 'overlapping'),
        (dict(kept, path=str(c.target.parent)), 'overlapping'),
        ('not a row', 'expected a list of rows'),
    ]
    for key in ('tip', 'landed', 'base', 'builder_tree', 'packet_tree'):
        cases += [(dict(row, **{key: value}), 'expected full ID for ' + key) for value in (row[key][:12], 'HEAD')]
    raw = [(b'', 'Expecting value'), (b'{}', 'expected a list'), (b'[', 'Expecting value'), (b'\xff', 'decode'),
           (json.dumps([good])[:-2].encode() + b', "run": "run-1"}]', 'duplicate field')]
    before = everything(c)
    for rows, reason in [([good, bad], reason) for bad, reason in cases] + raw:
        code, out, err = batch(c, rows, '--remove', '0' * 64)
        assert code == 1 and err.startswith('batch stopped: ') and reason in err, (rows, err)
        assert 'copy=' not in out  # refused before the first copy is looked at
    assert everything(c) == before


def test_batch_options(drain):
    c = drain
    row = recorded(c, 'one')
    _, listed = preview(c, [row])
    before = everything(c)
    stdin = json.dumps([row]).encode()
    for changed in ('target', 'target_branch', 'drain_root', 'run_id'):
        assert batch(c, [row], '--remove', listed, changed={changed: None})[0] == 2
    for options in (('--remove', listed, '--take-snapshots', listed), ('--project', '--take-snapshots', listed),
                    ('--remove', listed, '--run-id', 'run-1'), ('--rem', listed), ('--remove',)):
        assert batch(c, [row], *options)[0] == 2, options
    other = c.patch.with_name('alias')
    for key, place in (('target', c.target), ('drain_root', c.root)):
        other.symlink_to(place)
        code, _, err = batch(c, [row], '--remove', listed, changed={key: other})
        assert code == 1 and 'aliased' in err
        other.unlink()
    for changed in (dict(target_branch='build'), dict(target=c.target / 'absent'), dict(run_id='')):
        assert batch(c, [row], '--remove', listed, changed=changed)[0] == 1
    for name in ('GIT_DIR', 'GIT_INDEX_FILE', 'GIT_NAMESPACE', 'GIT_CONFIG_GLOBAL'):
        code, _, err = batch(c, [row], '--remove', listed, **{name: str(c.target / '.git')})
        assert code == 1 and 'unset Git override ' + name in err
    assert everything(c) == before
    help_text = paced(c, 'batch', '--help')[1]
    assert 'It does not authorize anything' in help_text and 'are your word' in help_text
    assert paced(c, 'batch', *scope(c), '--remove', listed, stdin=stdin)[0] == 0  # the list itself was good
    assert not (c.root / 'one').exists()


def test_single_copy_contract(copy):
    """Exit codes, streams and option spelling that the batch mode shares code with."""
    def single(mode, *options):
        args = [v for k, value in copy.args.items() for v in ('--' + k.replace('_', '-'), value)]
        done = subprocess.run([sys.executable, copy.script, mode, *args, *options], capture_output=True, text=True)
        return done.returncode, done.stdout, done.stderr
    assert single('check', '--no-protected')[0] == 2  # no abbreviations
    code, out, err = single('check', '--no-protected-output')
    facts = (f"builder={copy.builder} branch=build\nbase={copy.args['base']} landed={copy.args['landed']} "
             f"sha256={copy.args['sha256']}\nbuilder-tree={copy.tree} packet-tree={copy.tree} ignored=3\n")
    assert (code, out, err) == (0, facts, '')
    snapshot(copy)
    (copy.builder / 'notes').touch()
    code, out, err = single('remove', '--terminal-recorded', '--no-protected-output')
    assert code == 1 and err == 'keep: tree mismatch\n' and out.endswith('worktree=not-attempted\nbranch=not-deleted\n')
    (copy.builder / 'notes').unlink()
    code, out, err = single('remove', '--terminal-recorded', '--no-protected-output')
    assert (code, out, err) == (0, facts + f"snapshot={copy.args['snapshot']}\nworktree=removed\nbranch=deleted\n", '')


def test_batch_counts_copies_nobody_listed(drain):
    c = drain
    row, other = clean(c, 'mine'), clean(c, 'other-run-secret')
    near = clean(c, '../drain run-other/near-secret')
    before = everything(c)
    out, _ = preview(c, [row])
    assert 'unlisted=1\n' in out and 'secret' not in out and everything(c) == before
    assert 'builder copy' not in out  # registered, but outside the drain root
    near['path'] = str(c.patch.with_name('drain run-other') / 'near-secret')
    out, listed = preview(c, [row, near])
    assert 'outside the drain root' in out
    assert batch(c, [row, near], '--remove', listed)[0] == 0
    assert branches(c) == {'main', 'build', other['branch'], near['branch']}
    assert Path(near['path']).exists() and Path(other['path']).exists()


@pytest.mark.parametrize('rows', [[], [dict(keep='live'), dict(keep='user copy\nbranch=deleted')]])
def test_batch_with_nothing_eligible(drain, rows):
    c = drain
    for n, row in enumerate(rows):
        row.update(run='run-1', path=clean(c, f'copy{n}')['path'])
    before = everything(c)
    out, listed = preview(c, rows)
    assert all(json.dumps(row['keep']) in out for row in rows) and '\nbranch=deleted' not in out
    assert batch(c, rows, '--remove', listed)[0] == 0
    code, _, err = batch(c, rows, '--take-snapshots', listed)
    assert code == 1 and 'wrong action for phase removal' in err
    assert everything(c) == before


def test_batch_project_scope(drain):
    c = drain
    old, tidy, live = dict(recorded(c, 'old'), run='run-0'), clean(c, 'tidy'), dict(builder(c, 'live'), run='run-0')
    clean(c, 'nobody listed')
    rows = [old, tidy, live]
    assert 'belongs to another run' in batch(c, rows)[2]
    out, listed = preview(c, rows, '--project')
    assert json.dumps(str(c.root / 'nobody listed')) in out and 'no row supplied' in out
    assert 'builder without a full release record' in out and 'phase=removal' in out
    assert batch(c, [tidy], '--remove', listed)[0] == 1
    code, out, err = batch(c, rows, '--project', '--remove', listed)
    assert code == 0, out + err
    assert {p.name for p in c.root.iterdir()} == {'live', 'nobody listed'}


def test_batch_odd_names(drain):
    c = drain
    names = ['a b "quoted"', 'line\nbranch=deleted', '--force', 'tail\n']
    if sys.platform.startswith('linux'):
        names.append(os.fsdecode(b'not utf-8 \xff'))
    rows = [clean(c, name) for name in names]
    out, listed = preview(c, rows)
    code, out, err = batch(c, rows, '--remove', listed)
    assert code == 0, out + err
    assert out.splitlines().count('branch=deleted') == len(rows)
    assert not list(c.root.iterdir()) and branches(c) == {'main', 'build'}


def test_batch_splits_git_output_at_newlines_only(drain):
    """Names may hold characters that Python, but not Git, counts as the end of a line."""
    c = drain
    row, done = clean(c, 'tidy'), recorded(c, 'done')
    lookalikes = {row['branch'] + end + 'x' for end in '\u2028\u2029\x85'}
    for name in lookalikes:
        git(c.target, 'branch', name)
    private = 'refs/worktree/a\u2028b'
    git(row['path'], 'update-ref', private, 'HEAD')
    assert_kept(c, row, json.dumps('private worktree ref: ' + private))
    git(row['path'], 'update-ref', '-d', private)
    # A snapshot without a parent, whose author's name reads like one.
    forged = git(c.target, '-c', f"author.name=x\u2028parent {c.args['base']}\u2028y",
                 'commit-tree', c.tree, '-m', 'snapshot')
    git(done['path'], 'update-ref', 'HEAD', forged)
    assert_kept(c, dict(done, tip=forged), 'snapshot parent mismatch')
    _, listed = preview(c, [row])
    code, out, err = batch(c, [row], '--remove', listed)
    assert code == 0, out + err
    assert branches(c) == {'main', 'build', done['branch']} | lookalikes


def test_batch_reports_partial_pairs(drain):
    c = drain
    gone, folder_lost, registration_lost = (recorded(c, n) for n in ('gone', 'folder', 'registration'))
    git(c.target, 'worktree', 'remove', gone['path'])
    shutil.rmtree(folder_lost['path'])
    git(registration_lost['path'], 'switch', '--detach')  # its private folder goes away below
    shutil.rmtree(git(registration_lost['path'], 'rev-parse', '--git-dir'))
    rows = [gone, folder_lost, registration_lost]
    before = everything(c)
    out, listed = preview(c, rows)
    for row, left in zip(rows, ('path=absent registration=absent', 'path=absent registration=present',
                                'path=present registration=absent')):
        assert f"{left} branch-tip={row['tip']}" in out
    assert out.count('action=keep') == 3
    assert batch(c, rows, '--remove', listed)[0] == 0
    assert everything(c) == before


@pytest.mark.parametrize('fault', ['cut', 'failed', 'unreadable'])
def test_batch_incomplete_inventory(drain, monkeypatch, fault):
    c = drain
    rows = [clean(c, 'one')]
    clean(c, 'two')
    _, listed = preview(c, rows)
    if fault == 'unreadable':
        # Git drops such a checkout from its list without a word.
        Path(git(c.root / 'two', 'rev-parse', '--git-dir'), 'gitdir').unlink()
    else:
        action = {'cut': '"$REAL" "$@" | head -c 90', 'failed': 'exit 3'}[fault]
        intercept(c, monkeypatch, f'if [ "$1 ${{2-}}" = "worktree list" ]; then {action}; exit; fi')
    before = everything(c)
    code, out, err = batch(c, rows, '--remove', listed)
    reason = 'git worktree: 3' if fault == 'failed' else 'incomplete checkout list'
    assert code == 1 and reason in err and everything(c) == before


def assert_kept(c, row, reason):
    before = everything(c)
    out, listed = preview(c, [row])
    assert 'action=keep' in out and reason in out and 'phase=removal' in out, (reason, out)
    assert batch(c, [row], '--remove', listed)[0] == 0
    assert everything(c) == before


def test_batch_keeps_unproved_builders(drain):
    c = drain
    live, done = builder(c, 'live'), recorded(c, 'done')
    for row in (live, done):
        assert_kept(c, dict(row, terminal=False), 'not terminal')
        for key in {'base', 'patch', 'sha256', 'protect', 'builder_tree', 'packet_tree'} & row.keys():
            assert_kept(c, {k: v for k, v in row.items() if k != key}, 'missing proof: ' + key)
        assert_kept(c, dict(row, sha256='0' * 64), 'patch hash mismatch')
        assert_kept(c, dict(row, protect=['out/exe']), 'protected ignored output')
        inside = Path(row['path'], 'out/packet')
        inside.write_bytes(c.patch.read_bytes())
        assert_kept(c, dict(row, patch=str(inside)), 'external patch')
        inside.unlink()
        assert_kept(c, dict(row, branch='build'), 'checkout')
    assert_kept(c, dict(live, uninterrupted=False), 'without a full release record')
    assert_kept(c, {k: v for k, v in live.items() if k != 'uninterrupted'}, 'without a full release record')
    assert_kept(c, dict(done, packet_tree=c.args['base']), 'recorded tree mismatch')
    twin = git(c.target, 'commit-tree', c.args['base'] + '^{tree}', '-m', 'same files as the base')
    assert_kept(c, dict(done, base=twin), 'snapshot parent mismatch')
    # Even a builder whose commit is on the target needs its own proof.
    git(c.target, 'merge', '-s', 'ours', '-m', 'keep history', done['branch'])
    assert_kept(c, dict(done, sha256='0' * 64), 'patch hash mismatch')
    notes = Path(done['path'], 'notes')
    notes.touch()
    assert_kept(c, done, 'tree mismatch')
    notes.unlink()
    out, _ = preview(c, [dict(done, ignored=999)])  # the count is diagnostic
    assert 'action=remove' in out


def test_batch_clean_copy_proof(drain, monkeypatch):
    c = drain
    row = clean(c, 'tidy')
    path, admin = Path(row['path']), Path(git(row['path'], 'rev-parse', '--git-dir'))
    unrelated = git(c.target, 'commit-tree', c.tree, '-m', 'unrelated')
    assert_kept(c, dict(row, owned=False), 'no recorded ownership')
    assert_kept(c, {k: v for k, v in row.items() if k != 'owned'}, 'no recorded ownership')
    assert_kept(c, dict(row, terminal=False), 'not terminal')
    assert_kept(c, dict(row, landed=unrelated), 'landing not an ancestor')
    assert_kept(c, dict(row, tip=c.args['base']), 'tip differs')
    for name in ('notes', 'out/ignored'):
        (path / name).parent.mkdir(exist_ok=True)
        (path / name).touch()
        assert_kept(c, row, 'untracked or ignored')
        (path / name).unlink()
    (path / 'step plan').write_text('edit\n')
    assert_kept(c, row, 'dirty')
    git(path, 'add', '-A')
    assert_kept(c, row, 'staged')
    git(path, 'reset', '--hard')
    for marker, reason in (('MERGE_HEAD', 'unfinished operation'), ('index.lock', 'Git lock'),
                           ('locked', 'locked'), ('FUTURE_STATE', 'unknown Git state')):
        (admin / marker).write_text(row['tip'] + '\n')
        assert_kept(c, row, reason)
        (admin / marker).unlink()
    git(path, 'update-ref', 'refs/worktree/private', 'HEAD')
    assert_kept(c, row, 'private worktree ref')
    git(path, 'update-ref', '-d', 'refs/worktree/private')
    pending = c.target / '.git/rebase-merge'
    pending.mkdir()
    (pending / 'head-name').write_text('refs/heads/' + row['branch'])
    assert_kept(c, row, 'branch reserved')
    shutil.rmtree(pending)
    git(path, 'update-index', '--skip-worktree', 'step plan')
    assert_kept(c, row, 'unsupported index flags')
    git(path, 'update-index', '--no-skip-worktree', 'step plan')

    def commit(name):
        (path / name).write_text(name)
        git(path, 'add', '-A')
        git(path, 'commit', '-m', name)
        return git(path, 'rev-parse', 'HEAD')
    picked = commit('picked')
    assert_kept(c, dict(row, tip=picked), 'not proved on target')
    git(c.target, 'cherry-pick', picked)
    out, _ = preview(c, [dict(row, tip=picked)])
    assert 'action=remove' in out and 'proof="every commit patch-equivalent on target"' in out
    intercept(c, monkeypatch, 'if [ "$1" = cherry ]; then exit 3; fi')
    assert_kept(c, dict(row, tip=picked), 'git cherry: 3')
    c.patch.with_name('git').write_text('#!/bin/sh\nexec "$REAL" "$@"\n')
    # Git leaves a merge out of this proof, alone (empty output) or beside a landed commit.
    for start in (c.args['landed'], picked):
        git(path, 'reset', '--hard', start)
        git(path, 'merge', '--no-ff', '-s', 'ours', '-m', 'merge', 'main')
        assert_kept(c, dict(row, tip=git(path, 'rev-parse', 'HEAD')), 'not proved on target')
    git(path, 'reset', '--hard', picked)
    half = commit('unlanded')
    assert_kept(c, dict(row, tip=half), 'not proved on target')


def test_batch_removes_both_kinds_of_clean_copy(drain):
    c = drain
    first, second = clean(c, 'ancestor'), clean(c, 'picked')
    (c.root / 'picked/extra').write_text('extra\n')
    git(c.root / 'picked', 'add', '-A')
    git(c.root / 'picked', 'commit', '-m', 'extra')
    second['tip'] = git(c.root / 'picked', 'rev-parse', 'HEAD')
    git(c.target, 'cherry-pick', second['tip'])
    _, listed = preview(c, [first, second])
    code, out, err = batch(c, [first, second], '--remove', listed)
    assert code == 0, out + err
    assert out.count('path=absent registration=absent branch-tip=absent') == 2
    assert not list(c.root.iterdir()) and branches(c) == {'main', 'build'}


def test_batch_digest_names_one_exact_list(drain):
    c = drain
    rows = [recorded(c, 'one'), clean(c, 'two')]
    live = builder(c, 'three')
    _, pending = preview(c, [*rows, live])
    before = everything(c)
    code, _, err = batch(c, [*rows, live], '--remove', pending)
    assert code == 1 and 'wrong action for phase snapshot' in err
    out, listed = preview(c, rows)
    assert 'The digest names this list. It authorizes nothing.' in out
    assert preview(c, rows)[1] == listed != pending
    code, _, err = batch(c, rows, '--take-snapshots', listed)
    assert code == 1 and 'wrong action for phase removal' in err

    def refused(rows=rows, *options, **given):
        now = everything(c)
        code, out, err = batch(c, rows, '--remove', listed, *options, **given)
        assert code == 1 and 'stale digest' in err, out + err
        assert everything(c) == now
    refused(rows[::-1])
    refused(rows[:1])
    refused([dict(rows[0], ignored=7), rows[1]])
    refused(rows, '--project')
    refused(rows, changed=dict(drain_root=c.root.parent))
    (c.root / 'two/notes').touch()
    refused()
    (c.root / 'two/notes').unlink()
    git(c.target, 'tag', 'other-work')
    refused()
    git(c.target, 'tag', '-d', 'other-work')
    git(c.target, 'worktree', 'lock', c.builder)
    refused()
    git(c.target, 'worktree', 'unlock', c.builder)
    assert everything(c) == before and preview(c, rows)[1] == listed
    # A competing single-copy command, then a target that moved on.
    args = {k.replace('_', '-'): v for k, v in rows[0].items() if k not in ('run', 'path', 'role', 'terminal', 'protect')}
    args.update({'builder': rows[0]['path'], 'snapshot': args.pop('tip'), 'target': c.target, 'target-branch': 'main'})
    code, out, err = paced(c, 'remove', '--terminal-recorded', '--no-protected-output',
                           *[v for key, value in args.items() for v in ('--' + key, value)])
    assert code == 0, out + err
    refused()
    _, listed = preview(c, rows)
    git(c.target, 'commit', '--allow-empty', '-m', 'another landing')
    refused()
    assert Path(rows[1]['path']).exists()


NTH = 'echo x >> "$COUNT"; n=$(wc -l < "$COUNT"); n=$((n))'


def test_batch_snapshot_survives_hooks(drain):
    c = drain
    row = builder(c, 'one')
    hooks = c.target / '.git/hooks'
    hooks.mkdir(exist_ok=True)
    for name, body in (('pre-commit', 'exit 1'), ('prepare-commit-msg', 'echo noise >&2'),
                       ('post-commit', 'echo noise >&2')):
        (hooks / name).write_text('#!/bin/sh\n' + body + '\n')
        (hooks / name).chmod(0o755)
    _, listed = preview(c, [row])
    code, out, err = batch(c, [row], '--take-snapshots', listed)
    assert code == 0 and len(records(out)) == 1, out + err


def test_batch_refuses_a_snapshot_git_would_warn_about(drain):
    c = drain
    row = builder(c, 'one')
    git(c.target, 'config', 'core.autocrlf', 'input')
    git(c.target, 'config', 'core.safecrlf', 'warn')
    (c.root / 'one/step plan').write_bytes(b'[x]\r\n')
    assert_kept(c, row, 'LF')


@pytest.mark.parametrize('moment', ['staged', 'committed'])
def test_batch_killed_during_a_snapshot(drain, monkeypatch, moment):
    c = drain
    rows = [builder(c, name) for name in ('one', 'two', 'three')]
    tip, registered = git(c.target, 'rev-parse', 'HEAD'), git(c.target, 'worktree', 'list').count('\n')
    _, listed = preview(c, rows)
    monkeypatch.setenv('COUNT', str(c.patch.with_name('count')))
    commit = '"$REAL" "$@"; ' if moment == 'committed' else ''
    intercept(c, monkeypatch, f"""
if [ "$1" = commit ]; then {NTH}
    if [ $n = 2 ]; then {commit}kill -9 $PPID; exit 1; fi
fi""")
    code, out, _ = batch(c, rows, '--take-snapshots', listed)
    assert code == -9
    made, = records(out)
    assert made['path'] == rows[0]['path'] and git(made['path'], 'rev-parse', 'HEAD') == made['tip']
    assert git(c.target, 'rev-parse', 'HEAD') == tip
    assert git(c.target, 'worktree', 'list').count('\n') == registered
    assert git(rows[2]['path'], 'rev-parse', 'HEAD') == c.args['base']
    assert not git(rows[2]['path'], 'diff', '--cached', '--name-only')
    # On resume the run is no longer uninterrupted, so matching bytes prove nothing.
    resumed = {k: v for k, v in rows[1].items() if k != 'uninterrupted'}
    assert_kept(c, resumed, 'without a full release record')
    assert_kept(c, dict(resumed, tip=git(resumed['path'], 'rev-parse', 'HEAD')), 'without a full release record')
    # A driver that wrongly still says so gets no further.
    assert_kept(c, rows[1], 'staged' if moment == 'staged' else 'tip differs')
    out, listed = preview(c, [made])
    assert 'action=remove' in out


@pytest.mark.parametrize('moment', ['while the first is committed', 'just before staging'])
def test_batch_stops_at_a_copy_that_changed(drain, monkeypatch, moment):
    c = drain
    rows = [builder(c, name) for name in ('one', 'two', 'three')]
    _, listed = preview(c, rows)
    monkeypatch.setenv('COUNT', str(c.patch.with_name('count')))
    if moment == 'just before staging':
        # The last command of a proof. Three proofs list the copies, two handle the first.
        intercept(c, monkeypatch, f"""
case "$*" in "ls-files -z --others"*) {NTH}
    if [ $n = 6 ]; then touch late; "$REAL" add late; rm late; fi;; esac""")
    else:
        intercept(c, monkeypatch, 'if [ "$1" = commit ]; then touch "../two/late"; fi')
    code, out, err = batch(c, rows, '--take-snapshots', listed)
    assert code == 1 and [r['path'] for r in records(out)] == [rows[0]['path']]
    assert ('staged or unresolved' if 'staging' in moment else 'tree mismatch') in err
    remaining = steps(out, 'remaining=')
    assert [json.dumps(row['path']) in line for row, line in zip(rows[1:], remaining)] == [True, True]
    for row in rows[1:]:
        assert git(row['path'], 'rev-parse', 'HEAD') == c.args['base']
        assert 'new binary' not in git(row['path'], 'diff', '--cached', '--name-only')


@pytest.mark.parametrize('fault', ['dirty', 'moved', 'target', 'restored', 'killed'])
def test_batch_interrupted_removal(drain, monkeypatch, fault):
    c = drain
    rows = [clean(c, name) for name in ('one', 'two', 'three')]
    git(c.target, 'branch', 'spare', c.args['base'])
    _, listed = preview(c, rows)
    monkeypatch.setenv('COUNT', str(c.patch.with_name('count')))
    monkeypatch.setenv('CALLS', str(c.patch.with_name('calls')))
    second = f"refs/heads/{rows[1]['branch']}"
    action, when = {
        'dirty': ('touch "$3/late"', 2),
        'moved': (f'"$REAL" "$@"; "$REAL" update-ref {second} {c.args["base"]}; exit 0', 2),
        'target': ('"$REAL" commit -q --allow-empty -m landing', 1),
        'restored': (f'"$REAL" branch {rows[0]["branch"]} {c.args["base"]}', 2),
        'killed': ('"$REAL" "$@"; kill -9 $PPID; exit 1', 2)}[fault]
    if fault == 'restored':  # after the first pair is gone, before the second is rechecked
        intercept(c, monkeypatch, f"""
if [ "$1" = update-ref ]; then "$REAL" "$@"; {action}; exit 0; fi""")
    else:
        intercept(c, monkeypatch, f"""
echo "$*" >> "$CALLS"
if [ "$1 ${{2-}}" = "worktree remove" ]; then {NTH}
    if [ $n = {when} ]; then {action}; fi
fi""")
    code, out, err = batch(c, rows, '--remove', listed)
    assert code == (-9 if fault == 'killed' else 1), out + err
    assert not Path(rows[0]['path']).exists() and Path(rows[2]['path']).exists()
    assert rows[2]['branch'] in branches(c)
    if fault == 'restored':
        assert 'branch still exists' in err and Path(rows[1]['path']).exists()
        return
    assert '--force' not in c.patch.with_name('calls').read_text()
    if fault == 'target':
        assert 'target changed' in err and Path(rows[1]['path']).exists()
        return
    assert rows[0]['branch'] not in branches(c) and 'branch=deleted' in out
    facts = f"tip={rows[1]['tip']} target={git(c.target, 'rev-parse', 'HEAD')} proof="
    # Out before the removal that was interrupted.
    assert facts in out.split('acting=' + json.dumps(rows[1]['path']))[1]
    left = git(c.target, 'rev-parse', second)
    if fault == 'killed':
        assert left == rows[1]['tip'] and not Path(rows[1]['path']).exists()
        assert_kept(c, rows[1], 'path or registration missing')  # nothing deletes the branch alone
        return
    assert [json.loads(line.split(' path=')[0].removeprefix('remaining='))
            for line in steps(out, 'remaining=')] == [row['path'] for row in rows[1:]]
    if fault == 'dirty':
        assert 'worktree=intact registration=present' in out and Path(rows[1]['path'], 'late').exists()
        assert f"path=present registration=present branch-tip={rows[1]['tip']}" in out
    else:
        assert left == c.args['base'] and 'worktree=removed' in out
        assert f"path=absent registration=absent branch-tip={c.args['base']}" in out


@pytest.mark.parametrize('running', [True, False])
def test_batch_stops_a_running_monitor(drain, monkeypatch, running):
    c = drain
    row = clean(c, 'one')
    monkeypatch.setenv('CALLS', str(c.patch.with_name('calls')))
    # Not every Git build has a monitor, so Git's answers stand in: stop fails when none runs.
    intercept(c, monkeypatch, f"""
case "$*" in
    "fsmonitor--daemon status") exit {0 if running else 1};;
    "fsmonitor--daemon stop") echo stop "$PWD" >> "$CALLS"; exit {0 if running else 128};;
    "worktree remove "*) echo remove "$3" >> "$CALLS";;
esac""")
    _, listed = preview(c, [row])
    assert not c.patch.with_name('calls').exists()  # a preview leaves it running
    code, out, err = batch(c, [row], '--remove', listed)
    assert code == 0 and not Path(row['path']).exists(), out + err
    calls = [f"stop {row['path']}"] * running + [f"remove {row['path']}"]
    assert c.patch.with_name('calls').read_text().splitlines() == calls


def idle_priority(c, monkeypatch):
    """A stand-in ionice that logs each call and runs the command."""
    folder = c.patch.with_name('bin')
    folder.mkdir()
    (folder / 'ionice').write_text(f'#!/bin/sh\necho "$*" >> "{folder}/log"\nshift 2\nexec "$@"\n')
    (folder / 'ionice').chmod(0o755)
    monkeypatch.setenv('PATH', str(folder) + os.pathsep + os.environ['PATH'])
    return folder / 'log'


PACE = ('slept=', 'disk-pressure=', 'worktree=', 'branch=deleted')
GONE = ['worktree=removed', 'branch=deleted']


def test_batch_paces_removals(drain, monkeypatch):
    c = drain
    log = idle_priority(c, monkeypatch)
    rows = [clean(c, name) for name in ('one', 'two', 'three')]
    c.pressure.write_text(level('19.99'))
    _, listed = preview(c, rows)
    # One pause before the second copy, then a high spell of two readings before the third.
    hook = f"pressure.write_text({level('20.00')!r} if naps in (2, 3) else {level('3.50')!r})"
    code, out, err = batch(c, rows, '--remove', listed, hook=hook)
    assert code == 0, out + err
    assert steps(out, *PACE) == [
        'disk-pressure=19.99', *GONE,
        'slept=5', 'disk-pressure=3.50', *GONE,
        'slept=5', 'disk-pressure=20.00', 'slept=5', 'disk-pressure=20.00', 'slept=5', 'disk-pressure=3.50', *GONE]
    assert log.read_text().splitlines() == [f"-c 3 git worktree remove {row['path']}" for row in rows]


def test_batch_gives_up_under_lasting_pressure(drain):
    c = drain
    rows = [clean(c, name) for name in ('one', 'two', 'three')]
    _, listed = preview(c, rows)
    code, out, err = batch(c, rows, '--remove', listed, hook=f"pressure.write_text({level('85.00')!r})")
    assert code == 1 and 'disk pressure still 85.00 after 300 s' in err
    lines = steps(out, *PACE)
    assert lines[:3] == ['disk-pressure=0.00', *GONE] and out.count('worktree=removed') == 1
    assert lines.count('slept=5') == 61 and lines.count('disk-pressure=85.00') == 61
    assert len(steps(out, 'remaining=')) == 2
    # The retry asks the same question before its first removal.
    rows = rows[1:]
    before = everything(c)
    _, listed = preview(c, rows)
    code, out, err = batch(c, rows, '--remove', listed)
    assert code == 1 and 'after 300 s' in err and steps(out, 'slept=').count('slept=5') == 60
    assert everything(c) == before


def test_batch_killed_while_waiting(drain):
    c = drain
    rows = [clean(c, name) for name in ('one', 'two')]
    _, listed = preview(c, rows)
    code, out, _ = batch(c, rows, '--remove', listed, hook='os.kill(os.getpid(), 9)')
    assert code == -9 and steps(out, *PACE) == ['disk-pressure=0.00', *GONE, 'slept=5']
    assert 'path=absent registration=absent branch-tip=absent' in out
    assert Path(rows[1]['path']).exists() and rows[1]['branch'] in branches(c)


def test_batch_stops_when_a_removed_copy_comes_back(drain):
    c = drain
    rows = [clean(c, name) for name in ('one', 'two')]
    _, listed = preview(c, rows)
    hook = f"os.system('git -C \"{c.target}\" branch {rows[0]['branch']} {c.args['base']}')"
    code, _, err = batch(c, rows, '--remove', listed, hook=hook)
    assert code == 1 and 'a copy handled earlier in this batch changed' in err
    assert Path(rows[1]['path']).exists() and git(c.target, 'rev-parse', rows[0]['branch']) == c.args['base']


def test_batch_keeps_a_copy_changed_during_the_wait(drain):
    c = drain
    rows = [clean(c, name) for name in ('one', 'two', 'three')]
    _, listed = preview(c, rows)
    notes = Path(rows[1]['path'], 'notes')
    code, out, err = batch(c, rows, '--remove', listed, hook=f'pathlib.Path({str(notes)!r}).touch()')
    assert code == 1 and 'untracked' in err and out.count('worktree=') == 1
    assert notes.exists() and Path(rows[2]['path']).exists() and len(steps(out, 'remaining=')) == 2


def test_batch_stops_when_a_copy_has_another_proof(drain):
    """Fetching the rest of a shallow clone changes how a commit is proved, but no tip."""
    c = drain
    old = git(c.target, 'rev-parse', 'HEAD')
    git(c.target, 'commit', '--allow-empty', '-m', 'same files')
    rows = [clean(c, 'one'), dict(clean(c, 'two'), tip=old, landed=git(c.target, 'rev-parse', 'HEAD'))]
    rows[0].update(tip=rows[1]['landed'], landed=rows[1]['landed'])
    for row in rows:
        git(row['path'], 'reset', '--hard', row['tip'])
    shallow = c.target / '.git/shallow'
    shallow.write_text(f"{old}\n{rows[1]['landed']}\n")
    out, listed = preview(c, rows)
    assert 'proof="ancestor of target"' in out and 'proof="every commit patch-equivalent on target"' in out, out
    code, out, err = batch(c, rows, '--remove', listed, hook=f'pathlib.Path({str(shallow)!r}).unlink()')
    assert code == 1 and 'proof changed since the preview' in err, out + err
    assert not Path(rows[0]['path']).exists() and Path(rows[1]['path']).exists()
    assert rows[1]['branch'] in branches(c)


@pytest.mark.parametrize('content', [None, 'folder', '', 'some avg10=1.00 avg60=1.00\n', level('nan'), level('-1.00'),
                                     level('1.0.0')])
def test_batch_without_a_usable_pressure_file(drain, content):
    c = drain
    rows = [clean(c, name) for name in ('one', 'two', 'three')]
    c.pressure.unlink()
    if content == 'folder':
        c.pressure.mkdir()
    elif content is not None:
        c.pressure.write_text(content)
    only_git = c.patch.with_name('only git')  # and no ionice
    only_git.mkdir()
    (only_git / 'git').symlink_to(shutil.which('git'))
    _, listed = preview(c, rows)
    code, out, err = batch(c, rows, '--remove', listed, PATH=str(only_git))
    assert code == 0, out + err
    assert steps(out, *PACE) == ['disk-pressure=not-checked', *GONE, 'slept=5', *GONE, 'slept=5', *GONE]
    assert out.count('ionice=missing') == 1


def test_only_batch_removals_are_paced(drain, monkeypatch):
    c = drain
    log = idle_priority(c, monkeypatch)
    c.pressure.write_text(level('99.00'))
    rows = [builder(c, name) for name in ('one', 'two')]
    out, listed = preview(c, rows)
    code, taken, err = batch(c, rows, '--take-snapshots', listed)
    assert code == 0, err
    snapshot(c)
    args = [v for k, value in c.args.items() for v in ('--' + k.replace('_', '-'), value)]
    code, single, err = paced(c, 'remove', *args, '--terminal-recorded', '--no-protected-output')
    assert code == 0 and not c.builder.exists(), err
    assert not steps(out + taken + single, 'slept=', 'disk-pressure=') and not log.exists()


FLAWS = ('none', 'none', 'none', 'keep', 'unlisted', 'not terminal', 'foreign', 'edited', 'owned', 'base', 'patch',
         'sha256', 'protect', 'uninterrupted', 'packet_tree')


@settings(max_examples=12, suppress_health_check=[HealthCheck.function_scoped_fixture, HealthCheck.too_slow])
@given(copies=st.lists(st.tuples(st.sampled_from(['live', 'recorded', 'clean']), st.sampled_from(FLAWS)),
                       min_size=1, max_size=4),
       project=st.booleans(), action=st.sampled_from(['--take-snapshots', '--remove']),
       drift=st.sampled_from(['none', 'none', 'none', 'target', 'edit', 'digest']))
@example(copies=[('live', 'none'), ('live', 'edited'), ('recorded', 'none')], project=False,
         action='--take-snapshots', drift='none')
@example(copies=[('clean', 'none'), ('recorded', 'foreign'), ('live', 'none')], project=True,
         action='--remove', drift='none')
@example(copies=[('live', 'none'), ('recorded', 'none')], project=False, action='--remove', drift='none')
@example(copies=[('clean', 'none')], project=False, action='--remove', drift='target')
@example(copies=[('clean', 'not terminal'), ('clean', 'owned'), ('recorded', 'none')], project=False,
         action='--remove', drift='none')
@example(copies=[('live', 'none'), ('clean', 'none')], project=True, action='--remove', drift='edit')
def test_batch_changes_only_what_the_phase_authorized(drain, copies, project, action, drift):
    c = drain
    make = dict(live=builder, recorded=recorded, clean=clean)
    fleet = []
    try:
        for n, (kind, flaw) in enumerate(copies):
            row = make[kind](c, f'copy{n}')
            fleet.append((kind, row, str(row['path']), row['branch'], row['tip']))
            # A flaw in a field this kind has no use for is no flaw.
            sound = flaw == 'none' or (flaw not in row and flaw in ('owned', 'base', 'patch', 'sha256', 'protect',
                                                                     'uninterrupted', 'packet_tree'))
            if flaw == 'keep':
                row = dict(run=row['run'], path=row['path'], keep='still in use')
            elif flaw == 'not terminal':
                row['terminal'] = False
            elif flaw == 'foreign':
                row['run'] = 'run-0'
                sound = project
            elif flaw == 'edited':
                Path(row['path'], 'step plan').write_text('unlanded\n')
            elif flaw != 'unlisted':
                row.pop(flaw, None)
            # A project pass takes no snapshots, so it keeps a live builder whatever its files hold.
            eligible = sound and not (project and kind == 'live')
            fleet[n] = (kind, None if flaw == 'unlisted' else row, *fleet[n][2:], eligible)
        rows = [copy[1] for copy in fleet if copy[1]]
        options = ['--project'] if project else []
        code, out, _ = batch(c, rows, *options)
        listed = out.split('digest=')[-1].split('\n')[0] if code == 0 and drift != 'digest' else '0' * 64
        if drift == 'target':
            git(c.target, 'commit', '--allow-empty', '-m', 'another landing')
        elif drift == 'edit':
            Path(fleet[0][2], 'late').touch()
        before, tip = {copy[2]: files(copy[2]) for copy in fleet}, git(c.target, 'rev-parse', 'HEAD')
        batch(c, rows, *options, action, listed)

        refused = drift in ('target', 'digest') or any(row['run'] != 'run-1' for row in rows) and not project
        # The late file costs an eligible copy its proof. Why a kept copy is kept does not change.
        refused |= drift == 'edit' and fleet[0][-1]
        pending = any(kind == 'live' and eligible for kind, *_, eligible in fleet)
        wanted = {'live'} if action == '--take-snapshots' else {'recorded', 'clean'}
        allowed = {path for kind, _, path, *_, eligible in fleet if eligible and kind in wanted}
        if refused or pending != (action == '--take-snapshots'):
            allowed = set()
        changed = set()
        for kind, _, path, branch, old, _ in fleet:
            now = git(c.target, 'for-each-ref', '--format=%(objectname)', 'refs/heads/' + branch)
            if kind == 'live' and now != old:
                assert files(path) == before[path] and git(path, 'rev-parse', 'HEAD^') == old
                changed.add(path)
            elif not now and not Path(path).exists():
                changed.add(path)
            else:
                assert now == old and files(path) == before[path]
        assert changed == allowed
        assert git(c.target, 'rev-parse', 'HEAD') == tip
    finally:
        for path in c.root.iterdir() if c.root.exists() else ():
            git(c.target, 'worktree', 'remove', '--force', path)
        for branch in branches(c) - {'main', 'build'}:
            git(c.target, 'branch', '-D', branch)
