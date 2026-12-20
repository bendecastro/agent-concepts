"""One guarded Sequence checkpoint. Never executes a task."""
from contextlib import contextmanager
from copy import deepcopy
import hashlib
import json
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def indexed(root, raw=None):
    script = root / '.bc-agent/scripts/work_index.py'
    require(script.resolve() == script and script.is_file(), 'missing or redirected installed reader')
    args = [sys.executable, '-I', script, '--json', '--no-history']
    if raw is not None:
        args.append('--sequence-stdin')
    data = json.loads(subprocess.check_output([*args, root / 'work'], cwd=root, input=raw))
    require(('sequence' in data) == (raw is None), 'unsupported reader')
    seq = data['sequence'] if raw is None else data
    require(seq is not None, 'missing sequence.md')
    require(seq['status'] in ('ready', 'running', 'break', 'finished', 'blocked', 'decision'),
            f"{seq['status']}: {seq['diagnostics']}")
    require(seq['plan']['version'] == 1, 'unsupported plan')
    if raw is not None:
        require(seq['revision'] == digest(raw), 'reader did not validate supplied bytes')
    return seq


def transition(seq, request):
    progress = deepcopy(seq['progress'])
    steps = seq['plan']['steps']
    done = progress['completed']
    remaining = steps[len(done):]
    current = progress['current']
    action = request['action']
    progress['stop'] = None
    if remaining:
        step = remaining[0]
        for diagnostic in seq['diagnostics']:
            if diagnostic['id'] == step.get('batch'):
                raise ValueError(f"{diagnostic['id']}: {diagnostic['message']}")
        require(step['kind'] in ('task', 'break') and not (current and step['kind'] == 'break'),
                f"unsupported step: {step['id']} ({step['kind']})")
        if step['kind'] == 'task' and action in ('next', 'resume'):
            require(request.get('authorized') is True, 'verify task authority')
    if current:
        require(request.get('owner') in ('same-run', 'confirmed-inactive'),
                f"decision: {current['id']} needs prior-run coordination")
    else:
        progress['seen'] = seq['planRevision']
    effect = request.get('effect')
    if action in ('blocked', 'decision'):
        require(remaining, 'no affected step')
        require(not current or effect == 'outstanding' or action == 'decision' and effect == 'unknown',
                'verify current effect')
        target = remaining[0]['id']
        progress['stop'] = dict(kind=action, at=target, next=target, reason=request['reason'])
        return progress
    if current:
        if action == 'resume':
            require(effect == 'outstanding', 'verify outstanding effect before resume')
            return progress
        require(action == 'complete' and effect == 'complete', 'unverified completion effect')
        done.append(dict(current, outcome=request['reason']))
        progress['current'] = None
        return progress
    require(action == 'next', 'no current task')
    if not remaining:
        require(not seq['pending'] or request.get('emptyConfirmed') is True, 'confirm intentional empty remainder')
        progress['stop'] = dict(kind='finished', at=done[-1]['id'] if done else None,
                                reason='No remaining steps', next=None)
        return progress
    record = dict(id=step['id'], assignment=dict(step=step))
    if step['kind'] == 'break':
        done.append(dict(record, outcome='Session break'))
        progress['stop'] = dict(kind='break', at=step['id'], reason='Session break',
                                next=remaining[1]['id'] if len(remaining) > 1 else None)
    else:
        progress['current'] = record
    return progress


def render(raw, progress):
    newline = b'\r\n' if raw.split(b'\n', 1)[0].endswith(b'\r') else b'\n'
    body = json.dumps(progress, separators=(',', ':')).encode() + newline
    marker = b'```progress'
    # The reader already rejected every other fence shape.
    position = raw.find(b'\n' + marker)
    if position >= 0:
        start = raw.index(b'\n', position + 1) + 1
        end = raw.index(b'\n```', start) + 1
        return raw[:start] + body + raw[end:]
    return raw + (b'' if raw.endswith(b'\n') else newline) + marker + newline + body + b'```' + newline


def source(path, expected):
    fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    with os.fdopen(fd, 'rb') as stream:
        info = os.fstat(fd)
        require(stat.S_ISREG(info.st_mode), 'not a regular sequence.md')
        raw = stream.read(2 * 1024**2 + 1)
    require(digest(raw) == expected, 'stale revision')
    return info, raw


@contextmanager
def owned(path, fd):
    with os.fdopen(fd, 'wb') as stream:
        info = os.fstat(fd)
        try:
            yield stream, info
        finally:
            try:
                if os.path.samestat(info, path.lstat()):
                    path.unlink()
            except FileNotFoundError:
                pass


def same(a, b):
    return json.dumps(a, sort_keys=True) == json.dumps(b, sort_keys=True)


def git(root, *args):
    return subprocess.check_output(['git', '--no-replace-objects', *args], cwd=root)


def checkout(root, request):
    require(root.resolve() == root == Path(request['main']) and (root / 'work').resolve() == root / 'work',
            'not the authoritative checkout')
    require((root / '.git').is_dir() and not (root / '.git').is_symlink(), 'linked or missing checkout')
    require(not any(key in os.environ for key in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_COMMON_DIR')),
            'redirected Git checkout')
    require(git(root, 'symbolic-ref', 'HEAD').decode().strip() == 'refs/heads/' + request['branch'],
            'wrong target branch')
    require(git(root, 'rev-parse', '--is-shallow-repository').strip() == b'false', 'incomplete history')
    return git(root, 'rev-parse', '--verify', 'HEAD').strip().decode()


def history(root, head, seq, verified):
    now = seq['progress']
    require(same(verified, now), 'execution evidence disagrees with saved progress')
    commits = git(root, 'log', '--full-history', '--format=%H', head, '--', 'work/sequence.md')
    for commit in commits.decode().splitlines():
        try:
            if not git(root, 'ls-tree', commit, '--', 'work/sequence.md'):
                continue
            raw = git(root, 'show', commit + ':work/sequence.md')
            if digest(raw) == seq['revision']:
                continue
            # Plan-only revisions carry no execution evidence, even before repair.
            if not re.search(rb'(?im)^[ \t]*[`~]+[ \t]*progress|'
                             rb'"(?:seen|completed|current|frozen|results|suggestions|stop)"\s*:', raw):
                continue
            compare_progress(now, indexed(root, raw)['progress'])
        except subprocess.CalledProcessError as error:
            raise ValueError(f'work/sequence.md at {commit}: history read failed: {error}') from error
        except ValueError as error:
            raise ValueError(f'work/sequence.md at {commit}: {error}') from error


def compare_progress(now, old):
    n = len(old['completed'])
    require(same(now['completed'][:n], old['completed']), 'completed history diverged')
    if old['current']:
        following = now['completed'][n:] or [now['current']]
        require(following[0] and same(following[0]['assignment'], old['current']['assignment']),
                'pinned history diverged')
    for field in ('frozen', 'results', 'suggestions'):
        for key, value in old[field].items():
            require(same(now[field].get(key), value), f'{field} history diverged')
    if n == len(now['completed']) and not now['current']:
        require(not old['stop'] or now['stop'], 'lost stop history')


def checkpoint(root, request):
    require(request.get('explicit') is True, 'explicit continuation required')
    head = checkout(root, request)
    path = root / 'work/sequence.md'
    lock = path.with_suffix('.md.lock')
    with owned(lock, os.open(lock, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)) as (_, token):
        seq = indexed(root)
        require(seq['revision'] == request['revision'], 'stale revision')
        original, raw = source(path, seq['revision'])
        history(root, head, seq, request['verified'])
        progress = transition(seq, request)
        stop = seq['progress']['stop']
        upcoming = seq['steps'][len(seq['progress']['completed']):]
        hint = dict(old=stop['next'], new=upcoming[0]['id'] if upcoming else None) if stop else None

        def recheck():
            require(checkout(root, request) == head, 'checkout changed')
            latest, _ = source(path, seq['revision'])
            require(os.path.samestat(original, latest) and original.st_ctime_ns == latest.st_ctime_ns,
                    'source replaced or metadata changed')
            require(os.path.samestat(token, lock.lstat()), 'lock replaced')

        unchanged = same(progress, seq['progress'])
        candidate = raw if unchanged else render(raw, progress)
        result = indexed(root, candidate)
        require(same(result['progress'], progress), 'unexpected candidate progress')
        if unchanged:
            recheck()
            return dict(sequence=result, hint=hint)
        fd, name = tempfile.mkstemp(dir=path.parent, prefix='.sequence-')
        temp = Path(name)
        with owned(temp, fd) as (stream, identity):
            os.fchmod(fd, stat.S_IMODE(original.st_mode))
            require(stream.write(candidate) == len(candidate), 'short write')
            stream.flush()
            os.fsync(fd)
            require(os.path.samestat(identity, source(temp, result['revision'])[0]), 'temporary file replaced')
            recheck()
            os.replace(temp, path)
            saved, contents = source(path, result['revision'])
            require(os.path.samestat(identity, saved) and contents == candidate, 'failed readback')
            require(os.path.samestat(token, lock.lstat()), 'lock replaced during save')
    return dict(sequence=result, hint=hint)


if __name__ == '__main__':
    try:
        project, = sys.argv[1:]
        print(json.dumps(checkpoint(Path(project), json.load(sys.stdin))))
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f'Stopped: {error}. Reload and reconcile before continuing; never replay an effect.')
