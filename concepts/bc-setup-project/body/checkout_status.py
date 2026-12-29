"""Short managed-checkout transactions. See work-data.md for the peer contract."""
from contextlib import contextmanager
import fcntl
import hashlib
from itertools import takewhile
import json
import os
from pathlib import Path
import re
import runpy
import stat
import subprocess
import sys
import tempfile
import time

policy = runpy.run_path(str(Path(__file__).with_name('sequence_policy.py')))
git = policy['git']
ABSENT = ['runs', 'claims', 'worktrees', 'landings']


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


class Busy(ValueError):
    """Another short transaction holds the lock; nothing is wrong."""


def regular(path):
    info = path.lstat()
    require(path.resolve() == path and stat.S_ISREG(info.st_mode) and info.st_nlink == 1,
            'unsafe file identity')
    return info


def authorize(root, local_rank):
    result = policy['resolve'](root)
    require(result['decision'].startswith('managed:') or local_rank
            and result['decision'].startswith('replica:'), result['remedy'])
    return result


def line_base(root):
    return hashlib.sha256(git(root, 'cat-file', 'blob', 'HEAD:work/sequence.md', raw=True)).hexdigest()


def verify_line(root):
    line = root / 'work/sequence.md'
    receipt = root / '.git/bc-drain/progress.json'
    if not os.path.lexists(line):
        return
    info = regular(line)
    require(info.st_size <= 2 * 1024**2, 'sequence.md exceeds 2 MiB')
    mode = '100755' if info.st_mode & 0o100 else '100644'
    require(git(root, 'ls-tree', 'HEAD', '--', 'work/sequence.md').startswith(mode + ' '),
            'dirty checkout; reconcile untracked or changed mode of work/sequence.md')
    base = line_base(root)
    actual = hashlib.sha256(line.read_bytes()).hexdigest()
    if actual == base:
        return
    require(os.path.lexists(receipt), 'dirty checkout; reconcile work/sequence.md: line differs from HEAD')
    regular(receipt)
    try:
        record = policy['read_object'](receipt)
    except ValueError as error:
        raise ValueError(f'reconcile invalid progress.json: {error}') from error
    require(record.keys() == {'root', 'base', 'prior', 'after'} and record['root'] == str(root)
            and all(isinstance(v, str) and re.fullmatch('[0-9a-f]{64}', v)
                    for v in (record['base'], record['prior'], record['after'])),
            'reconcile invalid progress.json')
    # The outer lock excludes a live writer; either side of the rename is valid.
    require(record['base'] == base and actual in (record['prior'], record['after']),
            'reconcile work/sequence.md bytes with progress.json and HEAD')


def clean(root, owned=()):
    sibling_lock = root / 'work/sequence.md.lock'
    require(sibling_lock in owned or not os.path.lexists(sibling_lock), 'reconcile sibling lock')
    options = ('-c', 'core.fsmonitor=false', '--no-optional-locks')
    for entry in git(root, *options, 'ls-files', '-v', '-z', raw=True).split(b'\0'):
        tag = entry[:1]
        if tag.lower() == b's' or tag.islower():
            flag = 'skip-worktree' if tag.lower() == b's' else 'assume-unchanged'
            raise ValueError(f'{os.fsdecode(entry[2:])!r}: for sparse checkout restore a full checkout; '
                             f'otherwise clear with git update-index --no-{flag} -- <path>')
    verify_line(root)
    exclude = [':(exclude,literal)' + str(p.relative_to(root)) for p in owned]
    changes = git(root, *options, 'status', '--porcelain', '-z', '--untracked-files=all',
                  '--ignore-submodules=none', '--', '.', *exclude, raw=True)
    require(changes in (b'', b' M work/sequence.md\0'), 'dirty checkout; reconcile before drain can finish')


@contextmanager
def checkpoint_lock(root):
    with locked(root) as (state, tip, check, _):
        require(state['phase'] in ('idle', 'safe'), 'protected checkout')
        require(tip == state.get('expectedTip', tip), 'unexpected HEAD')

        def receipt(owned, prior=None, after=None):
            # An earlier writer may have died between its rename and this sync.
            sync_directory(root / 'work')
            if prior:
                record = dict(root=str(root), base=line_base(root), prior=prior, after=after)
                persist(root / '.git/bc-drain/progress.json', record, lambda: check(owned))
            check(owned)

        yield receipt


PROTECT = {
    'safe': ('mutation', 'landing', 'early', 'final'),
    'mutation': ('early', 'final'),
    'landing': ('early', 'final'),
    'early': ('final',),
    'final': ('closeout',),
    'closeout': ('publication', 'final'),
    'publication': ('final',),
}


def append(manifest, records):
    """One write, so an owner is never recorded without the result it belongs to."""
    data = ''.join(f'\nCheckout {label}: {json.dumps(value)}\n' for label, value in records)
    with manifest.open('a') as stream:
        stream.write(data)
        stream.flush()
        os.fsync(stream.fileno())


def journal(manifest):
    """Other lines may hold any text, also a character cut in half; checkout lines are ASCII JSON."""
    return manifest.read_text('utf-8', 'replace').splitlines()


def recorded(manifest, *, recovering=False):
    """A successor inherits the entire run, including claims and gate obligations."""
    regular(manifest)
    info, history = None, []
    for line in journal(manifest):
        label, found, value = line.partition(': ')
        if not found or label not in ('Checkout owner', 'Checkout successor', 'Checkout result'):
            continue
        try:
            value = json.loads(value)
        except ValueError:
            continue  # A write cut short by a crash; its status was never published.
        if label == 'Checkout owner':
            info, history = value, []
        elif label == 'Checkout successor':
            require(info and all(value[k] == info[k] for k in ('root', 'run')), 'invalid succession')
            info = value
        else:
            require(not recovering or isinstance(value, dict) and is_oid(value.get('tip')), 'invalid checkout receipt')
            history.append(value)
    if recovering and all(r.get('action') == 'restore' and r.get('phase') == 'idle' for r in history):
        return None, []  # Also when a start was cut before its result: it never ran.
    require(isinstance(info, dict) and type(info['pid']) is int and info['pid'] > 1, 'missing or invalid owner')
    if recovering:
        require(isinstance(info.get('birth'), str) and info['birth'].strip(), 'invalid owner birth')
    else:
        require(process(info['pid']) == info['birth'], 'owner no longer live')
    return info, history


def process(pid):
    result = subprocess.check_output(['ps', '-p', str(pid), '-o', 'stat=', '-o', 'lstart='],
                                     env=dict(os.environ, LC_ALL='C', TZ='UTC'), text=True).split()
    require(len(result) > 1, 'driver birth unavailable')
    return '' if result[0][0] in 'ZX' else ' '.join(result[1:])  # Exited, not yet reaped by its parent.


def matches(state, receipt):
    return (all(receipt.get(k) == state[k] for k in ('phase', 'updated', 'nextCheck'))
            and (state['phase'] == 'safe' or receipt.get('tip') == state['expectedTip']))


def validate(root, state, new_owner=None, *, recovering=False):
    if state == {'phase': 'idle'}:
        return
    require(set(state) == {'phase', 'run', 'manifest', 'branch', 'expectedTip', 'updated', 'nextCheck'}
            and isinstance(state['phase'], str) and state['phase'] in PROTECT
            and all(isinstance(state[k], str) and state[k] for k in ('run', 'manifest', 'branch'))
            and is_oid(state['expectedTip'])
            and git(root, 'symbolic-ref', 'HEAD') == 'refs/heads/' + state['branch'], 'invalid status')
    now = int(time.time())
    require(type(state['updated']) is type(state['nextCheck']) is int
            and 0 < state['updated'] <= min(now, state['nextCheck'])
            and (recovering or now <= state['nextCheck']), 'missed check-in')
    if recovering:
        return
    info, history = (new_owner, None) if new_owner else recorded(Path(state['manifest']))
    require(info['run'] == state['run'] and info['root'] == str(root), 'owner mismatch')
    if not new_owner:
        require(history and all(isinstance(r, dict) and is_oid(r.get('tip')) for r in history)
                and history[0].get('action') == 'start'
                and matches(state, history[-1]),
                'manifest status disagrees')


def event_for(root, manifest, action, tip):
    regular(manifest)
    lines = [line[10:] for line in journal(manifest) if line.startswith('Checkout: ')]
    require(lines, 'missing manifest evidence')
    event = json.loads(lines[-1])
    require(isinstance(event, dict) and event['action'] == action and event['root'] == str(root)
            and event['tip'] == tip, 'manifest action or baseline changed')
    return event


def snapshot(path):
    info = regular(path)
    return info.st_dev, info.st_ino, path.read_bytes()


@contextmanager
def locked(root, setup=None, local_rank=False, *, recovery=None):
    path = root / '.git/bc-drain/write-status.json'
    lock = path.with_name('write.lock')
    pin = path.with_name('write.identity')
    state = {}
    fd = None
    try:
        require(lock.parent.resolve() == lock.parent, 'redirected checkout lock')
        flags = os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK
        local_rank = local_rank or bool(setup)
        if setup:
            require(not os.path.lexists(pin) and not os.path.lexists(path), 'existing checkout evidence')
            tip = authorize(root, local_rank)['revision']
            clean(root)
            require(event_for(root, setup, 'init', tip).get('absent') == ABSENT, 'verify no outstanding work')
            unclaimed(root)
            flags |= os.O_CREAT  # An unpinned empty lock is a setup that died here; finish it.
        elif not any(map(os.path.lexists, (pin, path))):
            raise ValueError('no checkout status')
        fd = os.open(lock, flags, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            raise Busy('another writer holds the checkout; try again explicitly') from error
        token = os.fstat(fd)
        identity = f'{token.st_dev}:{token.st_ino}\n'.encode()
        if setup:
            def unpinned():
                require(os.path.samestat(token, regular(lock)) and not os.fstat(fd).st_size
                        and not os.path.lexists(pin), 'existing checkout evidence')
            persist(pin, identity, unpinned)

        def stable():
            regular(pin)
            # The recorded device is history: some filesystems get a new number at every boot.
            device, _, inode = pin.read_bytes().partition(b':')
            require(os.path.samestat(token, regular(lock)) and device.isdigit()
                    and inode == identity.partition(b':')[2]
                    and not os.fstat(fd).st_size, 'checkout lock replaced or damaged')

        stable()
        authority = authorize(root, local_rank)
        if recovery:
            evidence = snapshot(recovery)
        if not setup:
            original = snapshot(path) if not recovery or os.path.lexists(path) else None
            if original:
                try:
                    state = policy['read_object'](path)
                    validate(root, state, recovering=bool(recovery))
                except ValueError:
                    if not recovery:
                        raise
                    require(state.get('branch') in (None, git(root, 'symbolic-ref', '--short', 'HEAD')),
                            'invalid status: branch differs')
                    require(state.get('manifest', str(recovery)) == str(recovery), 'original manifest required')
                    state = {}
                if recovery and state:
                    require(str(recovery) == state.get('manifest'), 'original manifest required')
        clean(root)

        def check(owned=(), new_tip=None):
            stable()
            if setup:
                require(not os.path.lexists(path), 'unexpected status')
            else:
                require(snapshot(path) == original if original else not os.path.lexists(path), 'status changed')
                if recovery:
                    require(snapshot(recovery) == evidence, 'manifest changed')
                else:
                    validate(root, state)
            expected = dict(authority, revision=new_tip or authority['revision'])
            require(authorize(root, local_rank) == expected, 'checkout authority changed')
            clean(root, owned)

        def publish(result, records=(), **changes):
            def before_replace():
                check(**changes)
                if records:
                    append(recovery or Path(result.get('manifest') or state['manifest']), records)
            persist(path, result, before_replace)

        yield state, authority['revision'], check, publish
        stable()
    except Busy:
        raise
    except (OSError, ValueError, TypeError, KeyError, RuntimeError, subprocess.CalledProcessError) as error:
        updated = state.get('updated')
        age = f'{int(time.time()) - updated}s' if type(updated) is int else 'unknown'
        phase = state.get('phase', 'unknown')
        if phase == 'idle':
            who = 'no run holds this checkout; fix what is named here, then retry'
        elif phase == 'safe' and 'run' in state:
            who = (f"run {state['run']} holds this checkout; fix what is named here, then retry, "
                   'or recover that run from its manifest if its driver has stopped')
        elif 'run' in state:
            who = f"only the driver of run {state['run']} may continue; recover that run from its manifest"
        elif any(map(os.path.lexists, (pin, path))):
            who = ('recover the original run from its manifest; never initialize again to clear this; '
                   'if no run remains, use authorized restore with full absence evidence')
        else:
            who = 'use authorized setup after proving no run, claim, worktree or landing is outstanding'
        raise ValueError(f'phase {phase}, age {age}: {error}; {who}') from error
    finally:
        if fd is not None:
            os.close(fd)


def sync_directory(path):
    directory = os.open(path, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


def persist(path, state, check):
    """An error after the replacement leaves whole old or new bytes; the next call decides from disk."""
    data = state if isinstance(state, bytes) else (json.dumps(state, allow_nan=False) + '\n').encode()
    fd, name = tempfile.mkstemp(dir=path.parent, prefix='.status-')
    temp = Path(name)
    token = os.fstat(fd)
    try:
        with os.fdopen(fd, 'wb', buffering=0):
            require(os.write(fd, data) == len(data), f'short write of {path.name}')
            os.fsync(fd)
            check()
            require(os.path.samestat(token, regular(temp)) and temp.read_bytes() == data, 'temp changed')
            os.replace(temp, path)
            sync_directory(path.parent)
            require(os.path.samestat(token, regular(path)) and path.read_bytes() == data, 'status readback')
    finally:
        if temp.exists() and os.path.samestat(token, temp.lstat()):
            temp.unlink()


def driver(event):
    pid = event['pid']
    require(type(pid) is int and pid > 1, 'invalid owner')
    current = os.getpid()
    while current > 1 and current != pid:
        current = int(subprocess.check_output(['ps', '-p', str(current), '-o', 'ppid=']))
    require(current == pid, 'not owner process')


def claims(root, revision):
    found = subprocess.run(['git', '--no-replace-objects', 'grep', '-az', '--no-color', '--no-line-number',
                            '-E', '^Held by:.*[^[:space:]]', revision, '--', 'work/2-active'],
                           cwd=root, stdout=subprocess.PIPE)
    require(found.returncode in (0, 1), 'cannot read claims')
    held = set()
    for line in found.stdout.splitlines():
        path, holder = line.split(b'\0', 1)
        held.add((path.partition(b':')[2], holder))
    return held


def unclaimed(root, history=()):
    held = claims(root, 'HEAD')
    if not held:
        return
    target = next((r['onto'] for r in reversed(history) if r['action'] == 'replay'), None)
    if not target or not held <= claims(root, target):
        holders = ', '.join(line.decode(errors='replace') for _, line in sorted(held))
        raise ValueError(f'reconcile outstanding local claims: {holders}')
    # Only a recorded addition counts, not a selection or an inherited holder.
    for record in history:
        if record['action'] == 'record':
            tip = record['tip']
            added = claims(root, tip) - claims(root, tip + '^')
            require(held.isdisjoint(added), 'reconcile outstanding local claims')


def descends(root, old, new):
    return subprocess.run(['git', '--no-replace-objects', 'merge-base', '--is-ancestor', old, new],
                          cwd=root, stderr=subprocess.DEVNULL).returncode == 0


def recover(root, state, tip, event, manifest):
    owner, history = recorded(manifest, recovering=True)
    restoring = event['action'] == 'restore'
    ended = True
    if owner is not None:
        require(owner['run'] == event['run'] == state.get('run', event['run']) and owner['root'] == str(root),
                'wrong run')
        require(history[0].get('action') == 'start', 'invalid checkout receipts: need start')
        last = history[-1]
        ended = last['phase'] == 'idle'
        require(last['action'] in ('release', 'restore') if ended else last['phase'] in PROTECT,
                'invalid terminal receipt' if ended else 'invalid receipt phase')
    if state:
        # A readable status copies one of these receipts; otherwise the manifest lost some.
        require(any(matches(state, r) for r in history),
                'manifest status disagrees; find the complete manifest')
    elif ended:
        # No run is left, so this is first setup again: HEAD may have moved in idle.
        require(restoring, 'use authorized restore with full absence evidence')
        require(event.get('authorized') is True, 'setup authorization required for restore')
        require(event.get('absent') == ABSENT, 'verify no outstanding run, claim, worktree or landing')
        unclaimed(root)
        return {'phase': 'idle'}, event
    try:
        present = process(owner['pid']) == owner['birth']
    except subprocess.CalledProcessError:
        try:
            os.kill(owner['pid'], 0)
        except ProcessLookupError:
            present = False
        else:
            raise ValueError('cannot confirm previous driver exit; verify process identity')
    require(not present or event['pid'] == owner['pid'], 'previous driver still present; only it may recover')
    if ended:
        require(descends(root, last['tip'], tip), 'unexpected HEAD; the end of the run is missing from it')
        return {'phase': 'idle'}, None
    if restoring or not state:
        require(event.get('authorized') is True, 'setup authorization required for restore or lost-status recover')
    if not state:
        require(not restoring, 'unfinished run; use recover')
        require(event.get('absent') == ['runs'], 'verify no other run holds this checkout')
    require(event.get('jobs') == 'settled', 'reconcile jobs')
    require(event.get('proof') == 'exact', 'reconcile exact proof')
    held = sorted([path.decode(), line.decode()] for path, line in claims(root, 'HEAD'))
    require(event.get('claims') == held, 'reconcile claims')
    require(event.get('worktrees') == git(root, 'worktree', 'list', '--porcelain'), 'reconcile worktrees')
    require(event.get('records') == [r['tip'] for r in history if r['action'] == 'record'],
            'reconcile recorded commits and landings')
    gates = {'early': ('failed', 'pending', 'passed'), 'final': ('failed', 'pending', 'passed'),
             'closeout': ('passed',), 'publication': ('passed',)}
    require(event.get('gate') in gates.get(last['phase'], ('none',)), 'reconcile gate evidence')
    if restoring:
        require(event.get('absent') == ABSENT, 'verify no outstanding run, claim, worktree or landing')
        require(len(event['worktrees'].split('\nworktree ')) == 1, 'outstanding worktree; reconcile before restore')
        unclaimed(root, history)
        require(not present, 'driver still present; use recover')
        require(not event['records'], 'recorded commits; use recover')
        require(all(r['phase'] in ('safe', 'mutation') for r in history), 'protected history; use recover')
        require(tip == last['tip'], 'unexpected HEAD; use recover')
        require(state['expectedTip'] == tip, 'expected tip differs; use recover')
        return {'phase': 'idle'}, event
    result = dict(phase=last['phase'], expectedTip=last['tip'], run=owner['run'], manifest=str(manifest),
                  branch=git(root, 'symbolic-ref', '--short', 'HEAD'))
    interrupted = event.get('interrupted')
    if interrupted is not None:
        require(interrupted in ('record', 'replay') and tip != last['tip'], 'unknown interrupted operation or result already recorded')
        require(all(k in event for k in (('parent', 'tree') if interrupted == 'record' else ('onto', 'pairs'))),
                f'supply {interrupted} evidence to recover')
        intent = dict(event, action=interrupted)
        return advance(root, result, tip, intent, history), intent
    if result['phase'] == 'safe':
        saves = event.get('intervening', [])
        expected = state.get('expectedTip', last['tip'])
        if tip != last['tip'] and tip != expected:
            require(saves and saves[-1] == tip, 'unexpected HEAD; reconcile interrupted save')
            kind = verify_peer(root, expected if state or len(saves) == 1 else saves[-2], tip)
            blob = git(root, 'rev-parse', f'{tip}:{PEERS[kind]}')
            require(event.get('saved') == dict(kind=kind, blob=blob), 'missing intended peer bytes')
        verify_saves(root, history, saves, tip)
        renewed = takewhile(lambda r: r['action'] == 'renew', reversed(history))
        for known in (expected, *(r['tip'] for r in renewed)):
            require(descends(root, known, tip), 'unexpected HEAD; a verified save is missing from it')
        result['expectedTip'] = tip
    else:
        require(tip == last['tip'], 'unexpected HEAD; provide exact record or replay evidence')
    return result, event


def transition(root, action, manifest):
    setup = action == 'init'
    recovery = manifest if action in ('recover', 'restore') else None
    with locked(root, manifest if setup else None, recovery=recovery) as (state, tip, _, publish):
        event = event_for(root, manifest, action, tip)
        now = int(time.time())
        records = []
        operation = event
        if action in ('init', 'start'):
            unclaimed(root)
            require(event.get('absent') == ABSENT, 'verify no outstanding work')
        if setup:
            result = {'phase': 'idle'}
        else:
            driver(event)
            if recovery or action == 'start':
                info = dict(root=str(root), run=event['run'], pid=event['pid'], birth=process(event['pid']))
                require(info['birth'], 'driver exited')
            if recovery:
                result, operation = recover(root, state, tip, event, manifest)
                if action == 'recover' and operation:
                    records.append(('successor', info))
            elif action == 'start':
                require(state['phase'] == 'idle', 'another run owns checkout')
                require(isinstance(event['run'], str) and event['run'], 'missing run')
                records.append(('owner', info))
                history = []
                result = dict(phase='safe', run=event['run'], manifest=str(manifest),
                              branch=git(root, 'symbolic-ref', '--short', 'HEAD'), expectedTip=tip)
            else:
                require(state['phase'] != 'idle' and str(manifest) == state['manifest'], 'wrong manifest')
                info, history = recorded(manifest)
                require(event['run'] == state['run'] and event['pid'] == info['pid'], 'wrong owner')
                result = advance(root, state, tip, event, history)
            if result['phase'] != 'idle':
                result.update(updated=now, nextCheck=event['nextCheck'])
                validate(root, result, info)
            if operation:
                receipt = dict(action=operation['action'], tip=tip, phase=result['phase'],
                               updated=result.get('updated'), nextCheck=result.get('nextCheck'))
                if operation['action'] == 'replay':
                    receipt['onto'] = operation['onto']
                records.append(('result', receipt))
        if not recovery:
            require(event_for(root, manifest, action, tip) == event, 'manifest changed')
        publish(result, records)
        return result


def verify_saves(root, history, saves, expected):
    base = next(entry['tip'] for entry in reversed(history) if entry['action'] != 'renew')
    for commit in saves:
        verify_peer(root, base, commit)
        base = commit
    require(base == expected, 'reconcile intervening saves first')


def advance(root, state, tip, event, history):
    phase, old, action = state['phase'], state['expectedTip'], event['action']
    if phase == 'safe' and action != 'renew':
        verify_saves(root, history, event.get('intervening', []), old)
    if action == 'replay':
        require(phase in ('final', 'mutation'), 'replay outside final or mutation')
        onto = event['onto']
        require(is_oid(onto) and isinstance(event['pairs'], list), 'missing replay evidence')
        # Closeout records describe the old gate, so they are written again after the new one.
        gated, closing = old, {r['tip'] for r in history if r['action'] == 'record'
                               and r['phase'] in ('closeout', 'publication')}
        while gated in closing:
            gated = git(root, 'show', '-s', '--format=%P', gated)
        base = git(root, 'merge-base', '--all', gated, onto)
        require(is_oid(base), 'replay needs a single merge base')
        for previous, replacement in event['pairs']:
            verify_replay(root, base, previous, onto, replacement)
            base, onto = previous, replacement
        require((base, onto) == (gated, tip), 'incomplete replay')
        return dict(state, expectedTip=tip)
    if action == 'record':
        sole_parent(root, old, tip)
        require(phase != 'safe' and event['parent'] == old
                and git(root, 'rev-parse', tip + '^{tree}') == event['tree'], 'unexpected commit')
        return dict(state, expectedTip=tip)
    require(tip == old, 'unexpected HEAD')
    if action == 'renew':
        return state.copy()
    if (action == 'protect' and event.get('phase') == 'closeout' or
            phase == 'early' and action in ('reopen', 'protect')):
        require(event.get('gate') == 'passed' and isinstance(event.get('command'), str)
                and event['command'].strip() and event.get('tree') == git(root, 'rev-parse', tip + '^{tree}'),
                'gate not proved on exact tree')
    if action == 'protect':
        target = event['phase']
        require(target in PROTECT[phase], 'illegal phase change')
        if phase in ('mutation', 'landing') or target == 'publication':
            require(event.get('proof') == 'exact', 'exact proof pending')
        return dict(state, phase=target)
    if action == 'reopen':
        require(phase in ('mutation', 'landing', 'early') and event.get('proof') == 'exact'
                and event.get('pending') is False,
                'proof or gate pending')
        return dict(state, phase='safe')
    if action == 'release':
        unclaimed(root, history)
        require(phase != 'safe' or not any(r['phase'] == 'landing' or r['phase'] == 'early'
                                           and r['action'] == 'record' for r in history), 'final gate required')
        disposition = {'safe': 'no-landings', 'closeout': 'local', 'publication': 'published'}
        require(phase in disposition and event.get('disposition') == disposition[phase]
                and event.get('claims') == 'released', 'release incomplete')
        return {'phase': 'idle'}
    raise ValueError('unsupported operation')


PEERS = {'rank': 'work/order.md', 'line': 'work/sequence.md'}
INDEX = 'work/README.md'


def is_oid(value):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{40}|[0-9a-f]{64}', value)


def sole_parent(root, parent, commit):
    require(is_oid(commit) and git(root, 'show', '-s', '--format=%P', commit) == parent, 'unexpected parent')


def changed(root, before, after):
    return set(git(root, 'diff', '--name-only', '--no-renames', '--no-ext-diff',
                   '--ignore-submodules=none', before, after).splitlines())


def verify_index(root, before, after):
    """The committed index must be what the installed reader writes for the rest of that tree."""
    with tempfile.TemporaryDirectory() as folder:
        env = dict(os.environ, GIT_INDEX_FILE=folder + '/index')

        def run(*args, **options):
            return subprocess.run(['git', '--no-replace-objects', *args], cwd=root, env=env, check=True,
                                  stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, **options).stdout

        run('read-tree', after)
        run('checkout-index', '-z', '--stdin', f'--prefix={folder}/tree/',
            input=run('ls-files', '-z', '--', 'work', '.bc-agent'))
        index = Path(folder, 'tree', INDEX)
        saved = git(root, 'cat-file', 'blob', f'{after}:{INDEX}', raw=True)
        index.write_bytes(git(root, 'cat-file', 'blob', f'{before}:{INDEX}', raw=True))
        reader = subprocess.run([sys.executable, '-I', str(Path(__file__).with_name('work_index.py')),
                                 str(index.parent)], cwd=folder, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        require(reader.returncode == 0 and index.read_bytes() == saved, 'work index differs from the installed reader')


def verify_peer(root, parent, commit):
    """One rank commit, with its regenerated index, or one line commit."""
    sole_parent(root, parent, commit)
    paths = changed(root, parent, commit)
    for kind, path in PEERS.items():
        if paths == {path} or kind == 'rank' and paths == {path, INDEX}:
            if INDEX in paths:
                verify_index(root, parent, commit)
            return kind
    raise ValueError('unexpected peer paths')


def index_prose(root, revision):
    reader = runpy.run_path(str(Path(__file__).with_name('work_index.py')))
    text = git(root, 'cat-file', 'blob', f'{revision}:{INDEX}', raw=True).decode('utf-8').replace('\r\n', '\n')
    start, end = reader['START'], reader['END']
    require(text.count(start) == 1 and text.count(end) == 1 and text.index(start) < text.index(end),
            'ambiguous work index markers')
    return text.partition(start)[0], text.partition(end)[2]


def verify_replay(root, base, previous, onto, replacement):
    """The replacement must hold exactly what Git gets by applying the old commit there."""
    sole_parent(root, base, previous)
    sole_parent(root, onto, replacement)
    result = subprocess.run(['git', '--no-replace-objects', 'merge-tree', '--write-tree', '--name-only',
                             '--no-messages', f'--merge-base={base}', onto, previous],
                            cwd=root, text=True, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    require(result.returncode in (0, 1), 'replay proof needs Git 2.40 or newer')
    tree, *conflicts = result.stdout.splitlines()
    differs = set(conflicts) | changed(root, tree, replacement)
    require(differs <= {INDEX}, 'changed replay diff')
    # Regenerating from the target must not silently drop hand-written text.
    if INDEX in changed(root, base, previous):
        require(index_prose(root, base) == index_prose(root, previous), 'work index differs outside the table')
    if differs or git(root, 'ls-tree', replacement, '--', INDEX):
        verify_index(root, onto, replacement)


if __name__ == '__main__':
    try:
        if len(sys.argv) == 3 and sys.argv[2] == 'inspect':
            with locked(Path(sys.argv[1])) as (state, tip, _, _):
                require(state.get('expectedTip', tip) == tip, 'unexpected HEAD')
                print(json.dumps(state))
        else:
            project, action, manifest = sys.argv[1:]
            print(json.dumps(transition(Path(project), action, Path(os.path.abspath(manifest)))))
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f'Stopped: {error}')
