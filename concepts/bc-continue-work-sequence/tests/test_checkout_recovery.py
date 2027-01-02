"""Recovery uses the same durable manifest and real Git histories as a delivery."""
import json
import os
import shutil
import subprocess
import sys

import pytest

from test_checkout_status import (ABSENT, HELPER, call, evidence, git, head, managed,
                                  peer, project, refused, start, status, tree)


def recovery(root):
    return dict(worktrees=git(root, 'worktree', 'list', '--porcelain').decode().strip(),
                claims=[], records=[], gate='none', jobs='settled', proof='exact')


def orphan(root, phase):
    subprocess.run([sys.executable, '-c',
                    'from test_checkout_status import Path, advance_to; import sys; '
                    'advance_to(Path(sys.argv[1]), sys.argv[2])', root, phase],
                   cwd=HELPER.parents[2] / 'bc-continue-work-sequence/tests', check=True)


@pytest.mark.parametrize('phase', ['safe', 'mutation', 'landing', 'early', 'final', 'closeout', 'publication'])
def test_recovery_keeps_phase_and_evidence(managed, phase):
    root = managed
    orphan(root, phase)
    manifest = root.parent / 'manifest.md'
    prior = manifest.read_bytes()
    facts = recovery(root)
    if phase in ('early', 'final'):
        facts['gate'] = 'failed'
    if phase in ('closeout', 'publication'):
        facts['gate'] = 'passed'
    with pytest.raises(ValueError):
        peer(root, 'rank')
    state = call(root, 'recover', **facts)
    assert state['phase'] == phase and manifest.read_bytes().startswith(prior)
    assert call(root, 'renew')['phase'] == phase
    git(root, 'commit', '--allow-empty', '-qm', 'outside')
    refused(root, 'recover', 'unexpected HEAD', **dict(facts, worktrees=recovery(root)['worktrees']))
    assert json.loads(status(root).read_text())['expectedTip'] == state['expectedTip']


def test_failed_final_recovery_and_fix(managed):
    root = managed
    orphan(root, 'final')
    prior = head(root)
    gate = ['git', 'show', 'HEAD:reviewed']
    assert subprocess.run(gate, cwd=root).returncode != 0
    facts = dict(recovery(root), gate='failed')
    call(root, 'recover', **facts)
    refused(root, 'release', 'release incomplete', claims='released', disposition='local')
    (root / 'reviewed').write_text('fix\n')
    git(root, 'add', 'reviewed')
    git(root, 'commit', '-qm', 'reviewed repair')
    facts.update(worktrees=recovery(root)['worktrees'], interrupted='record', parent=prior, tree=tree(root))
    assert call(root, 'recover', **facts)['phase'] == 'final'
    assert subprocess.check_output(gate, cwd=root) == b'fix\n'
    call(root, 'protect', phase='closeout', gate='passed', command=' '.join(gate), tree=tree(root))
    assert call(root, 'release', claims='released', disposition='local') == {'phase': 'idle'}


@pytest.mark.parametrize('phase', ['mutation', 'final'])
def test_recover_rewritten_chain(managed, phase, monkeypatch):
    root = managed
    start(root)
    base = head(root)
    commits = []
    for kind in ('rank', 'line'):
        peer(root, kind)
        commits.append(head(root))
    call(root, 'protect', phase=phase, intervening=commits)
    git(root, 'switch', '-qc', 'target', base)
    git(root, 'commit', '--allow-empty', '-qm', 'advance')
    onto = head(root)
    pairs = []
    for commit in commits:
        git(root, 'cherry-pick', commit)
        pairs.append([commit, head(root)])
    git(root, 'switch', '-C', 'main')
    facts = dict(recovery(root), interrupted='replay', gate='pending' if phase == 'final' else 'none')
    refused(root, 'recover', 'incomplete replay', **facts, onto=onto, pairs=pairs[:-1])
    if phase == 'final':
        # The proved replay receipt, not a second request, fixes the tip.
        with monkeypatch.context() as m:
            m.setattr(os, 'replace', lambda *_: (_ for _ in ()).throw(OSError('stopped')))
            refused(root, 'replay', 'stopped', onto=onto, pairs=pairs)
        facts.pop('interrupted')
        assert json.loads(status(root).read_bytes())['expectedTip'] == commits[-1]
    else:
        facts.update(onto=onto, pairs=pairs)
    result = call(root, 'recover', **facts)
    assert result['phase'] == phase and result['expectedTip'] == head(root)


def test_recover_interrupted_peer_then_end(managed):
    root = managed
    start(root)
    before = status(root).read_bytes()
    draft = (root / 'work/sequence.md').read_bytes().replace(b'Read handoffs', b'Read reviews')
    blob = subprocess.check_output(['git', 'hash-object', '--stdin'], input=draft, cwd=root).decode().strip()
    with pytest.raises(ValueError) as crash:
        peer(root, 'line', crash='committed')
    assert isinstance(crash.value.__cause__, InterruptedError)
    assert status(root).read_bytes() == before
    facts = dict(recovery(root), intervening=[head(root)])
    lock = root / 'work/sequence.md.lock'
    refused(root, 'recover', 'sibling lock', **facts)
    # The fixture owns the interrupted writer. Reconcile its exact bytes before manual removal.
    assert lock.is_file() and (root / 'work/sequence.md').read_bytes() == draft
    assert not git(root, 'diff', '--cached', '--name-only')
    lock.unlink()
    refused(root, 'recover', 'intended peer', **facts)
    facts.update(saved=dict(kind='line', blob=blob))
    assert call(root, 'recover', **facts)['expectedTip'] == head(root)
    assert call(root, 'release', disposition='no-landings', claims='released') == {'phase': 'idle'}


def test_abandoned_mutation_needs_all_setup_evidence(managed):
    root = managed
    orphan(root, 'mutation')
    facts = dict(recovery(root), authorized=True, absent=ABSENT)
    for key in ('claims', 'worktrees', 'records', 'gate', 'jobs', 'proof', 'authorized'):
        refused(root, 'restore', 'reconcile|authorization', **dict(facts, **{key: None}))
    for witness in ABSENT:
        refused(root, 'restore', 'outstanding', **dict(facts, absent=[x for x in ABSENT if x != witness]))
    assert call(root, 'restore', **facts) == {'phase': 'idle'}
    refused(root, 'recover', 'original manifest', **recovery(root))


def test_receipt_before_status_replacement(managed, monkeypatch):
    root = managed
    start(root)
    with monkeypatch.context() as m:
        m.setattr(os, 'replace', lambda *_: (_ for _ in ()).throw(OSError('stopped')))
        refused(root, 'protect', 'stopped', phase='final')
    with pytest.raises(ValueError):
        peer(root, 'line')
    facts = dict(recovery(root), gate='pending')
    assert call(root, 'recover', **facts)['phase'] == 'final'
    refused(root, 'restore', 'driver still present', **facts, authorized=True, absent=ABSENT)
    with pytest.raises(ValueError):
        peer(root, 'rank')


def test_peer_uses_successor_not_dead_driver(managed):
    if not shutil.which('bun'):
        pytest.skip('Bun FFI required for rank peer')
    root = managed
    orphan(root, 'safe')
    initial = call(root, 'recover', **recovery(root))
    peer_script = HELPER.parents[2] / 'bc-ready-to-done/tests/fixtures/sequence-coordination/peer.ts'
    subprocess.run(['bun', peer_script, 'rank', HELPER.with_name('sequence_policy.py'), sys.executable],
                   cwd=root, input=b'go\nfinish\n', check=True, timeout=15)
    assert head(root) != initial['expectedTip']
    assert call(root, 'protect', phase='mutation', intervening=[head(root)])['expectedTip'] == head(root)


def test_interrupted_checkpoint_identifies_writer(project):
    from test_checkpoint import SCRIPT, cli, request
    args = request(project)
    child = subprocess.run([sys.executable, '-c', '''
import json, os, runpy, sys
from pathlib import Path
os.replace = lambda *_: os._exit(31)
runpy.run_path(sys.argv[1])['checkpoint'](Path(sys.argv[2]), json.load(sys.stdin))
''', SCRIPT, project], input=json.dumps(args), text=True)
    assert child.returncode == 31
    lock = project / 'work/sequence.md.lock'
    writer = lock.read_text()
    assert writer.startswith('checkpoint pid=')
    retry = cli(project, args)
    assert retry.returncode and 'sequence.md.lock' in retry.stderr
    assert lock.read_text() == writer


@pytest.mark.parametrize('phase', ['mutation', 'landing', 'early', 'final', 'closeout', 'publication', 'safe', 'idle'])
def test_unpublished_transition_cannot_be_downgraded(managed, phase, monkeypatch):
    root = managed
    start(root)
    action, args = 'protect', dict(phase=phase)
    if phase in ('closeout', 'publication', 'idle'):
        call(root, 'protect', phase='final')
        gate = dict(gate='passed', command='check', tree=tree(root))
        if phase == 'closeout':
            args.update(gate)
        else:
            call(root, 'protect', phase='closeout', **gate)
            if phase == 'publication':
                args.update(proof='exact')
            else:
                action, args = 'release', dict(disposition='local', claims='released')
    if phase == 'safe':
        call(root, 'protect', phase='mutation')
        action, args = 'reopen', dict(proof='exact', pending=False)
    prior = status(root).read_bytes()
    with monkeypatch.context() as m:
        m.setattr(os, 'replace', lambda *_: (_ for _ in ()).throw(OSError('stopped')))
        refused(root, action, 'stopped', **args)
    assert status(root).read_bytes() == prior
    facts = recovery(root)
    if phase in ('early', 'final'):
        facts.update(gate='pending')
    if phase in ('closeout', 'publication'):
        facts.update(gate='passed')
    refused(root, 'recover', 'previous driver still present', pid=os.getppid(), **facts)
    if phase == 'idle':
        call(root, 'recover', **facts)
        assert json.loads(status(root).read_bytes()) == {'phase': 'idle'}
    else:
        assert call(root, 'recover', **facts)['phase'] == phase


def test_recovery_rejects_damaged_owner_and_status(managed):
    root = managed
    orphan(root, 'safe')
    old = status(root).read_text()
    status(root).write_text(json.dumps(dict(json.loads(old), branch='other')))
    refused(root, 'recover', 'invalid status', **recovery(root))
    status(root).write_text(old)
    manifest = root.parent / 'manifest.md'
    manifest.write_text(manifest.read_text().replace('"birth":', '"missing":'))
    refused(root, 'recover', 'invalid owner', **recovery(root))


@pytest.mark.parametrize('bad,reason', [
    ('no-owner', 'invalid succession'), ('successor-root', 'invalid succession'),
    ('successor-run', 'invalid succession'), ('birth-type', 'invalid owner birth'),
    ('birth-blank', 'invalid owner birth'), ('owner-root', 'wrong run'), ('owner-run', 'wrong run'),
    ('state-run', 'wrong run'), ('event-run', 'wrong run'), ('no-results', 'manifest status disagrees'),
    ('first', 'invalid checkout receipts'), ('shape', 'invalid checkout receipt'),
    ('tip', 'invalid checkout receipt'), ('phase', 'invalid receipt phase'),
    ('action', 'invalid checkout receipts'),
    ('terminal', 'invalid terminal receipt'), ('window', 'setup authorization'),
    ('interrupted', 'unknown interrupted operation'), ('ancestry', 'not owner process'),
])
def test_recovery_provenance(managed, bad, reason):
    root = managed
    state = start(root)
    path = root.parent / 'manifest.md'
    lines = path.read_text().splitlines()
    owner_line = next(line for line in lines if line.startswith('Checkout owner: '))
    result_line = next(line for line in lines if line.startswith('Checkout result: '))
    owner = json.loads(owner_line[16:])
    receipt = json.loads(result_line[17:])
    args = recovery(root)
    if bad == 'no-owner' or bad.startswith('successor'):
        if bad == 'no-owner':
            lines.remove(owner_line)
        else:
            owner[bad.split('-')[1]] = 'another'
        lines.append('Checkout successor: ' + json.dumps(owner))
    elif bad.startswith(('birth', 'owner')):
        if bad.startswith('birth'):
            owner['birth'] = 1 if bad == 'birth-type' else ' '
        else:
            owner[bad.split('-')[1]] = 'another'
        lines[lines.index(owner_line)] = 'Checkout owner: ' + json.dumps(owner)
    elif bad == 'no-results':
        lines.remove(result_line)
    elif bad == 'state-run':
        status(root).write_text(json.dumps(dict(state, run='another')))
    elif bad == 'window':
        status(root).write_text(json.dumps(dict(state, nextCheck=state['updated'] - 1)))
    elif bad == 'event-run':
        args.update(run='another')
    elif bad == 'ancestry':
        args.update(pid=2147483647)
    elif bad == 'interrupted':
        git(root, 'commit', '--allow-empty', '-qm', 'unknown')
        args.update(recovery(root), interrupted='renew')
    else:
        if bad == 'first':
            lines = [line.replace('"start"', '"renew"') for line in lines]
        elif bad == 'tip':
            lines = [line.replace(head(root), 'short') for line in lines]
        else:
            if bad == 'shape':
                receipt = []
            elif bad == 'action':
                receipt.update(action='renew')
            else:
                receipt.update(phase='idle' if bad == 'terminal' else 'unknown')
            lines[lines.index(result_line)] = 'Checkout result: ' + json.dumps(receipt)
    path.write_text('\n'.join(lines) + '\n')
    before = status(root).read_bytes()
    refused(root, 'recover', reason, **args)
    assert status(root).read_bytes() == before


@pytest.mark.parametrize('phase', ['early', 'final', 'closeout', 'publication'])
def test_gate_disposition(managed, phase):
    root = managed
    orphan(root, phase)
    before = status(root).read_bytes()
    for gate in (['none', None] if phase in ('early', 'final') else ['failed', 'pending']):
        refused(root, 'recover', 'gate evidence', **dict(recovery(root), gate=gate))
        assert status(root).read_bytes() == before


@pytest.mark.parametrize('bad,reason', [
    ('truthy', 'authorization'), ('live', 'driver still present'), ('tip', 'unexpected HEAD'),
    ('claim', 'outstanding local claims'), ('worktree', 'worktree'), ('records', 'recorded commits'),
    ('landing', 'protected history'), ('early', 'protected history'), ('expected', 'expected tip'),
])
def test_abandoned_run_guards(managed, bad, reason):
    root = managed
    if bad == 'live':
        start(root)
    else:
        subprocess.run([sys.executable, '-c', '''
from test_checkout_status import Path, start, call, head, tree, git
import sys
root, case = Path(sys.argv[1]), sys.argv[2]
start(root)
if case in ('landing', 'early'):
    call(root, 'protect', phase=case)
    call(root, 'reopen', proof='exact', pending=False, gate='passed', command='check', tree=tree(root))
if case in ('records', 'claim'):
    call(root, 'protect', phase='mutation')
    if case == 'claim':
        item = root / 'work/2-active/101-demo.md'
        item.parent.mkdir(exist_ok=True)
        item.write_text('Held by: local\\n')
        git(root, 'add', '.')
    parent = head(root)
    git(root, 'commit', '--allow-empty', '-qm', case)
    call(root, 'record', parent=parent, tree=tree(root))
''', root, bad], cwd=HELPER.parents[2] / 'bc-continue-work-sequence/tests', check=True)
    if bad == 'tip':
        git(root, 'commit', '--allow-empty', '-qm', 'outside')
    if bad == 'worktree':
        git(root, 'worktree', 'add', '--detach', str(root.parent / 'keep'))
    if bad == 'expected':
        state = json.loads(status(root).read_bytes())
        status(root).write_text(json.dumps(dict(state, expectedTip='0' * 40)))
    proof = dict(recovery(root), authorized=1 if bad == 'truthy' else True, absent=ABSENT)
    if bad in ('records', 'claim'):
        proof['records'] = [head(root)]
    if bad == 'claim':
        proof['claims'] = [['work/2-active/101-demo.md', 'Held by: local']]
    before = status(root).read_bytes()
    refused(root, 'restore', reason, **proof)
    assert status(root).read_bytes() == before


@pytest.mark.parametrize('action,args', [('record', dict(parent='x')), ('record', dict(tree='x')),
                                         ('replay', dict(onto='x')), ('replay', dict(pairs=[]))])
def test_interrupted_operation_needs_its_evidence(managed, action, args):
    root = managed
    start(root)
    call(root, 'protect', phase='mutation')
    git(root, 'commit', '--allow-empty', '-qm', 'change')
    before = status(root).read_bytes()
    refused(root, 'recover', f'supply {action} evidence', interrupted=action, **recovery(root), **args)
    assert status(root).read_bytes() == before


@pytest.mark.parametrize('bad', ['kind', 'blob', 'last', 'omitted'])
def test_recovery_proves_saves(managed, bad):
    root = managed
    start(root)
    old = head(root)
    if bad == 'omitted':
        peer(root, 'rank')
        refused(root, 'recover', 'intervening saves', **recovery(root))
        return
    with pytest.raises(ValueError):
        peer(root, 'rank', crash='committed')
    before = status(root).read_bytes()
    blob = git(root, 'rev-parse', 'HEAD:work/order.md').decode().strip()
    saved = dict(kind='line' if bad == 'kind' else 'rank', blob=old if bad == 'blob' else blob)
    refused(root, 'recover', 'unexpected HEAD' if bad == 'last' else 'intended peer',
            **recovery(root), intervening=[old if bad == 'last' else head(root)], saved=saved)
    assert status(root).read_bytes() == before


@pytest.mark.parametrize('file', ['status', 'manifest'])
@pytest.mark.parametrize('change', ['inode', 'bytes', 'link'])
def test_recovery_rechecks_sources(managed, monkeypatch, file, change):
    root = managed
    start(root)
    target = status(root) if file == 'status' else root.parent / 'manifest.md'
    alternate = root.parent / 'other'
    sync = os.fsync

    def interfere(fd):
        monkeypatch.setattr(os, 'fsync', sync)
        sync(fd)
        if change == 'inode':
            target.write_bytes(target.rename(alternate).read_bytes())
        elif change == 'bytes':
            target.write_bytes(target.read_bytes() + b' ')
        else:
            os.link(target, alternate)

    monkeypatch.setattr(os, 'fsync', interfere)
    refused(root, 'recover', 'unsafe file identity' if change == 'link' else file + ' changed', **recovery(root))
    assert 'Checkout successor:' not in (root.parent / 'manifest.md').read_text()


def test_cannot_invent_replay_at_recorded_tip(managed):
    root = managed
    start(root)
    call(root, 'protect', phase='mutation')
    before = status(root).read_bytes()
    refused(root, 'recover', 'already recorded', **recovery(root), interrupted='replay', onto=head(root), pairs=[])
    assert status(root).read_bytes() == before


def test_unreadable_birth_is_not_exit(managed, monkeypatch):
    root = managed
    start(root)
    proof = recovery(root)
    lookup = subprocess.check_output

    def no_birth(args, **kw):
        if args[0] == 'ps' and 'lstart=' in args and args[2] == str(os.getpid()):
            return 'S'
        return lookup(args, **kw)

    monkeypatch.setattr(subprocess, 'check_output', no_birth)
    refused(root, 'recover', 'birth unavailable', **proof, pid=os.getppid())
