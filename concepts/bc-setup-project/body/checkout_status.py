"""Short managed-checkout transactions. See work-data.md for the peer contract."""
from contextlib import contextmanager
import fcntl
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


def clean(root, owned=()):
    sibling_lock = root / 'work/sequence.md.lock'
    require(sibling_lock in owned or not os.path.lexists(sibling_lock), 'reconcile sibling lock')
    exclude = [':(exclude,literal)' + str(p.relative_to(root)) for p in owned]
    require(not git(root, '--no-optional-locks', 'status', '--porcelain', '--untracked-files=all',
                    '--ignore-submodules=none', '--', '.', *exclude),
            'dirty checkout; reconcile before drain can finish')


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


def recorded(manifest):
    """The last recorded owner, still alive, and every result recorded after it."""
    regular(manifest)
    info, history = None, []
    for line in manifest.read_text().splitlines():
        if line.startswith('Checkout owner: '):
            info, history = json.loads(line[16:]), []
        elif line.startswith('Checkout result: '):
            history.append(json.loads(line[17:]))
    require(isinstance(info, dict) and type(info['pid']) is int and info['pid'] > 1, 'missing or invalid owner')
    require(process(info['pid']) == info['birth'], 'owner no longer live')
    return info, history


def process(pid):
    result = subprocess.check_output(['ps', '-p', str(pid), '-o', 'stat=', '-o', 'lstart='],
                                     env=dict(os.environ, LC_ALL='C', TZ='UTC'), text=True).split()
    require(result and result[0][0] not in 'ZX', 'driver exited')
    return ' '.join(result[1:])


def validate(root, state, new_owner=None):
    if state == {'phase': 'idle'}:
        return
    require(set(state) == {'phase', 'run', 'manifest', 'branch', 'expectedTip', 'updated', 'nextCheck'}
            and state['phase'] in PROTECT
            and all(isinstance(state[k], str) and state[k] for k in ('run', 'manifest', 'branch'))
            and is_oid(state['expectedTip'])
            and git(root, 'symbolic-ref', 'HEAD') == 'refs/heads/' + state['branch'], 'invalid status')
    require(type(state['updated']) is type(state['nextCheck']) is int
            and 0 < state['updated'] <= int(time.time()) <= state['nextCheck'], 'missed check-in')
    info, history = (new_owner, None) if new_owner else recorded(Path(state['manifest']))
    require(info['run'] == state['run'] and info['root'] == str(root), 'owner mismatch')
    if not new_owner:
        require(history and all(isinstance(r, dict) and is_oid(r.get('tip')) for r in history)
                and history[0].get('action') == 'start'
                and all(history[-1].get(k) == state[k] for k in ('phase', 'updated', 'nextCheck'))
                and (state['phase'] == 'safe' or history[-1].get('tip') == state['expectedTip']),
                'manifest status disagrees')


def event_for(root, manifest, action, tip):
    regular(manifest)
    lines = [line[10:] for line in manifest.read_text().splitlines() if line.startswith('Checkout: ')]
    require(lines, 'missing manifest evidence')
    event = json.loads(lines[-1])
    require(isinstance(event, dict) and event['action'] == action and event['root'] == str(root)
            and event['tip'] == tip, 'manifest action or baseline changed')
    return event


@contextmanager
def locked(root, setup=None, local_rank=False):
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
            flags |= os.O_CREAT | os.O_EXCL
        elif not any(map(os.path.lexists, (lock, pin, path))):
            raise ValueError('no checkout status')
        fd = os.open(lock, flags, 0o600)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError as error:
            raise Busy('another writer holds the checkout; try again explicitly') from error
        token = os.fstat(fd)
        identity = f'{token.st_dev}:{token.st_ino}\n'.encode()
        if setup:
            with pin.open('xb') as stream:
                require(stream.write(identity) == len(identity), 'short identity write')
                stream.flush()
                os.fsync(stream.fileno())

        def stable():
            regular(pin)
            require(os.path.samestat(token, regular(lock)) and pin.read_bytes() == identity
                    and not os.fstat(fd).st_size, 'checkout lock replaced or quarantined')

        stable()
        authority = authorize(root, local_rank)
        if not setup:
            original = regular(path)
            state = policy['read_object'](path)
            validate(root, state)
        clean(root)

        def check(owned=(), new_tip=None):
            stable()
            if setup:
                require(not os.path.lexists(path), 'unexpected status')
            else:
                require(os.path.samestat(original, regular(path)) and policy['read_object'](path) == state,
                        'status changed')
                validate(root, state)
            expected = dict(authority, revision=new_tip or authority['revision'])
            require(authorize(root, local_rank) == expected, 'checkout authority changed')
            clean(root, owned)

        def publish(result, records=(), **changes):
            def before_replace():
                check(**changes)
                if records:
                    append(Path(result.get('manifest') or state['manifest']), records)
            persist(path, result, before_replace, fd)

        yield state, authority['revision'], check, publish
        stable()
    except Busy:
        raise
    except (OSError, ValueError, TypeError, KeyError, RuntimeError, subprocess.CalledProcessError) as error:
        updated = state.get('updated')
        age = f'{int(time.time()) - updated}s' if type(updated) is int else 'unknown'
        phase = state.get('phase', 'unknown')
        if phase == 'idle':
            who = 'no run holds this checkout; correct the request'
        elif 'run' in state:
            who = f"only the driver of run {state['run']} may continue; recover that run from its manifest"
        elif any(map(os.path.lexists, (lock, pin, path))):
            who = 'recover the original run from its manifest; never initialize again to clear this'
        else:
            who = 'use authorized setup after proving no run, claim, worktree or landing is outstanding'
        raise ValueError(f'phase {phase}, age {age}: {error}; {who}') from error
    finally:
        if fd is not None:
            os.close(fd)


def persist(path, state, check, lock_fd):
    data = (json.dumps(state, allow_nan=False) + '\n').encode()
    fd, name = tempfile.mkstemp(dir=path.parent, prefix='.status-')
    temp = Path(name)
    token = os.fstat(fd)
    replaced = False
    try:
        with os.fdopen(fd, 'wb', buffering=0):
            require(os.write(fd, data) == len(data), 'short status write')
            os.fsync(fd)
            check()
            require(os.path.samestat(token, regular(temp)) and temp.read_bytes() == data, 'temp changed')
            os.replace(temp, path)
            replaced = True
            directory = os.open(path.parent, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
            try:
                os.fsync(directory)
            finally:
                os.close(directory)
            require(os.path.samestat(token, regular(path)) and path.read_bytes() == data, 'status readback')
    except (OSError, ValueError):
        if replaced:
            os.ftruncate(lock_fd, 1)  # quarantine this inode on uncertain durability
        raise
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


def transition(root, action, manifest):
    setup = action == 'init'
    with locked(root, manifest if setup else None) as (state, tip, _, publish):
        event = event_for(root, manifest, action, tip)
        now = int(time.time())
        records = []
        if action in ('init', 'start'):
            unclaimed(root)
            require(event.get('absent') == ABSENT, 'verify no outstanding work')
        if setup:
            result = {'phase': 'idle'}
        else:
            driver(event)
            if action == 'start':
                require(state['phase'] == 'idle', 'another run owns checkout')
                require(isinstance(event['run'], str) and event['run'], 'missing run')
                info = dict(root=str(root), run=event['run'], pid=event['pid'], birth=process(event['pid']))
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
            receipt = dict(action=action, tip=tip, phase=result['phase'],
                           updated=result.get('updated'), nextCheck=result.get('nextCheck'))
            if action == 'replay':
                receipt['onto'] = event['onto']
            records.append(('result', receipt))
        require(event_for(root, manifest, action, tip) == event, 'manifest changed')
        publish(result, records)
        return result


def advance(root, state, tip, event, history):
    phase, old, action = state['phase'], state['expectedTip'], event['action']
    if phase == 'safe' and action != 'renew':
        base = next(entry['tip'] for entry in reversed(history) if entry['action'] != 'renew')
        for commit in event.get('intervening', []):
            verify_peer(root, base, commit)
            base = commit
        require(base == old, 'reconcile intervening saves first')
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
    text = git(root, 'cat-file', 'blob', f'{revision}:{INDEX}', raw=True).decode('utf-8')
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
            print(json.dumps(transition(Path(project), action, Path(manifest))))
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f'Stopped: {error}')
