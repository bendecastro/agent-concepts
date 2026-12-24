"""Exercise the installed command against disposable, independently landed copies."""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import sys
from types import SimpleNamespace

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
