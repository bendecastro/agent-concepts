"""Disposable managed main and independent run evidence, never a live queue."""
from contextlib import contextmanager, nullcontext
import fcntl
import hashlib
import json
import os
from pathlib import Path
import runpy
import socket
import stat
import subprocess
import sys
import time

import pytest

from test_checkpoint import CONCEPTS, NAMES, checkpoint, git, item, project, reader, request

HELPER = CONCEPTS / 'bc-setup-project/body/checkout_status.py'
INDEX_READER = HELPER.with_name('work_index.py')
ABSENT = ['runs', 'claims', 'worktrees', 'landings']
VECTORS = json.loads((HELPER.parents[1] / 'tests/checkout-status-v1.json').read_text())


def head(root):
    return git(root, 'rev-parse', 'HEAD').decode().strip()


def tree(root):
    return git(root, 'rev-parse', 'HEAD^{tree}').decode().strip()


def reindex(root):
    subprocess.run([sys.executable, '-I', INDEX_READER, root / 'work'], check=True, stderr=subprocess.DEVNULL)


@pytest.fixture
def managed(project, monkeypatch):
    (project / 'AGENTS.md').write_text('Sequence coordination: managed-v1\n')
    for name in NAMES:
        item(project, name)
    (project / 'work/0-ideas.md').touch()
    (project / 'work/order.md').write_text('1. 012-intro\n2. 018-index\n')
    (project / 'work/README.md').write_text('# Work\n\n<!-- work-index:start -->\n<!-- work-index:end -->\n')
    reindex(project)
    git(project, 'add', '.')
    git(project, 'commit', '-qm', 'enroll')
    record = project / '.git/bc-drain/checkout.json'
    record.write_text(json.dumps(dict(version=1, project=head(project), main=str(project),
                                      branch='main', policy='managed-v1', copiesAgree=True)))
    config = project.parent / 'agent-concepts'
    config.mkdir()
    settings = config / 'settings.json'
    settings.write_text(json.dumps(dict(machineNames={socket.gethostname(): 'press'})))
    (config / 'sequence-binding.json').write_text(json.dumps(dict(
        version=1, default='press', settings=str(settings))))
    monkeypatch.setenv('XDG_CONFIG_HOME', str(project.parent))
    return project


def evidence(root, action, **extra):
    path = root.parent / 'manifest.md'
    event = dict(action=action, root=str(root), tip=head(root), run='sample', pid=os.getpid(),
                 nextCheck=int(time.time()) + 600) | extra
    with path.open('a') as f:
        f.write('Checkout: ' + json.dumps(event) + '\n')
    return path


def call(root, action, **extra):
    path = evidence(root, action, **extra)
    return runpy.run_path(str(HELPER))['transition'](root, action, path)


def status(root):
    return root / '.git/bc-drain/write-status.json'


def refused(root, action, match, **extra):
    with pytest.raises(ValueError, match=match):
        call(root, action, **extra)


def test_setup_requires_evidence_and_never_repeats(managed):
    root = managed
    with pytest.raises(ValueError, match='no checkout status; use authorized setup'):
        peer(root, 'rank')
    refused(root, 'init', 'outstanding')
    assert not status(root).exists()
    call(root, 'init', absent=ABSENT)
    assert json.loads(status(root).read_text()) == {'phase': 'idle'}
    status(root).unlink()
    refused(root, 'init', 'existing checkout evidence; recover the original run', absent=ABSENT)


def test_an_outside_commit_while_idle_needs_no_status_update(managed):
    root = managed
    call(root, 'init', absent=ABSENT)
    git(root, 'commit', '--allow-empty', '-qm', 'outside')
    peer(root, 'rank')
    assert json.loads(status(root).read_text()) == {'phase': 'idle'}


@pytest.mark.parametrize('phase', ['idle', 'safe', 'mutation', 'landing', 'early', 'final', 'closeout', 'publication'])
def test_managed_checkpoint_windows(managed, phase):
    root = managed
    if phase == 'idle':
        call(root, 'init', absent=ABSENT)
    else:
        advance_to(root, phase)
    before = head(root), status(root).read_bytes(), git(root, 'ls-files', '-s')
    if phase in ('idle', 'safe'):
        checkpoint(root, request(root))
        assert reader(root)['progress']['current']['id'] == 'read'
        receipt = json.loads(status(root).with_name('progress.json').read_text())
        assert set(receipt) == {"root", "base", "prior", "after"} and receipt["root"] == str(root)
        assert receipt['base'] == receipt['prior'] == hashlib.sha256(git(root, 'show', 'HEAD:work/sequence.md')).hexdigest()
        assert receipt['after'] == hashlib.sha256((root / 'work/sequence.md').read_bytes()).hexdigest()
        assert git(root, 'status', '--porcelain') == b' M work/sequence.md\n'
    else:
        with pytest.raises(ValueError, match='protected checkout'):
            checkpoint(root, request(root))
        assert not git(root, 'status', '--porcelain')
    assert before == (head(root), status(root).read_bytes(), git(root, 'ls-files', '-s'))


def start(root):
    call(root, 'init', absent=ABSENT)
    return call(root, 'start', absent=ABSENT)


def test_owned_run_and_checkin(managed):
    root = managed
    call(root, 'init', absent=ABSENT)
    manifest = evidence(root, 'start', absent=ABSENT)
    active = json.loads(subprocess.check_output([sys.executable, '-I', HELPER, root, 'start', root / '../manifest.md']))
    assert active['phase'] == 'safe' and active['expectedTip'] == head(root)
    assert active['manifest'] == str(manifest)
    path = status(root)
    for key in active:
        path.write_text(json.dumps({k: v for k, v in active.items() if k != key}))
        with pytest.raises(ValueError):
            peer(root, 'rank')
    path.write_text(json.dumps(dict(active, updated=1, nextCheck=2)))
    with pytest.raises(ValueError, match='check-in'):
        peer(root, 'rank')
    path.write_text(json.dumps(active))
    peer(root, 'rank')
    assert json.loads(path.read_text()) == dict(active, expectedTip=head(root))


def test_a_refused_start_leaves_the_manifest_usable(managed):
    root = managed
    call(root, 'init', absent=ABSENT)
    refused(root, 'start', 'check-in; no run holds this checkout', absent=ABSENT, nextCheck=5)
    assert 'Checkout owner' not in (root.parent / 'manifest.md').read_text()
    assert call(root, 'start', absent=ABSENT)['phase'] == 'safe'


def test_a_start_that_died_before_its_status_can_start_again(managed, monkeypatch):
    root = managed
    call(root, 'init', absent=ABSENT)
    with monkeypatch.context() as m:
        m.setattr(os, 'replace', lambda *_: (_ for _ in ()).throw(OSError('stopped')))
        refused(root, 'start', 'stopped', absent=ABSENT)
    assert json.loads(status(root).read_text()) == {'phase': 'idle'}
    git(root, 'commit', '--allow-empty', '-qm', 'outside')
    assert call(root, 'start', absent=ABSENT)['phase'] == 'safe'
    # A later replay begins from this tip, not from the one the dead start saw.
    kept = runpy.run_path(str(HELPER))['recorded'](root.parent / 'manifest.md')[1]
    assert [event['tip'] for event in kept] == [head(root)]
    assert call(root, 'protect', phase='mutation')['phase'] == 'mutation'


def test_time_zone_does_not_hide_a_live_driver(managed, monkeypatch):
    root = managed
    monkeypatch.setenv('TZ', 'UTC')
    start(root)
    monkeypatch.setenv('TZ', 'Asia/Tokyo')
    assert call(root, 'renew')['phase'] == 'safe'


def advance_to(root, phase):
    start(root)
    if phase in ('closeout', 'publication'):
        call(root, 'protect', phase='final')
        call(root, 'protect', phase='closeout', gate='passed', command='check', tree=tree(root))
        if phase == 'publication':
            call(root, 'protect', phase='publication', proof='exact')
    elif phase != 'safe':
        call(root, 'protect', phase=phase)


# Each row breaks one requirement and leaves every other one satisfied.
@pytest.mark.parametrize(('phase', 'action', 'extra', 'match'), [
    ('safe', 'start', dict(absent=ABSENT, run='another'), 'another run owns'),
    ('safe', 'renew', dict(run='another'), 'wrong owner'),
    ('safe', 'renew', dict(pid=1), 'invalid owner'),
    ('safe', 'renew', dict(nextCheck=5), 'missed check-in'),
    ('closeout', 'protect', dict(phase='landing'), 'illegal phase change'),
    ('final', 'protect', dict(phase='early'), 'illegal phase change'),
    ('closeout', 'protect', dict(phase='publication'), 'exact proof pending'),
    ('landing', 'protect', dict(phase='final'), 'exact proof pending'),
    ('mutation', 'reopen', dict(proof='exact'), 'proof or gate pending'),
    ('mutation', 'reopen', dict(proof='exact', pending=True), 'proof or gate pending'),
    ('mutation', 'reopen', dict(pending=False), 'proof or gate pending'),
    ('final', 'reopen', dict(proof='exact', pending=False), 'proof or gate pending'),
    ('final', 'protect', dict(phase='closeout', gate='passed', command=' '), 'gate not proved'),
    ('final', 'protect', dict(phase='closeout', gate='failed', command='check'), 'gate not proved'),
    ('final', 'protect', dict(phase='closeout', gate='passed', command='check', tree='other'), 'gate not proved'),
    ('landing', 'replay', dict(onto='0' * 40, pairs=[['0' * 40] * 2]), 'replay outside final'),
    ('final', 'replay', dict(onto='main', pairs=[['0' * 40] * 2]), 'missing replay evidence'),
    ('closeout', 'release', dict(claims='released', disposition='published'), 'release incomplete'),
    ('publication', 'release', dict(claims='released', disposition='local'), 'release incomplete'),
    ('safe', 'release', dict(claims='released', disposition='local'), 'release incomplete'),
    ('closeout', 'release', dict(claims='held', disposition='local'), 'release incomplete'),
    ('safe', 'other', {}, 'unsupported operation'),
    ('safe', 'renew', dict(pid=2.5), 'invalid owner'),
    ('final', 'replay', dict(onto='0' * 40, pairs={}), 'missing replay evidence'),
    ('final', 'protect', dict(phase='closeout', gate='passed', command=1), 'gate not proved'),
    ('final', 'release', dict(disposition='local', claims='released'), 'release incomplete'),
])
def test_each_transition_guard(managed, phase, action, extra, match):
    root = managed
    advance_to(root, phase)
    before = status(root).read_bytes()
    exact = {'tree': tree(root)} if extra.get('gate') else {}
    refused(root, action, match, **(exact | extra))
    assert status(root).read_bytes() == before


def test_only_a_process_under_the_driver_may_change_phase(managed):
    root = managed
    start(root)
    with subprocess.Popen(['sleep', '60']) as other:
        try:
            refused(root, 'renew', 'not owner process', pid=other.pid)
        finally:
            other.kill()


def test_a_descendant_that_is_not_the_recorded_driver_is_refused(managed):
    root = managed
    start(root)
    refused(root, 'renew', 'wrong owner', pid=os.getppid())


@pytest.mark.parametrize('field', ['birth', 'exited', 'run', 'root'])
def test_recorded_owner_must_match_and_live(managed, field):
    root = managed
    start(root)
    manifest = root.parent / 'manifest.md'
    text = manifest.read_text()
    line = next(line for line in text.splitlines() if line.startswith('Checkout owner: '))
    info = json.loads(line[16:])
    if field == 'exited':
        with subprocess.Popen(['true']) as gone:
            pass
        info['pid'] = gone.pid
    else:
        info[field] = 'other'
    manifest.write_text(text.replace(line, 'Checkout owner: ' + json.dumps(info)))
    with pytest.raises(ValueError, match='mismatch' if field in ('run', 'root') else 'no longer live|exit status'):
        peer(root, 'rank')


def test_a_claimed_item_blocks_setup_and_start(managed):
    root = managed

    def claim(text):
        (root / 'work/2-active').mkdir(exist_ok=True)
        (root / 'work/2-active/held.md').write_text(text)
        git(root, 'add', '.')
        git(root, 'commit', '-qm', 'claim')

    claim('Held by: sample\n')
    refused(root, 'init', 'outstanding local claims.*Held by: sample', absent=ABSENT)
    assert not status(root).with_name('write.lock').exists()
    claim('Held by:\n')
    call(root, 'init', absent=ABSENT)
    refused(root, 'start', 'verify no outstanding work', absent=ABSENT[1:])
    claim('Held by: sample\n')
    refused(root, 'start', 'outstanding local claims.*Held by: sample', absent=ABSENT)


@pytest.mark.parametrize('bad', ['parent', 'tree', 'merge', 'two', 'safe'])
def test_record_accepts_only_the_reported_commit(managed, bad):
    root = managed
    advance_to(root, 'safe' if bad == 'safe' else 'landing')
    prior = head(root)
    if bad == 'merge':
        git(root, 'switch', '-qc', 'side')
        git(root, 'commit', '--allow-empty', '-qm', 'side')
        git(root, 'switch', '-q', 'main')
        git(root, 'merge', '-q', '--no-ff', '-m', 'merge', 'side')
    else:
        for _ in range(1 + (bad == 'two')):
            git(root, 'commit', '--allow-empty', '-qm', 'landing')
    exact = dict(parent=prior, tree=tree(root))
    refused(root, 'record', 'unexpected parent|unexpected commit', **(exact | ({bad: 'f' * 40} if bad in exact else {})))


def test_an_early_fix_still_needs_the_final_gate(managed):
    root = managed
    advance_to(root, 'early')
    prior = head(root)
    git(root, 'commit', '--allow-empty', '-qm', 'fix')
    call(root, 'record', parent=prior, tree=tree(root))
    call(root, 'reopen', proof='exact', pending=False, gate='passed', command='check', tree=tree(root))
    refused(root, 'release', 'final gate required', claims='released', disposition='no-landings')


def test_a_busy_lock_is_not_reported_as_lost_state(managed):
    root = managed
    start(root)
    with status(root).with_name('write.lock').open('r+b') as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        refused(root, 'renew', '^another writer holds the checkout; try again explicitly$')
    assert call(root, 'renew')['phase'] == 'safe'


@pytest.mark.parametrize('phase,decision', VECTORS['phases'].items())
def test_status_loss_drift_and_protected_writes(managed, phase, decision):
    root = managed
    if phase == 'idle':
        call(root, 'init', absent=ABSENT)
    else:
        advance_to(root, phase)
    path = status(root)
    good = json.loads(path.read_text())
    path.unlink()
    with pytest.raises(ValueError):
        peer(root, 'rank')
    for malformed in ('{', '[]', '{"phase":"idle","version":2}', '{"phase":"safe","phase":"idle"}'):
        path.write_text(malformed)
        with pytest.raises(ValueError):
            peer(root, 'rank')
    path.write_text(json.dumps(good))
    if decision == 'stop':
        for kind in ('rank', 'line'):
            with pytest.raises(ValueError, match=f'phase {phase}, age .*sample'):
                peer(root, kind)
    git(root, 'commit', '--allow-empty', '-qm', 'outside')
    if decision == 'fresh':
        peer(root, 'line')
    else:
        with pytest.raises(ValueError, match='unexpected HEAD' if phase == 'safe' else 'protected checkout'):
            peer(root, 'rank')
        refused(root, 'renew', 'unexpected HEAD')
    assert not git(root, 'status', '--porcelain')


@pytest.mark.parametrize(('change', 'decision'), VECTORS['cases'], ids=lambda value: json.dumps(value))
def test_shared_status_cases(managed, change, decision):
    """Overlay each case on the base record, then try an explicit line Save."""
    root = managed
    case = VECTORS['base'] | change
    call(root, 'init', absent=ABSENT)
    if case['phase'] != 'idle':
        call(root, 'start', absent=ABSENT)
    path, manifest = status(root), root.parent / 'manifest.md'
    state, lock = json.loads(path.read_text()), path.with_name('write.lock')
    if case['phase'] not in ('idle', 'safe'):
        path.write_text(json.dumps(dict(state, phase=case['phase'])))
    if case['head'] == 'outside':
        git(root, 'commit', '--allow-empty', '-qm', 'outside')
    if not case['clean']:
        (root / 'draft').touch()
    if case['check'] == 'late':
        path.write_text(json.dumps(dict(state, updated=1, nextCheck=2)))
    text = manifest.read_text()
    if case['owner'] == 'missing':
        manifest.write_text(''.join(line for line in text.splitlines(True) if 'Checkout owner' not in line))
    elif case['owner'] == 'conflict':
        owner = next(line for line in text.splitlines() if line.startswith('Checkout owner: '))
        manifest.write_text(text + owner.replace('"sample"', '"another"') + '\n')
    if case['policy'].startswith('replica'):
        (root.parent / 'agent-concepts/settings.json').write_text('{"sequenceMachine":"another"}')
    if case['lock'] == 'replaced':
        lock.rename(lock.with_suffix('.old'))
        lock.touch()
    before = path.read_bytes(), head(root), git(root, 'status', '--porcelain')
    with lock.open('r+b') as held:
        if case['lock'] == 'busy':
            fcntl.flock(held, fcntl.LOCK_EX)
        if decision == 'stop':
            with pytest.raises(ValueError):
                peer(root, 'line')
            assert (path.read_bytes(), head(root), git(root, 'status', '--porcelain')) == before
        else:
            peer(root, 'line')
            assert head(root) != before[1]
            assert path.read_bytes() == before[0] or decision == 'advance'


def test_proof_gate_fix_and_release(managed):
    root = managed
    start(root)
    for phase in ('mutation', 'landing', 'early', 'final'):
        call(root, 'protect', phase=phase)
        prior = head(root)
        git(root, 'commit', '--allow-empty', '-qm', 'fix')
        refused(root, 'reopen', 'proof or gate pending|unexpected HEAD|manifest', proof='exact')
        recorded = call(root, 'record', parent=prior, tree=tree(root))
        assert recorded['expectedTip'] == head(root) and recorded['phase'] == phase
        with pytest.raises(ValueError):
            call(root, 'reopen')
        with pytest.raises(ValueError):
            call(root, 'release')
        if phase != 'final':
            assert call(root, 'reopen', proof='exact', pending=False, gate='passed', command='check',
                        tree=tree(root))['phase'] == 'safe'
    with pytest.raises(ValueError):
        call(root, 'reopen', proof='exact', pending=False, gate='passed')
    call(root, 'protect', phase='closeout', gate='passed', command='check',
         tree=tree(root))
    call(root, 'protect', phase='publication', proof='exact')
    assert call(root, 'release', claims='released', disposition='published') == {'phase': 'idle'}


@contextmanager
def sibling(path):
    lock = path.with_suffix('.md.lock')
    with lock.open('xb'):
        yield (lock,)
    lock.unlink()


def peer(root, kind, crash=None):
    """One authorized rank or line save, following the peer contract on the real checkout lock."""
    helper = runpy.run_path(str(HELPER))
    path = root / helper['PEERS'][kind]
    with helper['locked'](root, local_rank=kind == 'rank') as (state, tip, check, publish):
        helper['require'](state['phase'] in ('idle', 'safe'), 'protected checkout')
        helper['require'](state.get('expectedTip', tip) == tip, 'unexpected HEAD')
        with sibling(path) if kind == 'line' else nullcontext(()) as owned:
            before = path.read_bytes()
            after = (before.replace(b'Read handoffs', b'Read reviews') if kind == 'line'
                     else b'1. 018-index\n2. 012-intro\n')
            if after == before:
                after = (before.replace(b'Read reviews', b'Read handoffs') if kind == 'line'
                         else b'1. 012-intro\n2. 018-index\n')
            if kind == 'line':
                assert reader(root, after)['progress'] == reader(root)['progress']
            check(owned)
            temp = path.with_suffix('.draft')
            with temp.open('xb') as stream:
                stream.write(after)
                stream.flush()
                os.fsync(stream.fileno())
            os.replace(temp, path)
            assert path.read_bytes() == after
            if kind == 'rank':
                reindex(root)
            if crash == 'indexed':
                raise InterruptedError()
            if crash == 'edited-index':
                with (root / 'work/README.md').open('a') as stream:
                    stream.write('Extra\n')
            git(root, 'add', str(path), 'work/README.md')
            if crash == 'staged':
                raise InterruptedError()
            if crash == 'extra':
                (root / 'extra').touch()
                git(root, 'add', 'extra')
            git(root, 'commit', '-qm', kind)
            if crash == 'committed':
                raise InterruptedError()
            commit = head(root)
            assert helper['verify_peer'](root, tip, commit) == kind
            if kind == 'line':
                assert after == git(root, 'show', 'HEAD:work/sequence.md') == path.read_bytes()
            if state['phase'] == 'safe':
                publish(dict(state, expectedTip=commit), owned=owned, new_tip=commit)
            else:
                check(owned, new_tip=commit)


def test_a_rank_save_carries_only_the_trusted_index(managed):
    root = managed
    start(root)
    base = head(root)
    peer(root, 'rank')
    assert git(root, 'diff', '--name-only', base, 'HEAD').split() == [b'work/README.md', b'work/order.md']
    subprocess.run([sys.executable, '-I', INDEX_READER, '--check', root / 'work'], check=True, stderr=subprocess.DEVNULL)
    assert call(root, 'protect', phase='landing', intervening=[head(root)])['expectedTip'] == head(root)


def test_a_rank_save_with_any_other_index_text_is_refused(managed):
    root = managed
    start(root)
    with pytest.raises(ValueError, match='index differs'):
        peer(root, 'rank', 'edited-index')


@pytest.mark.parametrize('order', [('rank', 'line'), ('line', 'rank')])
def test_two_landings_and_replay(managed, order):
    root = managed
    start(root)
    base = head(root)
    commits = []
    for number in range(2):
        call(root, 'protect', phase='landing', intervening=commits[1:])
        prior = head(root)
        (root / f'work/step{number}').touch()
        git(root, 'add', '.')
        git(root, 'commit', '-qm', 'landing')
        commits.append(head(root))
        call(root, 'record', parent=prior, tree=tree(root))
        state = call(root, 'reopen', proof='exact', pending=False)
        if number == 0:
            for kind in order:
                peer(root, kind)
                commits.append(head(root))
                assert json.loads(status(root).read_text()) == dict(state, expectedTip=head(root))
            with pytest.raises(ValueError, match='intervening'):
                call(root, 'protect', phase='landing')
    assert (root / 'work/order.md').read_text().startswith('1. 018-index')
    before = git(root, 'rev-parse', 'HEAD^{tree}')
    call(root, 'protect', phase='final')
    git(root, 'switch', '-qc', 'replay', base)
    git(root, 'commit', '--allow-empty', '-qm', 'advanced')
    onto = head(root)
    pairs = []
    for commit in commits:
        git(root, 'cherry-pick', '--allow-empty', commit)
        pairs.append([commit, head(root)])
    git(root, 'switch', '-C', 'main')
    assert git(root, 'rev-parse', 'HEAD^{tree}') == before
    for mapping in (pairs[:1] + pairs[2:], pairs[::-1], pairs[:-1]):
        with pytest.raises(ValueError):
            call(root, 'replay', onto=onto, pairs=mapping)
    assert call(root, 'replay', onto=onto, pairs=pairs)['expectedTip'] == head(root)


@pytest.mark.parametrize('change', ['none', 'content', 'space', 'index', 'prose', 'hidden', 'closeout'])
def test_replay_after_a_rejected_push(managed, change):
    """A teammate changed the same file and the index; the closeout records are written again."""
    root = managed
    guide = root / 'guide.md'
    guide.write_text(''.join(f'line {n}\n' for n in range(40)))
    git(root, 'add', '.')
    git(root, 'commit', '-qm', 'guide')
    base = head(root)
    advance_to(root, 'landing')

    def commit(message):
        git(root, 'add', '.')
        git(root, 'commit', '-qm', message)

    def land(message):
        prior = head(root)
        commit(message)
        call(root, 'record', parent=prior, tree=tree(root))
        return head(root)

    guide.write_text(guide.read_text().replace('line 35\n', 'line 35 landed\n'))
    (root / 'work/order.md').write_text('1. 018-index\n2. 012-intro\n')
    reindex(root)
    if change == 'prose':
        with (root / 'work/README.md').open('a') as stream:
            stream.write('Keep these instructions.\n')
    landed = land('landing')
    call(root, 'protect', phase='final', proof='exact')
    call(root, 'protect', phase='closeout', gate='passed', command='check', tree=tree(root))
    (root / 'work/record.md').write_text(f'Review: approved {landed}\n')
    closeout = land('closeout')
    call(root, 'protect', phase='publication', proof='exact')
    call(root, 'protect', phase='final')
    git(root, 'switch', '-qC', 'teammate', base)
    guide.write_text('new first line\n' + guide.read_text())
    (root / 'work/0-ideas.md').write_text('- one idea\n')
    reindex(root)
    commit('teammate')
    onto = head(root)
    if change == 'hidden':
        git(root, 'commit', '--allow-empty', '-qm', 'hidden')
    subprocess.run(['git', '-c', 'user.name=Fixture', '-c', 'user.email=test@example.org', 'cherry-pick', '-n', landed],
                   cwd=root, capture_output=True)
    git(root, 'checkout', onto, '--', 'work/README.md')
    reindex(root)
    if change == 'content':
        guide.write_text(guide.read_text().replace('line 35 landed', 'line 35 changed'))
    elif change == 'space':
        guide.write_text(guide.read_text().replace('line 35 landed', 'line 35  landed'))
    elif change == 'index':
        with (root / 'work/README.md').open('a') as stream:
            stream.write('Extra\n')
    git(root, 'cherry-pick', '--quit')
    commit('replayed')
    pairs = [[landed, head(root)]]
    if change == 'closeout':
        git(root, 'cherry-pick', closeout)
        pairs.append([closeout, head(root)])
    git(root, 'switch', '-qC', 'main')
    if change != 'none':
        reason = {'closeout': 'incomplete', 'index': 'index differs', 'prose': 'index differs',
                  'hidden': 'unexpected parent'}.get(change, 'changed replay')
        refused(root, 'replay', reason, onto=onto, pairs=pairs)
        return
    assert call(root, 'replay', onto=onto, pairs=pairs)['expectedTip'] == head(root)

    def patch_id(commit, *paths):
        patch = git(root, 'show', '--format=', '--binary', commit, '--', *paths)
        return subprocess.check_output(['git', 'patch-id', '--stable'], input=patch, cwd=root).split()[0]

    assert patch_id(landed) != patch_id(head(root))
    paths = ('.', ':(exclude)work/README.md')
    assert patch_id(landed, *paths) == patch_id(head(root), *paths)
    subprocess.run([sys.executable, '-I', INDEX_READER, '--check', root / 'work'], check=True, stderr=subprocess.DEVNULL)
    call(root, 'protect', phase='closeout', gate='passed', command='check', tree=tree(root))
    (root / 'work/record.md').write_text(f'Review: approved {pairs[0][1]}\n')
    land('closeout again')
    call(root, 'protect', phase='publication', proof='exact')
    assert call(root, 'release', claims='released', disposition='published') == {'phase': 'idle'}


@pytest.mark.parametrize('crash', ['staged', 'committed', 'extra', 'edited-index'])
def test_interrupted_writer_never_adopts_head(managed, crash):
    root = managed
    state = start(root)
    with pytest.raises(ValueError, match='sample'):
        peer(root, 'rank', crash)
    assert json.loads(status(root).read_text()) == state
    before = head(root), git(root, 'status', '--porcelain')
    with pytest.raises(ValueError, match='phase safe, age .*sample'):
        peer(root, 'line')
    with pytest.raises(ValueError, match='phase safe, age .*sample'):
        call(root, 'protect', phase='mutation')
    assert (head(root), git(root, 'status', '--porcelain')) == before


CONTENDER = Path(__file__).with_name('checkout_contender.py')


@pytest.mark.parametrize('which', ['renew', 'line', 'rank', 'simultaneous'])
def test_real_race(managed, which):
    from contextlib import ExitStack
    import selectors
    import shutil

    if not shutil.which('bun'):
        pytest.skip('Bun FFI required for the race')
    root = managed
    initial = start(root)
    evidence(root, 'renew', nextCheck=initial['nextCheck'] + 100)
    bun = CONCEPTS / 'bc-ready-to-done/tests/fixtures/sequence-coordination/peer.ts'
    with ExitStack() as stack:
        peers = {}
        selector = stack.enter_context(selectors.DefaultSelector())
        for kind in ('renew', 'line', 'rank'):
            command = (['bun', bun, 'rank', HELPER.with_name('sequence_policy.py'), sys.executable]
                       if kind == 'rank' else [sys.executable, CONTENDER, kind, 'race'])
            child = stack.enter_context(subprocess.Popen(command, cwd=root, stdin=subprocess.PIPE,
                                                        stdout=subprocess.PIPE, text=True))
            stack.callback(child.kill)
            selector.register(child.stdout, selectors.EVENT_READ, kind)
            peers[kind] = child

        def reply():
            events = selector.select(15)
            assert events
            key = events[0][0]
            return key.data, key.fileobj.readline().strip()

        for _ in peers:
            assert reply()[1] == 'ready'
        if which in peers:
            print('go', file=peers[which].stdin, flush=True)
            assert reply() == (which, 'held')
        for kind, child in peers.items():
            if kind != which:
                print('go', file=child.stdin, flush=True)
        winner = which
        for _ in range(2 if which in peers else 3):
            kind, answer = reply()
            if answer == 'held':
                assert winner == 'simultaneous'
                winner = kind
            else:
                assert answer == 'busy'
                selector.unregister(peers[kind].stdout)
                assert peers[kind].wait(timeout=10) == 2
        print('finish', file=peers[winner].stdin, flush=True)
        assert peers[winner].wait(timeout=15) == 0
        saved = json.loads(status(root).read_text())
        assert saved['expectedTip'] == head(root)
        assert (head(root) != initial['expectedTip']) == (winner in ('rank', 'line'))
        assert (saved['nextCheck'] != initial['nextCheck']) == (winner == 'renew')
        assert (reader(root)['plan']['steps'][0]['text'] == 'Read reviews') == (winner == 'line')
        assert (root / 'work/order.md').read_text().startswith('1. 018-index') == (winner == 'rank')


@pytest.mark.parametrize('kind', ['line', 'rank', 'renew', 'line-file', 'rank-file'])
@pytest.mark.parametrize('mode', ['before', 'after'])
def test_death_at_replace(managed, kind, mode):
    root = managed
    state = start(root)
    evidence(root, 'renew', nextCheck=state['nextCheck'] + 100)
    result = subprocess.run([sys.executable, CONTENDER, kind, mode], cwd=root)
    assert result.returncode == (31 if mode == 'before' else 32)
    saved = json.loads(status(root).read_text())
    if kind.endswith('-file'):
        assert saved == state and head(root) == state['expectedTip']
        path = root / ('work/order.md' if kind == 'rank-file' else 'work/sequence.md')
        assert bool(git(root, 'diff', '--', str(path))) == (mode == 'after')
    elif kind == 'renew':
        assert saved['nextCheck'] == state['nextCheck'] + (100 if mode == 'after' else 0)
    else:
        assert head(root) != state['expectedTip']
        assert saved == (state if mode == 'before' else dict(state, expectedTip=head(root)))
    if kind in ('line', 'line-file'):
        assert (root / 'work/sequence.md.lock').exists()


@pytest.mark.parametrize('bad', ['symlink', 'replaced', 'status-link', 'hardlink', 'no-manifest', 'stale-phase', 'late'])
def test_uncertain_evidence_blocks_both_writers(managed, bad):
    root = managed
    state = start(root)
    path = status(root)
    lock = path.with_name('write.lock')
    if bad == 'replaced':
        lock.rename(lock.with_suffix('.old'))
        lock.touch()
    elif bad in ('symlink', 'status-link'):
        item = lock if bad == 'symlink' else path
        item.symlink_to(item.rename(item.with_suffix('.old')))
    elif bad == 'hardlink':
        os.link(path, path.with_suffix('.second'))
    elif bad == 'no-manifest':
        Path(state['manifest']).unlink()
    elif bad == 'late':
        path.write_text(json.dumps(dict(state, updated=1, nextCheck=2)))
    else:
        call(root, 'protect', phase='final')
        path.write_text(json.dumps(state))
    for kind in ('rank', 'line'):
        with pytest.raises(ValueError):
            peer(root, kind)
    assert head(root) == state['expectedTip'] and not git(root, 'status', '--porcelain')


@pytest.mark.parametrize('fault', ['short', 'io', 'directory', 'readback'])
def test_status_failure_cannot_open_writers(managed, monkeypatch, fault):
    root = managed
    start(root)
    call(root, 'protect', phase='landing')
    fsync, replace, write = os.fsync, os.replace, os.write

    def fail_sync(fd):
        if stat.S_ISDIR(os.fstat(fd).st_mode) == (fault == 'directory'):
            raise OSError('injected sync failure')
        fsync(fd)

    def corrupt(src, dst):
        replace(src, dst)
        Path(dst).write_bytes(b'{}')

    with monkeypatch.context() as m:
        if fault == 'short':
            # Do not truncate subprocess writes to Git's stdin pipe.
            m.setattr(os, 'write', lambda fd, data: write(fd, data[:-1] if stat.S_ISREG(os.fstat(fd).st_mode) else data))
        elif fault == 'readback':
            m.setattr(os, 'replace', corrupt)
        else:
            m.setattr(os, 'fsync', fail_sync)
        with pytest.raises(ValueError, match='short write of' if fault == 'short' else None):
            call(root, 'reopen', proof='exact', pending=False)
    if fault == 'directory':  # The proof held and both files say safe; a failed sync closes nothing.
        peer(root, 'rank')
        assert call(root, 'renew')['phase'] == 'safe'
        return
    with pytest.raises(ValueError):
        peer(root, 'rank')


def test_local_release_requires_exact_gate_and_claims(managed):
    root = managed
    start(root)
    call(root, 'protect', phase='final')
    with pytest.raises(ValueError):
        call(root, 'protect', phase='closeout', gate='passed', tree='wrong')
    call(root, 'protect', phase='closeout', gate='passed', command='check',
         tree=tree(root))
    with pytest.raises(ValueError):
        call(root, 'release', disposition='local')
    assert call(root, 'release', claims='released', disposition='local') == {'phase': 'idle'}


def test_replica_local_rank_never_unlocks_line(managed):
    root = managed
    (root.parent / 'agent-concepts/settings.json').write_text('{"sequenceMachine":"another"}')
    call(root, 'init', absent=ABSENT)
    peer(root, 'rank')
    with pytest.raises(ValueError):
        peer(root, 'line')
    with pytest.raises(ValueError):
        call(root, 'start', absent=ABSENT)


def test_no_landing_release_after_issue_bookkeeping(managed):
    root = managed
    start(root)
    call(root, 'protect', phase='mutation')
    old = head(root)
    (root / 'work/2-active').mkdir()
    (root / 'work/2-active/linked.md').write_text('Issue: #7\nHeld by: sample\n')
    git(root, 'add', '.')
    git(root, 'commit', '-qm', 'issue-linked claim')
    call(root, 'record', parent=old, tree=tree(root))
    call(root, 'reopen', proof='exact', pending=False)
    with pytest.raises(ValueError):
        call(root, 'release', disposition='no-landings', claims='released')
    call(root, 'protect', phase='mutation')
    old = head(root)
    (root / 'work/2-active/linked.md').write_text('Issue: #7\n')
    git(root, 'commit', '-qam', 'release claim')
    call(root, 'record', parent=old, tree=tree(root))
    call(root, 'reopen', proof='exact', pending=False)
    assert call(root, 'release', disposition='no-landings', claims='released') == {'phase': 'idle'}


def test_early_failure_cannot_skip_to_final(managed):
    root = managed
    start(root)
    call(root, 'protect', phase='early')
    with pytest.raises(ValueError, match='gate'):
        call(root, 'protect', phase='final', gate='failed')
    call(root, 'protect', phase='final', gate='passed', proof='exact', command='check',
         tree=tree(root))


def test_a_changed_manifest_stops_the_save(managed):
    root = managed
    state = start(root)
    helper = runpy.run_path(str(HELPER))
    with pytest.raises(ValueError, match='manifest status disagrees'):
        with helper['locked'](root) as (_, _, check, _):
            with Path(state['manifest']).open('a') as stream:
                stream.write('Checkout result: {"phase":"final"}\n')
            check()


def test_ignored_abandoned_sibling_prevents_rank(managed):
    root = managed
    start(root)
    (root / '.git/info/exclude').write_text('work/sequence.md.lock\n')
    lock = root / 'work/sequence.md.lock'
    lock.write_bytes(b'unknown')
    with pytest.raises(ValueError, match='sibling'):
        peer(root, 'rank')
    assert lock.read_bytes() == b'unknown'


def test_early_end_reconciles_every_save_before_final(managed):
    root = managed
    start(root)
    call(root, 'protect', phase='landing')
    prior = head(root)
    git(root, 'commit', '--allow-empty', '-qm', 'landing')
    call(root, 'record', parent=prior, tree=tree(root))
    with pytest.raises(ValueError, match='proof'):
        call(root, 'protect', phase='early')
    call(root, 'protect', phase='early', proof='exact')
    call(root, 'reopen', proof='exact', pending=False, gate='passed', command='check',
         tree=tree(root))
    peer(root, 'rank')
    call(root, 'renew')
    with pytest.raises(ValueError, match='intervening'):
        call(root, 'protect', phase='final')
    with pytest.raises(ValueError, match='final gate'):
        call(root, 'release', intervening=[head(root)], claims='released', disposition='no-landings')
    final = call(root, 'protect', phase='final', intervening=[head(root)])
    assert final['phase'] == 'final' and final['expectedTip'] == head(root)


def test_forged_landing_tip(managed):
    advance_to(managed, 'landing')
    git(managed, 'commit', '--allow-empty', '-qm', 'unrecorded')
    path = status(managed)
    path.write_text(json.dumps(dict(json.loads(path.read_text()), expectedTip=head(managed))))
    refused(managed, 'reopen', 'manifest status disagrees', proof='exact', pending=False)


@pytest.mark.parametrize('bad', ['pre-save', 'action', 'copy'])
def test_renew_needs_current_evidence(managed, bad):
    start(managed)
    path = evidence(managed, 'protect', phase='mutation') if bad == 'action' else evidence(managed, 'renew')
    if bad == 'pre-save':
        peer(managed, 'line')
    elif bad == 'copy':
        copy = path.with_suffix('.copy')
        copy.write_bytes(path.read_bytes())
        path = copy
    before = status(managed).read_bytes()
    with pytest.raises(ValueError, match='wrong manifest' if bad == 'copy' else 'action or baseline'):
        runpy.run_path(str(HELPER))['transition'](managed, 'renew', path)
    assert status(managed).read_bytes() == before


def test_replaced_status_during_transaction(managed):
    start(managed)
    path = status(managed)
    with pytest.raises(ValueError, match='status changed'):
        with runpy.run_path(str(HELPER))['locked'](managed) as (_, _, check, _):
            moved = path.rename(path.with_suffix('.old'))
            path.write_bytes(moved.read_bytes())
            check()


def test_save_cannot_hide_commit_and_revert(managed):
    start(managed)
    (managed / 'extra').touch()
    git(managed, 'add', 'extra')
    git(managed, 'commit', '-qm', 'outside')
    git(managed, 'revert', '--no-edit', 'HEAD')
    path = status(managed)
    path.write_text(json.dumps(dict(json.loads(path.read_text()), expectedTip=head(managed))))
    peer(managed, 'line')
    refused(managed, 'protect', 'unexpected parent', phase='landing', intervening=[head(managed)])


def test_inspect_after_outside_movement_in_safe(managed):
    start(managed)
    git(managed, 'commit', '--allow-empty', '-qm', 'outside')
    result = subprocess.run([sys.executable, '-I', HELPER, managed, 'inspect'], capture_output=True)
    assert result.returncode and b'unexpected HEAD' in result.stderr and not result.stdout


@pytest.mark.parametrize('change,reason', [('routing', 'authority changed'), ('dirty', 'dirty checkout'),
                                           ('contents', 'status changed')])
def test_recheck_before_publish(managed, change, reason):
    start(managed)
    path = status(managed)
    with pytest.raises(ValueError, match=reason):
        with runpy.run_path(str(HELPER))['locked'](managed, local_rank=True) as (state, _, _, publish):
            if change == 'routing':
                (managed.parent / 'agent-concepts/settings.json').write_text('{"sequenceMachine":"another"}')
            elif change == 'dirty':
                (managed / 'draft').touch()
            else:
                path.write_text(json.dumps(dict(state, phase='landing')))
            publish(state)


def test_changed_request_during_renew(managed, monkeypatch):
    start(managed)
    helper = runpy.run_path(str(HELPER))
    manifest = evidence(managed, 'renew')

    def change(*args):
        evidence(managed, 'renew', nextCheck=int(time.time()) + 900)
        return helper['advance'](*args)

    monkeypatch.setitem(helper['transition'].__globals__, 'advance', change)
    with pytest.raises(ValueError, match='manifest changed'):
        helper['transition'](managed, 'renew', manifest)


def test_rank_cannot_move_ignored_submodule(managed):
    (managed / '.gitmodules').write_text('[submodule "s"]\n path = s\n ignore = all\n')
    git(managed, 'add', '.gitmodules')
    git(managed, 'update-index', '--add', '--cacheinfo', '160000', head(managed), 's')
    git(managed, 'commit', '-qm', 'submodule')
    parent = head(managed)
    (managed / 'work/order.md').write_text('1. 018-index\n2. 012-intro\n')
    git(managed, 'add', 'work/order.md')
    git(managed, 'update-index', '--cacheinfo', '160000', parent, 's')
    git(managed, 'commit', '-qm', 'rank and move')
    with pytest.raises(ValueError, match='unexpected peer paths'):
        runpy.run_path(str(HELPER))['verify_peer'](managed, parent, head(managed))


@pytest.mark.parametrize('bad', ['extra', 'phase', 'number', 'empty', 'tip', 'tip-type', 'branch',
                                 'updated-type', 'deadline-type', 'zero', 'future'])
def test_invalid_live_status(managed, bad):
    state = start(managed)
    now = state['updated']
    change = {'extra': dict(extra=True), 'phase': dict(phase='unknown'), 'number': dict(run=1),
              'empty': dict(run=''), 'tip': dict(expectedTip='HEAD'), 'tip-type': dict(expectedTip=123),
              'branch': dict(branch='other'), 'updated-type': dict(updated=float(now)),
              'deadline-type': dict(nextCheck=float(now + 600)), 'zero': dict(updated=0),
              'future': dict(updated=now + 300)}[bad]
    status(managed).write_text(json.dumps(state | change))
    with pytest.raises(ValueError, match='missed check-in' if 'updated' in change or 'nextCheck' in change else 'invalid status'):
        peer(managed, 'rank')


@pytest.mark.parametrize('bad', ['owner', 'pid-type', 'pid-range', 'no-result', 'result', 'tip', 'first'])
def test_invalid_run_history(managed, bad):
    state = start(managed)
    manifest = Path(state['manifest'])
    helper = runpy.run_path(str(HELPER))
    owner, history = helper['recorded'](manifest)
    if bad == 'owner':
        owner = []
    elif bad.startswith('pid'):
        owner['pid'] = 1 if bad == 'pid-range' else str(os.getpid())
    elif bad == 'no-result':
        history.clear()
    elif bad == 'result':
        history.append([])
    elif bad == 'tip':
        history[0]['tip'] = 'HEAD'
    else:
        history[0]['action'] = 'renew'
    helper['append'](manifest, [('owner', owner)] + [('result', r) for r in history])
    reason = 'invalid owner' if bad in ('owner', 'pid-type', 'pid-range') else 'manifest status disagrees'
    with pytest.raises(ValueError, match=reason):
        peer(managed, 'rank')


def test_unusable_process_identity(monkeypatch):
    helper = runpy.run_path(str(HELPER))
    monkeypatch.setattr(subprocess, 'check_output', lambda *args, **kwargs: '')
    with pytest.raises(ValueError, match='birth unavailable'):
        helper['process'](os.getpid())


@pytest.mark.parametrize('state', ['Z', 'X'])
def test_an_exited_driver_is_never_recorded(managed, monkeypatch, state):
    root = managed
    call(root, 'init', absent=ABSENT)
    lookup = subprocess.check_output

    def exited(args, **kw):
        if args[0] == 'ps' and 'lstart=' in args:
            return state + ' birth'
        return lookup(args, **kw)

    monkeypatch.setattr(subprocess, 'check_output', exited)
    refused(root, 'start', 'driver exited', absent=ABSENT)
    assert json.loads(status(root).read_text()) == {'phase': 'idle'}


@pytest.mark.parametrize('text,reason', [('', 'missing manifest'), ('Checkout: []', 'action or baseline'),
                                         ('Checkout: {"action":"init","root":"other","tip":"tip"}', 'action or baseline')],
                         ids=['no-event', 'not-object', 'bad-root'])
def test_invalid_manifest_request(tmp_path, text, reason):
    path = tmp_path / 'manifest'
    path.write_text(text)
    with pytest.raises(ValueError, match=reason):
        runpy.run_path(str(HELPER))['event_for'](tmp_path, path, 'init', 'tip')


@pytest.mark.parametrize('bad', ['redirect', 'fifo'])
def test_unsafe_evidence_path(tmp_path, bad):
    alias = tmp_path / 'alias'
    alias.symlink_to(tmp_path, target_is_directory=True)
    path = tmp_path / 'file'
    if bad == 'redirect':
        path.touch()
        path = alias / 'file'
    else:
        os.mkfifo(path)
    with pytest.raises(ValueError, match='unsafe file identity'):
        runpy.run_path(str(HELPER))['regular'](path)


@pytest.mark.parametrize('bad,reason', [('directory', 'redirected checkout lock'), ('status', 'existing checkout evidence'),
                                        ('dirty', 'dirty checkout')])
def test_setup_preflight(managed, bad, reason):
    folder = status(managed).parent
    if bad == 'directory':
        folder.symlink_to(folder.rename(folder.with_name('redirected')), target_is_directory=True)
    elif bad == 'status':
        status(managed).write_text('{}')
    else:
        (managed / 'draft').touch()
    refused(managed, 'init', reason, absent=ABSENT)
    assert not (folder / 'write.lock').exists()


def test_setup_refuses_status_that_appears_under_lock(managed):
    helper = runpy.run_path(str(HELPER))
    with pytest.raises(ValueError, match='unexpected status'):
        with helper['locked'](managed, evidence(managed, 'init', absent=ABSENT)) as (_, _, _, publish):
            status(managed).write_text('{}')
            publish({'phase': 'idle'})


@pytest.mark.parametrize('cut', ['write', 'fsync', 'replace', 'renamed'])
@pytest.mark.parametrize('target', ['pin', 'status'])
def test_interrupted_setup_can_be_finished(managed, monkeypatch, target, cut):
    root = managed
    name = 'renamed' if cut == 'renamed' else cut
    real = os.replace if name == 'renamed' else getattr(os, name)
    pin = status(root).with_name('write.identity')

    def die(*args):
        if name == 'write' and not stat.S_ISREG(os.fstat(args[0]).st_mode) or target == 'status' and not pin.exists():
            return real(*args)
        if name == 'renamed':
            real(*args)
        raise KeyboardInterrupt

    with monkeypatch.context() as m, pytest.raises(KeyboardInterrupt):
        m.setattr(os, 'replace' if name == 'renamed' else name, die)
        call(root, 'init', absent=ABSENT)
    remedy = 'recover the original run' if pin.exists() else 'no checkout status; use authorized setup'
    if not status(root).exists():
        refused(root, 'renew', remedy)
    with pytest.raises(ValueError):
        call(root, 'init')
    if not pin.exists():
        call(root, 'init', absent=ABSENT)
    elif not status(root).exists():
        call(root, 'restore', absent=ABSENT, authorized=True)
    call(root, 'start', absent=ABSENT)
    peer(root, 'rank')


@pytest.mark.parametrize('damage', ['bytes', 'hardlink', 'symlink'])
def test_setup_never_adopts_a_damaged_lock(managed, damage):
    lock = status(managed).with_name('write.lock')
    if damage == 'bytes':
        lock.write_bytes(b'!')
    else:
        other = lock.with_name('other')
        other.touch()
        lock.symlink_to(other) if damage == 'symlink' else os.link(other, lock)
    with pytest.raises(ValueError):
        call(managed, 'init', absent=ABSENT)
    assert not lock.with_name('write.identity').exists() and not status(managed).exists()


@pytest.mark.parametrize('shift', [-2, -1, 1, 2**40])
def test_device_number_may_change_at_reboot(managed, shift):
    """Some filesystems number their devices again at every boot; the inode stays."""
    call(managed, 'init', absent=ABSENT)
    pin = status(managed).with_name('write.identity')
    recorded, inode = pin.read_text().split(':')
    device = abs(int(recorded) + shift)
    pin.write_text(f'{device}:{inode}')
    peer(managed, 'rank')
    call(managed, 'start', absent=ABSENT)
    assert pin.read_text() == f'{device}:{inode}'


@pytest.mark.parametrize('change', [
    lambda dev, ino: f'{dev}:{int(ino) + 1}\n', lambda dev, ino: f'{dev}:1{ino}\n', lambda dev, ino: f'{ino}\n',
    lambda dev, ino: f'{dev}:{ino}', lambda dev, ino: f'x:{ino}\n', lambda dev, ino: f':{ino}\n', lambda dev, ino: ''])
def test_any_other_identity_drift_is_refused(managed, change):
    call(managed, 'init', absent=ABSENT)
    pin = status(managed).with_name('write.identity')
    pin.write_text(change(*pin.read_text().strip().split(':')))
    with pytest.raises(ValueError, match='lock replaced or damaged'):
        peer(managed, 'rank')
    refused(managed, 'start', 'lock replaced or damaged', absent=ABSENT)


@pytest.mark.parametrize('when', ['before', 'after'])
def test_lock_replaced_during_transaction(managed, when):
    start(managed)
    path = status(managed).with_name('write.lock')
    with pytest.raises(ValueError, match='lock replaced'):
        with runpy.run_path(str(HELPER))['locked'](managed) as (_, _, check, _):
            path.rename(path.with_suffix('.old'))
            path.touch()
            if when == 'before':
                check()
                pytest.fail('check accepted a replacement lock')


@pytest.mark.parametrize('fault', ['temp-inode', 'temp-bytes', 'status-inode'])
def test_persist_detects_interference(tmp_path, monkeypatch, fault):
    helper = runpy.run_path(str(HELPER))
    path = tmp_path / 'status'
    replace = os.replace

    def check():
        temp, = tmp_path.glob('.status-*')
        if fault == 'temp-inode':
            temp.write_bytes(temp.rename(tmp_path / 'old').read_bytes())
        elif fault == 'temp-bytes':
            temp.write_bytes(b'{}')

    def swap(src, dst):
        replace(src, dst)
        if fault == 'status-inode':
            dst.write_bytes(dst.rename(tmp_path / 'old').read_bytes())

    monkeypatch.setattr(os, 'replace', swap)
    reason = 'status readback' if fault == 'status-inode' else 'temp changed'
    with pytest.raises(ValueError, match=reason):
        helper['persist'](path, {'phase': 'idle'}, check)
    assert path.exists() == (fault == 'status-inode')


def test_unreadable_claims_are_not_empty(managed):
    with pytest.raises(ValueError, match='cannot read claims'):
        runpy.run_path(str(HELPER))['claims'](managed, 'unknown-revision')


@pytest.mark.parametrize('run', [42, ''], ids=['42', 'empty'])
def test_invalid_run_name(managed, run):
    call(managed, 'init', absent=ABSENT)
    refused(managed, 'start', 'missing run', absent=ABSENT, run=run)


def test_idle_has_no_manifest_to_renew(managed):
    call(managed, 'init', absent=ABSENT)
    refused(managed, 'renew', 'wrong manifest')


def test_rank_requires_enrollment(managed):
    call(managed, 'init', absent=ABSENT)
    status(managed).with_name('checkout.json').unlink()
    with pytest.raises(ValueError):
        peer(managed, 'rank')


def test_dirty_before_transaction(managed):
    start(managed)
    (managed / 'draft').touch()
    with pytest.raises(ValueError, match='dirty checkout'):
        with runpy.run_path(str(HELPER))['locked'](managed):
            pytest.fail('dirty checkout admitted')


def test_peer_requires_full_commit_id(managed):
    parent = head(managed)
    git(managed, 'commit', '--allow-empty', '-qm', 'example')
    with pytest.raises(ValueError, match='unexpected parent'):
        runpy.run_path(str(HELPER))['verify_peer'](managed, parent, 'HEAD')


def test_line_cannot_include_even_a_regenerated_index(managed):
    (managed / 'work/README.md').write_text('# Work\n<!-- work-index:start --><!-- work-index:end -->\n')
    git(managed, 'commit', '-qam', 'stale table')
    parent = head(managed)
    reindex(managed)
    (managed / 'work/sequence.md').write_text('new line\n')
    git(managed, 'commit', '-qam', 'line and table')
    with pytest.raises(ValueError, match='unexpected peer paths'):
        runpy.run_path(str(HELPER))['verify_peer'](managed, parent, head(managed))


def test_failed_reader_even_when_index_matches(managed, monkeypatch):
    helper = runpy.run_path(str(HELPER))
    monkeypatch.setattr(sys, 'executable', 'false')
    with pytest.raises(ValueError, match='index differs'):
        helper['verify_index'](managed, 'HEAD', 'HEAD')


def test_merge_tree_failure_is_not_an_empty_diff(managed, monkeypatch):
    base = head(managed)
    git(managed, 'commit', '--allow-empty', '-qm', 'example')
    tip = head(managed)
    run = subprocess.run

    def fail(args, **kwargs):
        if 'merge-tree' in args:
            return subprocess.CompletedProcess(args, 128, stdout='')
        return run(args, **kwargs)

    monkeypatch.setattr(subprocess, 'run', fail)
    with pytest.raises(ValueError, match='replay proof needs Git'):
        runpy.run_path(str(HELPER))['verify_replay'](managed, base, tip, base, tip)


@pytest.mark.parametrize('flag', ['assume-unchanged', 'skip-worktree'])
@pytest.mark.parametrize('edit', [False, True])
def test_hidden_files_block_managed_writers(managed, flag, edit):
    start(managed)
    path = 'work/0-ideas.md'
    git(managed, 'update-index', '--' + flag, path)
    if edit:
        (managed / path).write_text('unreviewed\n')
    assert not git(managed, 'status', '--porcelain')
    with pytest.raises(ValueError) as error:
        peer(managed, 'rank')
    assert path in str(error.value) and '--no-' + flag in str(error.value)


def test_first_rank_regeneration_replays_over_crlf_index(managed):
    index = managed / 'work/README.md'
    index.write_bytes(index.read_bytes().replace(b'\n', b'\r\n'))
    git(managed, 'commit', '-qam', 'CRLF index')
    base = head(managed)
    start(managed)
    peer(managed, 'rank')
    assert b'\r\n' not in index.read_bytes()
    runpy.run_path(str(HELPER))['verify_replay'](managed, base, head(managed), base, head(managed))
