"""Interrupt real checkout transactions; judge the next call by disk and Git."""
import json
import os
import shutil
import signal
import stat
import subprocess
import sys
import time

import pytest

from test_checkout_recovery import orphan, recovery
from test_checkout_status import (ABSENT, HELPER, advance_to, call, evidence, git, head, managed,
                                  peer, project, refused, start, status, tree)
from test_replay_histories import OTHER, THEIRS, claim, gate, push, record, repos, resume


class Death(BaseException):
    pass


def interrupt(root, patch, cut, action, **args):
    if cut == 'request':
        evidence(root, action, **args)
        return
    replace, sync = os.replace, os.fsync

    def rename(src, dst):
        if os.path.basename(dst) == 'write.identity':
            return replace(src, dst)
        if cut == 'receipt':
            raise Death
        replace(src, dst)
        if cut == 'rename':
            raise Death

    def flush(fd):
        sync(fd)
        if cut == 'sync' and stat.S_ISDIR(os.fstat(fd).st_mode):
            raise Death

    with patch.context() as m, pytest.raises(Death):
        m.setattr(os, 'replace', rename)
        m.setattr(os, 'fsync', flush)
        call(root, action, **args)
        if cut == 'readback':
            raise Death


def facts(root, phase):
    gate = ('pending' if phase in ('early', 'final') else
            'passed' if phase in ('closeout', 'publication') else 'none')
    return dict(recovery(root), gate=gate)


def finish(root, phase):
    tip = head(root)
    state = json.loads(status(root).read_bytes())
    assert state['phase'] == phase and state.get('expectedTip', tip) == tip
    if phase not in ('idle', 'safe'):
        for kind in ('rank', 'line'):
            with pytest.raises(ValueError):
                peer(root, kind)
            assert not git(root, 'status', '--porcelain') and head(root) == tip
    if phase in ('mutation', 'landing', 'early', 'safe'):
        git(root, 'diff', '--check', 'HEAD')
        call(root, 'protect', phase='final', proof='exact', gate='passed', command='git diff --check HEAD',
             tree=tree(root))
        phase = 'final'
    if phase == 'final':
        with pytest.raises(ValueError):
            call(root, 'protect', phase='closeout', gate='passed', command='check', tree='wrong')
        assert json.loads(status(root).read_bytes())['phase'] == 'final'
        git(root, 'diff', '--check', 'HEAD')
        call(root, 'protect', phase='closeout', gate='passed', command='git diff --check HEAD', tree=tree(root))
    if phase != 'idle':
        call(root, 'release', claims='released', disposition='published' if phase == 'publication' else 'local')
    assert json.loads(status(root).read_bytes()) == {'phase': 'idle'}
    assert head(root) == tip and not git(root, 'status', '--porcelain')


def histories():
    for action, old, new in [('start', 'idle', 'safe'), ('renew', 'safe', 'safe'),
                             ('protect', 'safe', 'final'), ('reopen', 'mutation', 'safe'),
                             ('release', 'closeout', 'idle'), ('restore', 'mutation', 'idle'),
                             *(('recover', p, p) for p in ('safe', 'mutation', 'landing', 'early',
                                                           'final', 'closeout', 'publication'))]:
        for i, cut in enumerate(('request', 'receipt', 'rename', 'sync', 'readback')):
            yield action, old, new, cut, ('', 'receipt', 'request', 'rename', 'sync')[i]


@pytest.mark.parametrize('action,old,new,cut,again', list(histories()))
def test_cuts(managed, monkeypatch, action, old, new, cut, again):
    root = managed
    if old == 'idle':
        call(root, 'init', absent=ABSENT)
    elif action == 'restore':
        orphan(root, old)
    else:
        advance_to(root, old)
    args = {'start': dict(absent=ABSENT), 'renew': {}, 'protect': dict(phase=new),
            'reopen': dict(proof='exact', pending=False), 'recover': facts(root, old),
            'release': dict(disposition='local', claims='released'),
            'restore': dict(facts(root, old), authorized=True, absent=ABSENT)}[action]
    interrupt(root, monkeypatch, cut, action, **args, nextCheck=int(time.time()) + 800)
    phase = old if cut == 'request' else new
    if action == 'start' and cut in ('request', 'receipt'):
        call(root, 'start', absent=ABSENT)
        phase = 'safe'
    elif action == 'restore' and cut == 'request':
        call(root, 'restore', **args)
        phase = 'idle'
    elif phase != 'idle' or cut == 'receipt':
        if again:
            interrupt(root, monkeypatch, again, 'recover', **facts(root, phase), nextCheck=int(time.time()) + 900)
        if json.loads(status(root).read_bytes())['phase'] != 'idle':
            call(root, 'recover', **facts(root, phase))
    finish(root, phase)


@pytest.mark.parametrize('kind', ['rank', 'line'])
def test_save_then_dead_recovery(managed, monkeypatch, kind):
    root = managed
    start(root)
    path = 'work/order.md' if kind == 'rank' else 'work/sequence.md'
    draft = (b'1. 018-index\n2. 012-intro\n' if kind == 'rank' else
             (root / path).read_bytes().replace(b'Read handoffs', b'Read reviews'))
    blob = subprocess.check_output(['git', 'hash-object', '--stdin'], input=draft, cwd=root).decode().strip()
    with pytest.raises(ValueError):
        peer(root, kind, crash='committed')
    assert git(root, 'show', 'HEAD:' + path) == draft
    if kind == 'line':
        (root / 'work/sequence.md.lock').unlink()  # Fixture writer exited, intended bytes checked.
    interrupt(root, monkeypatch, 'receipt', 'recover', **recovery(root), intervening=[head(root)],
              saved=dict(kind=kind, blob=blob))
    call(root, 'recover', **recovery(root))
    finish(root, 'safe')
    assert git(root, 'show', 'HEAD:' + path) == draft


@pytest.mark.parametrize('action', ['record', 'replay'])
@pytest.mark.parametrize('cut', ['git', 'request', 'receipt'])
def test_interrupted_git(managed, monkeypatch, action, cut):
    root = managed
    orphan(root, 'final')
    base = head(root)
    git(root, 'commit', '--allow-empty', '-qm', 'change')
    args = dict(parent=base, tree=tree(root)) if action == 'record' else dict(onto=head(root), pairs=[])
    proof = dict(facts(root, 'final'), interrupted=action)
    before = status(root).read_bytes()
    with pytest.raises(ValueError):
        call(root, 'recover', **proof, **(dict(parent=base, tree='bad') if action == 'record'
                                         else dict(onto=base, pairs=[])))
    assert status(root).read_bytes() == before
    if cut == 'request':
        evidence(root, action, **args)
        evidence(root, 'renew')
    if cut == 'receipt':
        interrupt(root, monkeypatch, cut, 'recover', **proof, **args)
        proof = facts(root, 'final')
        if action == 'record':
            proof['records'] = [head(root)]
        args = {}
    call(root, 'recover', **proof, **args)
    receipts = [json.loads(line[17:]) for line in (root.parent / 'manifest.md').read_text().splitlines()
                if line.startswith('Checkout result: ')]
    assert [r['tip'] for r in receipts if r['action'] == action] == [head(root)]
    if action == 'replay':
        assert next(r['onto'] for r in receipts if r['action'] == action) == head(root)
    finish(root, 'final')


@pytest.mark.parametrize('damage', ['missing', 'invalid', 'fields', 'phase-type'])
@pytest.mark.parametrize('phase', ['safe', 'final', 'publication'])
def test_damaged_status(managed, damage, phase):
    root = managed
    orphan(root, phase)
    path = status(root)
    if damage == 'missing':
        path.unlink()
    elif damage == 'phase-type':
        path.write_text(json.dumps(dict(json.loads(path.read_bytes()), phase=[])))
    else:
        path.write_text('{' if damage == 'invalid' else '{"phase":42}')
    before = path.read_bytes() if path.exists() else None
    proof = facts(root, phase)
    for extra in ({}, dict(authorized=True), dict(absent=['runs']),
                  dict(authorized=True, absent=['runs'], claims=[['unknown', 'someone']]),
                  dict(authorized=True, absent=['runs'], worktrees='')):
        with pytest.raises(ValueError):
            call(root, 'recover', **(proof | extra))
        assert (path.read_bytes() if path.exists() else None) == before
    call(root, 'recover', **proof, authorized=True, absent=['runs'])
    finish(root, phase)


@pytest.mark.parametrize('action', ['init', 'start', 'release', 'restore'])
def test_restore_lost_idle(managed, monkeypatch, action):
    root = managed
    if action == 'init':
        interrupt(root, monkeypatch, 'receipt', 'init', absent=ABSENT)
    else:
        if action == 'restore':
            orphan(root, 'mutation')
            call(root, 'restore', **recovery(root), authorized=True, absent=ABSENT)
        else:
            call(root, 'init', absent=ABSENT)
            if action == 'start':
                evidence(root, 'start', absent=ABSENT)
            else:
                call(root, 'start', absent=ABSENT)
                call(root, 'release', claims='released', disposition='no-landings')
        status(root).unlink()
    proof = dict(recovery(root), authorized=True, absent=ABSENT)
    for op, extra in [('recover', dict(absent=['runs'])), ('restore', dict(authorized=False)),
                      ('restore', dict(absent=['runs']))]:
        with pytest.raises(ValueError):
            call(root, op, **(proof | extra))
        assert not status(root).exists()
    interrupt(root, monkeypatch, 'receipt', 'restore', **proof)
    receipt = (root.parent / 'manifest.md').read_text().rsplit('Checkout result: ', 1)[-1]
    assert json.loads(receipt)['action'] == 'restore'
    call(root, 'restore', **proof)
    finish(root, 'idle')


@pytest.mark.parametrize('other', ['valid', 'same', 'tip', 'claim', 'worktree'])
@pytest.mark.parametrize('previous', ['released', 'unpublished'])
def test_wrong_manifest(managed, monkeypatch, previous, other):
    root = managed
    if previous == 'released' and other in ('tip', 'worktree'):
        pytest.skip('known limit: without a status only the outside check can tell')
    if previous == 'released':
        start(root)
        call(root, 'release', claims='released', disposition='no-landings')
    else:
        call(root, 'init', absent=ABSENT)
        interrupt(root, monkeypatch, 'receipt', 'start', absent=ABSENT)
    original = recovery(root)
    path = root.parent / 'manifest.md'
    prior = path.rename(root.parent / 'previous.md')
    call(root, 'start', absent=ABSENT, run='another')
    call(root, 'protect', phase='final', run='another')
    path.rename(root.parent / 'current.md')
    prior.rename(path)
    if other != 'valid':
        status(root).unlink()
    if other == 'worktree':
        git(root, 'worktree', 'add', '--detach', str(root.parent / 'keep'))
    if other == 'claim':
        holder = root / OTHER
        holder.parent.mkdir(exist_ok=True)
        holder.write_text(THEIRS)
        git(root, 'add', OTHER)
    if other in ('tip', 'claim'):
        git(root, 'commit', '--allow-empty', '-qm', other)
    proof = original if previous == 'unpublished' and other == 'worktree' else recovery(root)
    if previous == 'released' and other == 'claim':
        proof['claims'] = [[OTHER, THEIRS.strip()]]
    for op in ('recover', 'restore'):
        with pytest.raises(ValueError):
            call(root, op, **proof, authorized=other != 'same', absent=ABSENT if op == 'restore' else ['runs'])
        if other == 'valid':
            assert json.loads(status(root).read_bytes())['run'] == 'another'
        else:
            assert not status(root).exists()


@pytest.mark.parametrize('same_user', [True, False])
def test_reused_number(managed, monkeypatch, same_user):
    root = managed
    advance_to(root, 'final')
    path = root.parent / 'manifest.md'
    text = path.read_text()
    line = next(s for s in text.splitlines() if s.startswith('Checkout owner: '))
    owner = json.loads(line[16:])
    if not same_user:
        def denied(pid, sig):
            raise PermissionError
        monkeypatch.setattr(os, 'kill', denied)
    proof = facts(root, 'final')
    with pytest.raises(ValueError):
        call(root, 'recover', pid=os.getppid(), **proof)
    owner.update(pid=os.getppid(), birth='Mon Jan 1 00:00:00 2001')
    path.write_text(text.replace(line, 'Checkout owner: ' + json.dumps(owner)))
    call(root, 'recover', **proof)
    finish(root, 'final')


@pytest.mark.parametrize('foreign', ['claim', 'keep'])
def test_killed_release(managed, foreign):
    root, other, _ = repos(managed)
    if foreign == 'claim':
        claim(other, OTHER, THEIRS)
        resume(root, push(other))
    else:
        git(root, 'worktree', 'add', '--detach', str(root.parent / 'keep'))
    call(root, 'protect', phase='final')
    call(root, 'protect', phase='closeout', gate='passed', command='check', tree=tree(root))
    manifest = evidence(root, 'release', disposition='local', claims='released')
    child = subprocess.run([sys.executable, '-c', '''
import os, runpy, signal, sys
os.replace = lambda *_: os.kill(os.getpid(), signal.SIGKILL)
sys.argv.pop(0)
runpy.run_path(sys.argv[0], run_name='__main__')
''',
                            HELPER, root, 'release', manifest])
    assert child.returncode == -signal.SIGKILL
    before = recovery(root)['worktrees']
    call(root, 'recover')
    finish(root, 'idle')
    assert recovery(root)['worktrees'] == before
    if foreign == 'claim':
        assert git(root, 'show', 'HEAD:' + OTHER) == (other / OTHER).read_bytes()


@pytest.mark.parametrize('target,action', [('manifest', 'start'), ('write.identity', 'renew')])
def test_linked_inputs(managed, target, action):
    root = managed
    call(root, 'init', absent=ABSENT)
    if action == 'renew':
        call(root, 'start', absent=ABSENT)
    path = root.parent / 'manifest.md' if target == 'manifest' else status(root).with_name(target)
    os.link(path, root.parent / 'link')
    before = status(root).read_bytes()
    with pytest.raises(ValueError, match='unsafe file identity'):
        call(root, action, absent=ABSENT)
    assert status(root).read_bytes() == before


@pytest.mark.parametrize('bad', ['symlink', 'changed', 'manifest', 'lock', 'pin', 'quarantine'])
def test_repair_rechecks_disk(managed, monkeypatch, bad):
    root = managed
    advance_to(root, 'final')
    path = status(root)
    path.unlink()
    manifest = root.parent / 'manifest.md'
    if bad == 'symlink':
        path.symlink_to(manifest)
    elif bad in ('lock', 'pin'):
        path.with_name('write.lock' if bad == 'lock' else 'write.identity').unlink()
    elif bad == 'quarantine':
        path.with_name('write.lock').write_bytes(b'!')
    else:
        sync = os.fsync

        def damage(fd):
            monkeypatch.setattr(os, 'fsync', sync)
            sync(fd)
            if bad == 'changed':
                path.write_bytes(b'{}')
            else:
                with manifest.open('a') as f:
                    f.write('concurrent change\n')
        monkeypatch.setattr(os, 'fsync', damage)
    with pytest.raises(ValueError):
        call(root, 'recover', **facts(root, 'final'), authorized=True, absent=['runs'])
    assert path.is_symlink() or not path.exists() or path.read_bytes() == b'{}'


@pytest.mark.parametrize('obstacle', ['claim', 'absent', 'authorized', 'recover'])
def test_setup_restore_checks_absence(managed, monkeypatch, obstacle):
    root = managed
    interrupt(root, monkeypatch, 'receipt', 'init', absent=ABSENT)
    if obstacle == 'claim':
        holder = root / OTHER
        holder.parent.mkdir(exist_ok=True)
        holder.write_text(THEIRS)
        git(root, 'add', OTHER)
        git(root, 'commit', '-qm', obstacle)
    proof = dict(absent=ABSENT, authorized=True)
    bad = {'absent': dict(absent=['runs']), 'authorized': dict(authorized=1)}.get(obstacle, {})
    with pytest.raises(ValueError, match={'claim': 'local claims', 'absent': 'no outstanding run',
                                          'authorized': 'setup authorization', 'recover': 'authorized restore'}[obstacle]):
        call(root, 'recover' if obstacle == 'recover' else 'restore', **(proof | bad))
    assert not status(root).exists()
    if obstacle == 'claim':
        git(root, 'rm', '-q', OTHER)
        git(root, 'commit', '-qm', 'released')
    call(root, 'restore', **proof)
    finish(root, 'idle')


@pytest.mark.parametrize('bad', ['parent', 'pairs'])
def test_successor_proves_change_before_receipt(managed, bad):
    root = managed
    start(root)
    base = head(root)
    peer(root, 'line')
    old = head(root)
    saved = git(root, 'show', 'HEAD:work/sequence.md')
    call(root, 'protect', phase='mutation', intervening=[old])
    if bad == 'pairs':
        git(root, 'switch', '-qc', 'target', base)
        git(root, 'commit', '--allow-empty', '-qm', 'upstream')
        target = head(root)
        git(root, 'cherry-pick', old)
        git(root, 'switch', '-C', 'main')
        proof = dict(recovery(root), interrupted='replay', onto=target)
        wrong, right = dict(pairs=[]), dict(pairs=[[old, head(root)]])
    else:
        git(root, 'commit', '--allow-empty', '-qm', 'reviewed')
        proof = dict(recovery(root), interrupted='record', tree=tree(root))
        wrong, right = dict(parent=base), dict(parent=old)
    before = status(root).read_bytes()
    with pytest.raises(ValueError):
        call(root, 'recover', **proof, **wrong)
    assert status(root).read_bytes() == before
    call(root, 'recover', **proof, **right)
    finish(root, 'mutation')
    assert git(root, 'show', 'HEAD:work/sequence.md') == saved


@pytest.mark.parametrize('action', ['restore', 'recover'])
def test_missing_status_does_not_clear_landing(managed, action):
    root = managed
    orphan(root, 'landing')
    status(root).unlink()
    proof = dict(recovery(root), authorized=True, absent=ABSENT)
    with pytest.raises(ValueError, match='unfinished run' if action == 'restore' else 'no other run'):
        call(root, action, **proof)
    assert not status(root).exists()
    call(root, 'recover', **dict(proof, absent=['runs']))
    finish(root, 'landing')


@pytest.mark.parametrize('bad', ['active', 'no-owner'])
def test_active_status_needs_its_owner(managed, bad):
    root = managed
    start(root)
    manifest = root.parent / 'manifest.md'
    lines = manifest.read_text().splitlines()
    lines = lines[:1] if bad == 'active' else [s for s in lines if not s.startswith('Checkout owner: ')]
    manifest.write_text('\n'.join(lines) + '\n')
    before = status(root).read_bytes()
    for action in ('recover', 'restore'):
        with pytest.raises(ValueError):
            call(root, action, **recovery(root), authorized=True, absent=ABSENT)
        assert status(root).read_bytes() == before
    if bad == 'no-owner':
        status(root).unlink()
        with pytest.raises(ValueError, match='invalid owner'):
            call(root, 'restore', **recovery(root), authorized=True, absent=ABSENT)
        assert not status(root).exists()


@pytest.mark.parametrize('valid', [False, True])
def test_different_manifest_wins(managed, valid):
    root = managed
    state = start(root)
    state['manifest'] += '.other'
    if not valid:
        del state['updated']
    status(root).write_text(json.dumps(state))
    with pytest.raises(ValueError, match='original manifest required'):
        call(root, 'recover', **recovery(root), authorized=True, absent=['runs'])
    assert json.loads(status(root).read_bytes()) == state


def test_lost_status_after_two_saves(managed):
    root = managed
    start(root)
    peer(root, 'rank')
    order = git(root, 'show', 'HEAD:work/order.md')
    first = head(root)
    draft = (root / 'work/sequence.md').read_bytes().replace(b'Read handoffs', b'Read reviews')
    peer(root, 'line')
    status(root).unlink()
    blob = subprocess.check_output(['git', 'hash-object', '--stdin'], input=draft, cwd=root).decode().strip()
    call(root, 'recover', **recovery(root), authorized=True, absent=['runs'], intervening=[first, head(root)],
         saved=dict(kind='line', blob=blob))
    finish(root, 'safe')
    assert git(root, 'show', 'HEAD:work/order.md') == order
    assert git(root, 'show', 'HEAD:work/sequence.md') == draft


def test_publish_after_two_deaths(managed, monkeypatch):
    root, _, origin = repos(managed)
    call(root, 'protect', phase='landing')
    (root / 'reviewed').write_text('landing\n')
    record(root, 'landing')
    call(root, 'protect', phase='final', proof='exact')
    tip = head(root)
    gate(root)
    interrupt(root, monkeypatch, 'receipt', 'protect', phase='closeout', gate='passed',
              tree=tree(root), command='git diff --check HEAD^ HEAD')
    proof = dict(facts(root, 'closeout'), records=[tip])
    interrupt(root, monkeypatch, 'receipt', 'recover', **proof)
    assert json.loads(status(root).read_bytes())['phase'] == 'final'
    call(root, 'recover', **proof)
    assert json.loads(status(root).read_bytes())['phase'] == 'closeout'
    call(root, 'protect', phase='publication', proof='exact')
    assert json.loads(status(root).read_bytes())['phase'] == 'publication'
    assert (root.parent / 'checks').read_text() == f'{head(root)} {tree(root)}\n'
    git(root, 'push', '-q', 'origin', 'main')
    assert head(origin) == tip and tree(origin) == tree(root)
    finish(root, 'publication')


def test_older_manifest_cannot_clear_a_gate(managed):
    root = managed
    start(root)
    path = root.parent / 'manifest.md'
    old = path.read_bytes()
    call(root, 'protect', phase='final')
    new, before = path.read_bytes(), status(root).read_bytes()
    path.write_bytes(old)
    for extra in ({}, dict(authorized=True, absent=['runs'])):
        with pytest.raises(ValueError, match='complete manifest'):
            call(root, 'recover', **recovery(root), **extra)
        assert status(root).read_bytes() == before
    with pytest.raises(ValueError):
        peer(root, 'rank')
    path.write_bytes(new)
    call(root, 'recover', **facts(root, 'final'))
    finish(root, 'final')


@pytest.mark.parametrize('kind', ['rank', 'line'])
@pytest.mark.parametrize('seen', ['status', 'renewal'])
def test_save_put_back_by_hand(managed, monkeypatch, kind, seen):
    root = managed
    start(root)
    base, first = head(root), status(root).read_bytes()
    peer(root, kind)
    saved = head(root)
    if seen == 'renewal':
        interrupt(root, monkeypatch, 'receipt', 'renew', nextCheck=int(time.time()) + 800)
        status(root).write_bytes(first)  # Both files older than the renewal's receipt.
    git(root, 'reset', '-q', '--hard', base)
    before = status(root).read_bytes()
    with pytest.raises(ValueError, match='verified save is missing'):
        call(root, 'recover', **recovery(root))
    assert status(root).read_bytes() == before
    git(root, 'reset', '-q', '--hard', saved)
    with pytest.raises(ValueError):
        call(root, 'recover', **recovery(root))  # Unlisted, so unreviewed.
    proof = dict(recovery(root), intervening=[saved])
    if seen == 'renewal':
        path = 'work/order.md' if kind == 'rank' else 'work/sequence.md'
        proof['saved'] = dict(kind=kind, blob=git(root, 'rev-parse', 'HEAD:' + path).decode())
    call(root, 'recover', **proof)
    finish(root, 'safe')
    assert head(root) == saved


BAD_LINES = [b'Checkout: {"action":"protect",}', b'Checkout: main at /srv/project', b'Checkout: []',
             b'Checkout result: {"action": "prot', b'Checkout owner: {"root": "/s', b'Checkout successor: {',
             b'Gate log: 1 failed, "R\xc3', b'Checkout: {"claims": ["Held by: Zo\xc3']


@pytest.mark.parametrize('line', BAD_LINES)
@pytest.mark.parametrize('phase', ['safe', 'final'])
def test_unreadable_line_strands_nobody(managed, line, phase):
    root = managed
    path = root.parent / 'manifest.md'

    def note():
        with path.open('ab') as f:
            f.write(line + b'\n')

    note()
    start(root)
    note()
    if phase == 'final':
        call(root, 'protect', phase=phase)
    call(root, 'renew')
    for extra in (dict(interrupted=None), {}):
        note()
        call(root, 'recover', **facts(root, phase), **extra)
    status(root).unlink()
    call(root, 'recover', **facts(root, phase), authorized=True, absent=['runs'])
    finish(root, phase)


@pytest.mark.parametrize('ran', [False, True])
def test_start_cut_before_its_result_is_no_run(managed, monkeypatch, ran):
    root = managed
    path = root.parent / 'manifest.md'
    call(root, 'init', absent=ABSENT)
    if ran:
        call(root, 'start', absent=ABSENT)
        call(root, 'release', claims='released', disposition='no-landings')
    call(root, 'start', absent=ABSENT)
    path.write_text(path.read_text().rpartition('Checkout result: ')[0] + 'Checkout result: {"act\n')
    status(root).unlink()
    refused(root, 'recover', 'use authorized restore', **recovery(root), authorized=True, absent=['runs'])
    proof = dict(authorized=True, absent=ABSENT)
    interrupt(root, monkeypatch, 'receipt', 'restore', **proof)
    assert not status(root).exists()
    call(root, 'restore', **proof)
    status(root).unlink()
    call(root, 'restore', **proof)
    finish(root, 'idle')


@pytest.mark.parametrize('cut', ['receipt', 'rename'])
@pytest.mark.parametrize('ran', [False, True])
def test_status_lost_after_idle_saves(managed, monkeypatch, ran, cut):
    root = managed
    call(root, 'init', absent=ABSENT)
    if ran:
        call(root, 'start', absent=ABSENT)
        call(root, 'release', claims='released', disposition='no-landings')
    for kind in ('rank', 'line'):
        peer(root, kind)
    git(root, 'worktree', 'add', '--detach', str(root.parent / 'unrelated'))
    status(root).unlink()
    tip = head(root)
    proof = dict(authorized=True, absent=ABSENT)
    interrupt(root, monkeypatch, cut, 'restore', **proof)
    if cut == 'receipt':
        assert not status(root).exists()
        call(root, 'restore', **proof)
    finish(root, 'idle')
    assert head(root) == tip


@pytest.mark.parametrize('action', ['release', 'restore'])
def test_finished_run_then_owner_commit(managed, monkeypatch, action):
    root = managed
    git(root, 'commit', '--allow-empty', '-qm', 'before')
    orphan(root, 'safe')
    ended = head(root)
    if action == 'release':
        call(root, 'recover', **recovery(root))
        args = dict(claims='released', disposition='no-landings')
    else:
        args = dict(recovery(root), authorized=True, absent=ABSENT)
    interrupt(root, monkeypatch, 'receipt', action, **args)
    before = status(root).read_bytes()
    git(root, 'commit', '--allow-empty', '-qm', 'owner')
    tip = head(root)
    git(root, 'reset', '-q', '--hard', ended + '^')
    git(root, 'commit', '--allow-empty', '-qm', 'without the run')
    with pytest.raises(ValueError, match='end of the run is missing'):
        call(root, 'recover')
    assert status(root).read_bytes() == before
    git(root, 'reset', '-q', '--hard', tip)
    call(root, 'recover')
    finish(root, 'idle')
    assert head(root) == tip


def test_status_behind_a_dead_recovery(managed, monkeypatch):
    root = managed
    start(root)
    peer(root, 'rank')
    first = head(root)
    draft = (root / 'work/sequence.md').read_bytes().replace(b'Read handoffs', b'Read reviews')
    with pytest.raises(ValueError):
        peer(root, 'line', crash='committed')
    (root / 'work/sequence.md.lock').unlink()
    blob = subprocess.check_output(['git', 'hash-object', '--stdin'], input=draft, cwd=root).decode().strip()
    interrupt(root, monkeypatch, 'receipt', 'recover', **recovery(root), intervening=[first, head(root)],
              saved=dict(kind='line', blob=blob))
    assert json.loads(status(root).read_bytes())['expectedTip'] == first
    call(root, 'recover', **recovery(root))
    finish(root, 'safe')
    assert git(root, 'show', 'HEAD:work/sequence.md') == draft


def test_idle_status_repeats_start(managed, monkeypatch):
    root = managed
    call(root, 'init', absent=ABSENT)
    interrupt(root, monkeypatch, 'receipt', 'start', absent=ABSENT)
    with pytest.raises(ValueError, match='no run holds this checkout'):
        call(root, 'recover', **recovery(root))
    assert json.loads(status(root).read_bytes()) == {'phase': 'idle'}
    call(root, 'start', absent=ABSENT)
    finish(root, 'safe')


def test_overdue_run_recovers(managed):
    root = managed
    advance_to(root, 'final')
    path, state = root.parent / 'manifest.md', json.loads(status(root).read_bytes())
    text = path.read_text()
    for key in ('updated', 'nextCheck'):
        text = text.replace(f'"{key}": {state[key]}', f'"{key}": {state[key] - 9000}')
        state[key] -= 9000
    path.write_text(text)
    status(root).write_text(json.dumps(state))
    with pytest.raises(ValueError, match='missed check-in'):
        call(root, 'renew')
    call(root, 'recover', **facts(root, 'final'))
    finish(root, 'final')


@pytest.mark.parametrize('denied', [False, True])
def test_unconfirmed_exit_keeps_the_successor_out(managed, monkeypatch, denied):
    root = managed
    call(root, 'init', absent=ABSENT)
    call(root, 'start', absent=ABSENT, pid=os.getppid())
    shim = root.parent / 'shim'
    shim.mkdir()
    (shim / 'ps').write_text(f'#!/bin/sh\n[ "$2" = {os.getppid()} ] && exit 1\nexec {shutil.which("ps")} "$@"\n')
    (shim / 'ps').chmod(0o755)
    monkeypatch.setenv('PATH', str(shim), prepend=os.pathsep)
    if denied:
        monkeypatch.setattr(os, 'kill', lambda *_: (_ for _ in ()).throw(PermissionError()))
    before = status(root).read_bytes()
    with pytest.raises(ValueError, match='' if denied else 'cannot confirm previous driver exit'):
        call(root, 'recover', **recovery(root))
    assert status(root).read_bytes() == before


def test_exited_but_unreaped_driver_is_gone(managed):
    root = managed
    child = subprocess.Popen([sys.executable, '-c',
                              'from test_checkout_status import Path, advance_to; import sys; '
                              'advance_to(Path(sys.argv[1]), "mutation")', root],
                             cwd=HELPER.parents[2] / 'bc-continue-work-sequence/tests')
    try:
        for _ in range(300):
            if subprocess.check_output(['ps', '-p', str(child.pid), '-o', 'stat=']).strip().startswith(b'Z'):
                break
            time.sleep(.1)
        else:
            pytest.fail('driver did not exit')
        call(root, 'recover', **recovery(root))
    finally:
        child.wait()
    finish(root, 'mutation')


@pytest.mark.parametrize('action,old', [('protect', 'safe'), ('recover', 'final'), ('release', 'closeout')])
def test_failed_folder_sync_locks_nobody_out(managed, monkeypatch, action, old):
    root = managed
    advance_to(root, old)
    args = {'protect': dict(phase='final'), 'recover': facts(root, old),
            'release': dict(claims='released', disposition='local')}[action]
    sync = os.fsync

    def fail(fd):
        if stat.S_ISDIR(os.fstat(fd).st_mode):
            raise OSError('folder sync failed')
        sync(fd)

    before = status(root).read_bytes()
    with monkeypatch.context() as m, pytest.raises(ValueError, match='folder sync failed'):
        m.setattr(os, 'fsync', fail)
        call(root, action, **args)
    phase = {'protect': 'final', 'recover': 'final', 'release': 'idle'}[action]
    assert json.loads(status(root).read_bytes())['phase'] == phase
    after = status(root).read_bytes()
    for survived in (before, after):  # A power cut may bring the older file back.
        status(root).write_bytes(survived)
        if json.loads(survived)['phase'] != 'idle':
            call(root, 'recover', **facts(root, phase))
            if phase != 'idle':
                after = status(root).read_bytes()
    finish(root, phase)
