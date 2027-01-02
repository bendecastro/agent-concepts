"""Disposable coordination experiments. Run from the repository root, without -O."""
from contextlib import contextmanager
import fcntl
import hashlib
from itertools import product
import json
import multiprocessing
import os
from pathlib import Path
import platform
import re
import shutil
import signal
import socket
import subprocess as sp
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PY = [sys.executable, HERE / 'probe.py']
BUN = ['bun', HERE / 'peer.ts']


def route(x):
    policy = x['policy']
    standalone = policy == 'standalone-v1'
    read = ['read']
    rank = ['read', 'rank']
    if x['gitEnv']:
        return ['identity', read]
    if policy is None:
        return ['reconcile', read] if x['registered'] or x['status'] else ['setup', rank]
    if policy not in ('standalone-v1', 'managed-v1') or standalone and x['status']:
        return ['reconcile', read]
    if not x['registered']:
        return ['identity', rank if standalone else read]
    if policy == 'managed-v1' and x['reader'] != 1:
        return ['upgrade', read]
    if not x['copiesAgree'] or x['previous'] and policy != x['previous']:
        return ['reconcile', read]
    if x['actual'][:2] != x['trusted'][:2]:
        return ['identity', read]
    if x['actual'][2] != x['trusted'][2]:
        return ['identity', rank if standalone else read]
    if x['reader'] != 1:
        return ['upgrade', rank]
    if standalone:
        return ['local', [*rank, 'line', 'run']]
    settings = x['settings']
    if not x['binding'] or settings is None:
        return ['restore', read]
    if not isinstance(settings, dict):
        return ['invalid', read]
    if 'version' in settings and (type(settings['version']) is not int or settings['version'] != 1):
        return ['upgrade', read]
    target = settings.get('sequenceMachine', x['default'])
    names = settings.get('machineNames', {})
    host = x['host']
    if not isinstance(names, dict) or not all(isinstance(n, str) and n not in ('.', '..')
            and re.fullmatch('[a-zA-Z0-9._-]+', n) for n in (target, x['default'], host, *names, *names.values())):
        return ['invalid', read]
    full = host.lower()
    aliases = (full, full.partition('.')[0])
    matches = {v for k, v in names.items() if k.lower() in aliases}
    if len(matches) > 1:
        return ['mapping', read]
    local = names.get(host, next(iter(matches), host))
    return [('managed:' if local == target else 'replica:') + target, read]


def route_inputs(base):
    project, root, branch = base['trusted']
    identities = [base['trusted'], ['book', root, branch], [project, '/sample/copy', branch],
                  [project, root, 'topic']]
    for policy in ('managed-v1', 'standalone-v1', None, 'managed-v2'):
        other = 'standalone-v1' if policy == 'managed-v1' else 'managed-v1'
        for actual, status, env in product(identities, (False, True), ({}, {'GIT_COMMON_DIR': 'elsewhere'})):
            x = dict(base, policy=policy, actual=actual, status=status, gitEnv=env)
            yield dict(x, registered=False)
            for previous, reader, agree in product((None, other), (1, 0), (True, False)):
                yield dict(x, previous=previous, reader=reader, copiesAgree=agree)


def routes():
    spec = json.loads((HERE.parents[3] / 'bc-setup-project/tests/sequence-coordination-v1.json').read_text())
    cases = spec['cases']
    # Cover every case variant of the short label and both mapping insertion orders.
    for bits in range(8):
        host = ''.join(c.upper() if bits >> i & 1 else c for i, c in enumerate('ink'))
        for names in ({host: 'press', 'Ink.lab': 'proof'}, {'Ink.lab': 'proof', host: 'press'}):
            for suffix, result in (('.lab', 'mapping'), ('.test', 'managed:press')):
                x = dict(host=host + suffix, settings=dict(machineNames=names))
                cases.append(dict(id=x['host'], input=x, result=result, allowed=['read']))
    inputs = [spec['base'] | c['input'] for c in cases]
    expected = [[c['result'], c['allowed']] for c in cases]
    inputs.extend(route_inputs(spec['base']))
    peer = json.loads(sp.check_output([*BUN, 'routes'], input=json.dumps(inputs).encode()))
    for i, (x, bun) in enumerate(zip(inputs, peer, strict=True)):
        python = route(x)
        assert python == bun, (x, python, bun)
        if i < len(cases):
            print(cases[i]['id'], python, bun)
            assert python == expected[i], cases[i]
    print(len(inputs) - len(cases), 'generated decisions and permissions matched')


def identity(st):
    return f'{st.st_dev}:{st.st_ino}'


def contender(file, expected, action):
    print('ready', flush=True)
    sys.stdin.read(1)
    if file.is_symlink():
        sys.exit(3)
    fd = os.open(file, os.O_RDWR | os.O_NOFOLLOW)
    if not file.is_file() or identity(os.fstat(fd)) != expected or identity(file.lstat()) != expected:
        sys.exit(3)
    try:
        fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sys.exit(2)
    with open('wins', 'a') as log:
        print(action, file=log)
    if action == 'child':
        sp.Popen(['sleep', '2'], stdout=sp.DEVNULL, close_fds=False)
    print('held', flush=True)
    sys.stdin.read(1)


def locks(folder):
    file = folder / 'write.lock'
    file.touch()
    key = identity(file.stat())
    wins = Path('wins')

    def start(cmd, action):
        p = sp.Popen([*cmd, file, key, action], stdin=sp.PIPE, stdout=sp.PIPE)
        assert p.stdout.readline() == b'ready\n'
        return p

    def go(p):
        p.stdin.write(b'x')
        p.stdin.flush()

    def attempt(cmd, result):
        p = start(cmd, 'save')
        p.communicate(b'xx', timeout=5)
        assert p.returncode == result, (cmd, p.returncode, result)

    for a, b in ((PY, BUN), (BUN, PY)):
        for action in ('setup', 'rank', 'line', 'checkpoint', 'driver'):
            wins.write_text('')
            peers = [start(a, action), start(b, 'save')]
            for p in peers:
                go(p)
            replies = [p.stdout.readline() for p in peers]
            for p in peers:
                p.communicate(b'x', timeout=5)
            assert sorted(p.returncode for p in peers) == [0, 2], (action, replies)
            assert wins.read_text().splitlines() == [[action, 'save'][replies.index(b'held\n')]]
        p = start(a, 'child')
        try:
            go(p)
            assert p.stdout.readline() == b'held\n'
            attempt(b, 2)
            p.send_signal(signal.SIGSTOP)
            os.waitpid(p.pid, os.WUNTRACED)
            attempt(b, 2)
        finally:
            p.kill()
            p.wait()
        attempt(b, 0)
        print('held, paused, killed with child:', a[0], '->', b[0])
    # Positive control: an intentionally inherited descriptor really does prolong the lock.
    with file.open() as parent:
        fcntl.flock(parent, fcntl.LOCK_EX)
        child = sp.Popen(['cat'], stdin=sp.PIPE, pass_fds=(parent.fileno(),))
    with child:
        attempt(BUN, 2)
    attempt(BUN, 0)
    with file.open() as held:
        fcntl.flock(held, fcntl.LOCK_EX)
        file.unlink()
        file.touch()
        for cmd in (PY, BUN):
            attempt(cmd, 3)
        file.unlink()
        file.symlink_to(wins.resolve())
        for cmd in (PY, BUN):
            attempt(cmd, 3)
        file.unlink()
    print('simultaneous actions, explicit inheritance control, replaced inode and symlink: pass')


DRAIN = Path('.git/bc-drain')
STATUS = DRAIN / 'write-status.json'
LOCK = DRAIN / 'write.lock'
MANIFEST = DRAIN / 'run.json'
IDLE = dict(phase='idle')
LIVE = dict(run='demo', manifest=str(MANIFEST), branch='main', updated=1, nextCheck=6000)
PROTECTED = ('mutation', 'landing', 'early', 'final', 'closeout', 'publication', 'release')


def git(*args, cwd='.'):
    return sp.check_output(['git', *args], cwd=cwd).decode().strip()


def head():
    return git('rev-parse', 'HEAD')


@contextmanager
def exclusive():
    with LOCK.open() as stream:
        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def publish(record):
    tmp = STATUS.with_suffix('.tmp')
    with tmp.open('w') as stream:
        json.dump(record, stream)
        stream.flush()
        os.fsync(stream)
    os.replace(tmp, STATUS)
    fd = os.open(DRAIN, os.O_RDONLY)
    try:
        os.fsync(fd)
    finally:
        os.close(fd)
    assert json.loads(STATUS.read_text()) == record


def phase(name):
    with exclusive():
        publish(IDLE if name == 'idle' else dict(LIVE, phase=name, expectedTip=head()))


def writable(now=5000):
    try:
        state = json.loads(STATUS.read_text())
        if state == IDLE:
            return True
        job = json.loads(MANIFEST.read_text())
        if 'pid' in job:
            os.kill(job.pop('pid'), 0)
            if job.pop('notification') != 'pipe' or (DRAIN / job.pop('marker')).exists():
                return False
        return (state == dict(LIVE, phase='safe', expectedTip=head()) and now <= state['nextCheck']
                and job == LIVE and git('branch', '--show-current') == state['branch'])
    except (OSError, ValueError, KeyError, TypeError):
        return False


def save(kind, crash):
    with exclusive():
        if not writable() or git('status', '--porcelain'):
            sys.exit(4)
        state = json.loads(STATUS.read_text())
        path = Path('work') / (kind + '.md')
        sibling = path.with_suffix('.md.lock')
        if kind == 'sequence':
            try:
                sibling.touch(exist_ok=False)
            except FileExistsError:
                sys.exit(4)
        path.write_text(crash)
        git('add', str(path))
        if crash == 'staged':
            os._exit(5)
        git('commit', '-qm', kind)
        if crash == 'committed':
            os._exit(5)
        if state != IDLE:
            publish(state | dict(expectedTip=head()))
        if kind == 'sequence':
            sibling.unlink()
        if crash == 'updated':
            os._exit(5)


def interrupted_driver(name):
    with exclusive():
        publish(dict(LIVE, phase=name, expectedTip=head()))
        if name == 'landing':
            git('commit', '--allow-empty', '-qm', 'interrupted')
        os._exit(5)


def run_child(code, target, *args):
    p = multiprocessing.get_context('spawn').Process(target=target, args=args)
    p.start()
    p.join(15)
    assert p.exitcode == code, (args, p.exitcode)


def states():
    def attempt(kind, crash='none', code=0):
        run_child(code, save, kind, crash)

    # A live job alone cannot renew the driver's check-in. Simulate elapsed time, not a long sleep.
    with sp.Popen(['cat'], stdin=sp.PIPE) as job:
        wait = dict(LIVE, pid=job.pid, marker='done', notification='pipe')
        MANIFEST.write_text(json.dumps(wait))
        phase('safe')
        print('wait', wait)
        assert job.poll() is None and writable() and not writable(6001)
        job.communicate()
        (DRAIN / 'done').touch()
        assert not writable()
    MANIFEST.write_text(json.dumps(LIVE))
    for name in ('idle', 'safe', *PROTECTED):
        phase(name)
        before = head()
        if name in PROTECTED:
            for kind in ('order', 'sequence'):
                attempt(kind, code=4)
            assert head() == before and not git('status', '--porcelain')
        git('commit', '--allow-empty', '-qm', 'outside')
        assert writable() == (name == 'idle'), name
        print('outside', name, writable())
    for name in ('landing', 'final', 'publication', 'release'):
        phase('safe')
        run_child(5, interrupted_driver, name)
        with exclusive():
            assert not writable() and json.loads(STATUS.read_text())['phase'] == name, name
    phase('final')
    STATUS.unlink()
    assert not writable()
    STATUS.mkdir()
    assert not writable()
    STATUS.rmdir()
    STATUS.write_text('{')
    assert not writable()
    phase('idle')
    sibling = Path('work/sequence.md.lock')
    sibling.write_text('unknown writer')
    with (DRAIN.parent / 'info/exclude').open('a') as excludes:
        print('work/sequence.md.lock', file=excludes)
    attempt('sequence', code=4)
    assert sibling.read_text() == 'unknown writer'
    sibling.unlink()  # created here, no live writer
    attempt('order', 'staged', 5)
    attempt('sequence', code=4)
    assert git('diff', '--cached', '--name-only') == 'work/order.md'
    git('commit', '-qm', 'explicit reconciliation')
    attempt('sequence')
    assert json.loads(STATUS.read_text()) == IDLE
    phase('safe')
    assert writable() and not writable(6001)
    MANIFEST.unlink()
    assert not writable()
    MANIFEST.write_text(json.dumps(LIVE | dict(run='other')))
    assert not writable()
    MANIFEST.write_text(json.dumps(LIVE))
    for kind in ('order', 'sequence'):
        attempt(kind, 'committed', 5)
        assert not writable() and git('log', '-1', '--format=%s') == kind
        if kind == 'sequence':
            assert sibling.exists() and not git('diff', 'HEAD')
            sibling.unlink()  # verified child exit and its exact commit above
        phase('safe')  # sample owner has inspected this commit
        attempt(kind, 'updated', 5)
        assert writable() and not git('status', '--porcelain')
    # Replay a moved target without dropping the two intervening owner commits.
    base = head()
    phase('landing')
    git('commit', '--allow-empty', '-qm', 'one')
    phase('safe')
    for kind in ('order', 'sequence'):
        attempt(kind)
    intervening = git('rev-list', '--reverse', base + '..HEAD').splitlines()
    assert not writable(6001) and writable()
    phase('landing')
    git('commit', '--allow-empty', '-qm', 'two')
    commits = [*intervening, head()]
    tree = git('rev-parse', 'HEAD^{tree}')
    phase('mutation')
    git('switch', '-qc', 'moved', base)
    git('commit', '--allow-empty', '-qm', 'outside target')
    git('cherry-pick', '--allow-empty', *commits)
    assert git('rev-parse', 'HEAD^{tree}') == tree, 'lost owner writes'
    print('replay', list(zip(commits, git('rev-list', '--reverse', 'HEAD~4..HEAD').splitlines(), strict=True)))
    git('switch', '-q', 'main')
    phase('idle')
    assert writable()
    print('restart, missing, unreadable, invalid, long wait, missed check, owner conflict, crash windows: pass')


def project(name):
    root = Path(name).resolve()
    (root / 'work').mkdir(parents=True)
    os.chdir(root)
    git('init', '-q', '-b', 'main')
    git('config', 'user.name', 'Fixture')
    git('config', 'user.email', 'test@example.org')
    git('commit', '--allow-empty', '-qm', 'start')
    DRAIN.mkdir()
    LOCK.touch()
    return root


INDEX = '.bc-agent/scripts/work_index.py'
LINE = Path('work/sequence.md')


def index(*args, cwd='.'):
    return sp.check_output([sys.executable, INDEX, *args], cwd=cwd)


def delivery(root):
    pack = root.parent / 'skills'
    for skill in ('bc-setup-project', 'bc-continue-work-sequence', 'bc-ready-to-done'):
        src = HERE.parents[3] / skill / 'body'
        shutil.copytree(src, pack / skill)
    helper = pack / 'bc-continue-work-sequence/checkpoint.py'
    deployed = root.parent / 'deployed'
    deployed.symlink_to(pack, target_is_directory=True)
    alias = root.parent / 'alias'
    alias.symlink_to(deployed / helper.parent.name, target_is_directory=True)
    Path(INDEX).parent.mkdir(parents=True)
    shutil.copy(pack / 'bc-setup-project/work_index.py', INDEX)
    for path in [*pack.glob('*/SKILL.md'), helper, Path(INDEX)]:
        print(path.resolve(), hashlib.sha256(path.read_bytes()).hexdigest())
    Path('AGENTS.md').write_text('Sequence coordination: managed-v1\n')
    Path('.bc-agent/AGENTS.md').write_text('# demo\n\nStages: now, next, later\n')
    Path('work/README.md').write_text('<!-- work-index:start -->\n<!-- work-index:end -->\n')
    Path('work/0-ideas.md').touch()
    slug = '012-intro'
    item = Path('work/1-ready/012-intro.md')
    item.parent.mkdir()
    item.write_text('# Intro\n\nWhy: docs.\nDone when: published.\nStage: now\nBlocked by: nothing\n'
                    'Planned: bc-draft-to-ready 2026-12-27\n\n## Steps\n\n- [ ] Write intro\n')
    plan = dict(version=1, batches=dict(docs=dict(items=[slug])), steps=[
        dict(id='pause', kind='break'), dict(id='write', kind='deliver', batch='docs')])
    LINE.write_text(f'Notes\n```sequence\n{json.dumps(plan)}\n```\n')
    index()
    git('add', '.')
    git('commit', '-qm', 'named delivery')
    phase('idle')
    MANIFEST.write_text(json.dumps(LIVE))

    def checkpoint(script, **values):
        with exclusive():
            if not writable():
                return False
            before = head(), STATUS.read_bytes()
            data = json.loads(index('--json', '--no-history'))
            seq = data['sequence']
            req = dict(main=str(root), branch='main', explicit=True, authorized=True, action='next',
                       revision=seq['revision'], verified=seq['progress']) | values
            out = sp.check_output([sys.executable, script, root], input=json.dumps(req).encode(), cwd=pack)
            assert before == (head(), STATUS.read_bytes())
            print('checkpoint', script, data['format_version'], values.get('action', 'next'))
            return json.loads(out)['sequence']['progress']

    assert checkpoint(helper)['stop']['kind'] == 'break'
    git('commit', '-qam', 'existing progress')
    record = dict(path=str(item.relative_to('work')), blocked_by='nothing', effect='outstanding',
                  evidence='named request')
    request = dict(items=[slug], members={slug: record})
    # Observe today's helper directly in a second disposable checkout, without our interlock.
    legacy = root.parent / 'legacy'
    git('clone', '-q', '--no-local', '.', str(legacy))
    seq = json.loads(index('--json', '--no-history', cwd=legacy))['sequence']
    raw = dict(main=str(legacy), branch='main', explicit=True, authorized=True, action='next',
               revision=seq['revision'], verified=seq['progress'], **request)
    (legacy / DRAIN).mkdir()
    (legacy / STATUS).write_text(json.dumps(dict(LIVE, phase='final', expectedTip=head())))
    print('policy', legacy / 'AGENTS.md', 'identity', git('rev-parse', '--show-toplevel', cwd=legacy),
          'cwd', pack, 'alias', alias)
    for label, env in [('redirect', {'GIT_COMMON_DIR': str(root / '.git')}), ('legacy', {})]:
        trial = sp.run([sys.executable, helper, legacy], input=json.dumps(raw).encode(), cwd=pack,
                       env=os.environ | env, capture_output=True)
        print(label, trial.returncode, trial.stderr.decode().strip(), git('status', '--porcelain', cwd=legacy))
    pin = checkpoint(alias / 'checkpoint.py', **request)
    assert pin['current']['id'] == 'write' and pin['completed'][0]['id'] == 'pause'
    expected = LINE.read_bytes()
    prefix, progress = expected.split(b'```progress\n')
    committed = sp.check_output(['git', 'show', 'HEAD:work/sequence.md'])
    assert prefix == committed.split(b'```progress\n')[0]
    assert json.loads(progress.removesuffix(b'```\n')) == pin
    phase('safe')
    phase('mutation')
    active = Path('work/2-active') / item.name
    active.parent.mkdir()
    item.rename(active)
    index()
    git('add', 'work/1-ready', 'work/2-active', 'work/README.md')
    git('commit', '-qm', 'claim')
    phase('safe')
    phase('landing')
    source = Path('intro.txt')
    source.write_text('reviewed\n')
    active.write_text(active.read_text().replace('[ ]', '[x]'))
    index()
    git('add', str(active), str(source), 'work/README.md')
    git('commit', '-qm', 'landing')
    approved = head()
    print('landing', approved, 'progress', hashlib.sha256(expected).hexdigest())

    def exact(tip):
        return (head() == tip and git('status', '--porcelain', '-uall') == 'M work/sequence.md'
                and not git('diff', '--cached', '--name-only') and LINE.read_bytes() == expected
                and git('show', f'{tip}:intro.txt') == 'reviewed')

    def blocked():
        assert not checkpoint(helper, **request)
        save = sp.run([*BUN, LOCK, identity(LOCK.stat()), 'line-save'], input=b'xx', stdout=sp.PIPE)
        assert save.returncode == 4 and LINE.read_bytes() == expected
        print('checkpoint and save refused:', json.loads(STATUS.read_text())['phase'])

    phase('early')
    index('--check')
    gate = ['sh', '-ec', 'test -z "$(git status --porcelain)"; grep -qx reviewed intro.txt']
    assert sp.run(gate).returncode != 0
    print('authoritative --check passed; clean gate refused', git('status', '--porcelain'))
    copy = root.parent / 'checks'
    git('clone', '-q', '--no-local', '--no-checkout', '.', str(copy))

    def check(tip, name):
        assert exact(tip)
        git('checkout', '-q', '--detach', tip, cwd=copy)
        assert git('rev-parse', 'HEAD', cwd=copy) == tip
        with sp.Popen([sys.executable, INDEX, '--check'], cwd=copy) as running:
            blocked()
            assert running.wait() == 0
        sp.run(gate, cwd=copy, check=True)
        assert exact(tip) and not git('status', '--porcelain', cwd=copy)
        evidence = dict(phase=name, tip=tip, tree=git('rev-parse', 'HEAD^{tree}', cwd=copy),
                        gate=gate, index='--check', result='pass')
        with (DRAIN / 'checks.jsonl').open('a') as log:
            print(json.dumps(evidence), file=log)
        print(evidence)

    check(approved, 'early')
    phase('safe')
    assert writable()
    for path, old in ((LINE, b'Notes'), (LINE, b'write'), (source, b'reviewed')):
        original = path.read_bytes()
        path.write_bytes(original.replace(old, b'changed', 1))
        assert not exact(approved), old
        path.write_bytes(original)
    source.unlink()
    assert not exact(approved)
    source.write_text('reviewed\n')
    extra = Path('extra')
    extra.touch()
    assert not exact(approved)
    git('add', 'extra')
    assert not exact(approved)
    git('rm', '--cached', '-q', 'extra')
    extra.unlink()
    phase('final')
    check(approved, 'final')
    phase('closeout')
    done = Path('work/3-done/2026-12') / item.name
    done.parent.mkdir(parents=True)
    active.rename(done)
    with done.open('a') as stream:
        stream.write('\n## Outcome\n\nIntro published locally.\n')
    index()
    git('add', str(active), str(done), 'work/README.md')
    git('commit', '-qm', 'local closeout')
    closed = head()
    git('fetch', '-q', 'origin', cwd=copy)
    phase('closeout')
    check(closed, 'closeout')
    phase('release')
    blocked()
    phase('idle')
    record.update(path=str(done.relative_to('work')), effect='complete', run='demo', ownership='released')
    result = checkpoint(helper, **request, action='complete', owner='same-run', effect='complete', reason='local closeout')
    assert result['completed'][-1]['id'] == 'write' and head() == closed
    print(git('log', '--format=%H %s'))


if __name__ == '__main__':
    if not __debug__:
        sys.exit('Run without -O: assertions drive the sample.')
    if len(sys.argv) == 4:
        sys.exit(contender(Path(sys.argv[1]), *sys.argv[2:]))
    with tempfile.TemporaryDirectory(prefix='coordination-') as scratch:
        for key in list(os.environ):
            if key.startswith('GIT_'):
                del os.environ[key]
        os.environ.update(GIT_CONFIG_GLOBAL=str(Path(scratch) / 'gitconfig'), GIT_CONFIG_NOSYSTEM='1',
                          HOME=scratch, XDG_CONFIG_HOME=scratch)
        os.chdir(scratch)
        print(platform.platform(), socket.gethostname(), Path.cwd(), sys.version, git('--version'),
              sp.check_output(['bun', '--version']).decode())
        sp.run(['df', '-T', '.'] if sys.platform == 'linux' else ['df', '.'])
        routes()
        Path('locks').mkdir()
        locks(Path('locks'))
        project('status')
        states()
        delivery(project('../delivery'))
