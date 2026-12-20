"""Exercise the installed client from outside its project, never a live queue."""
from concurrent.futures import ThreadPoolExecutor
import hashlib
from itertools import permutations
import json
import os
from pathlib import Path
import runpy
import shutil
import subprocess
import sys

import pytest

CONCEPTS = Path(__file__).resolve().parents[2]
SCRIPT = CONCEPTS / 'bc-continue-work-sequence/body/checkpoint.py'
checkpoint = runpy.run_path(str(SCRIPT))['checkpoint']
TASK = dict(id='read', kind='task', text='Read handoffs')
BREAK = dict(id='pause', kind='break')


def document(steps, newline='\n'):
    plan = json.dumps(dict(version=1, batches={}, steps=steps))
    return f'Notes é\n```sequence\n{plan}\n```\nTail'.replace('\n', newline).encode()


def git(root, *args):
    return subprocess.check_output(['git', '-c', 'user.name=Fixture', '-c', 'user.email=test@example.org',
                                    '-c', 'commit.gpgsign=false', *args], cwd=root)


@pytest.fixture
def project(tmp_path):
    root = tmp_path / 'project'
    (root / 'work').mkdir(parents=True)
    (root / '.bc-agent/scripts').mkdir(parents=True)
    (root / '.bc-agent/AGENTS.md').write_text('# demo\n\nStages: now, next, later\n')
    shutil.copy(CONCEPTS / 'bc-setup-project/body/work_index.py', root / '.bc-agent/scripts')
    (root / 'work/sequence.md').write_bytes(document([TASK, BREAK], '\r\n'))
    git(root, 'init', '-q', '-b', 'main')
    git(root, 'commit', '--allow-empty', '-qm', 'fixture')
    return root


def reader(root, candidate=None):
    args = ['--sequence-stdin'] if candidate is not None else []
    data = json.loads(subprocess.check_output([
        sys.executable, root / '.bc-agent/scripts/work_index.py', '--json', '--no-history',
        *args, root / 'work'], input=candidate, cwd=root.parent))
    return data if candidate is not None else data['sequence']


def test_read_only_candidate(project):
    candidate = document([BREAK])
    assert reader(project, candidate)['revision'] == hashlib.sha256(candidate).hexdigest()
    assert reader(project, candidate + b'\n```')['status'] == 'invalid'
    assert reader(project)['plan']['steps'] == [TASK, BREAK]


def request(root, **values):
    seq = reader(root)
    return dict(main=str(root), branch='main', explicit=True, authorized=True, action='next',
                revision=seq['revision'], verified=seq['progress']) | values


def save(root, **values):
    result = checkpoint(root, request(root, **values))
    assert result['sequence'] == reader(root)
    return result['sequence']['progress']


def test_pin(project):
    source = project / 'work/sequence.md'
    original = source.read_bytes()
    stale = request(project)
    assert save(project)['current'] == dict(id='read', assignment=dict(step=TASK))
    assert source.read_bytes().startswith(original + b'\r\n```progress\r\n')
    assert reader(project)['pending'] is False
    pinned = source.read_bytes()
    with pytest.raises(ValueError, match='stale'):
        checkpoint(project, stale)
    assert source.read_bytes() == pinned


def edit(root, steps):
    path = root / 'work/sequence.md'
    original = path.read_bytes()
    path.write_bytes(document(steps, '\r\n') + original.split(b'Tail', 1)[1])


@pytest.mark.parametrize('suffix', [[], [BREAK], [BREAK, dict(BREAK, id='again')]])
def test_edit_while_pinned_and_breaks(project, suffix):
    pin = save(project)
    edit(project, [TASK, *suffix])
    outcome = 'Verified handoffs in the run log'
    done = save(project, action='complete', owner='same-run', effect='complete', reason=outcome)
    assert done['completed'] == [dict(pin['current'], outcome=outcome)]
    assert done['seen'] == pin['seen'] and done['current'] is done['stop'] is None
    for i, step in enumerate(suffix):
        stopped = save(project)
        assert stopped['current'] is None
        assert [r['id'] for r in stopped['completed']] == ['read', *[s['id'] for s in suffix[:i+1]]]
        assert stopped['stop'] == dict(kind='break', reason='Session break', at=step['id'],
                                       next=suffix[i+1]['id'] if i+1 < len(suffix) else None)
    finished = save(project, emptyConfirmed=True)
    assert finished['stop'] == dict(kind='finished', reason='No remaining steps',
                                    at=(suffix or [TASK])[-1]['id'], next=None)
    edit(project, [TASK, *suffix, dict(TASK, id='added')])
    assert reader(project)['progress'] == finished
    assert save(project)['current']['id'] == 'added'


def refused(root, match, **values):
    path = root / 'work/sequence.md'
    original = path.read_bytes()
    with pytest.raises(ValueError, match=match):
        checkpoint(root, request(root, **values))
    assert path.read_bytes() == original


def test_live_writer_and_recovery(project):
    refused(project, 'explicit', explicit=False)
    pin = save(project)
    for owner in [None, 'possibly-live']:
        refused(project, 'coordination', action='decision', owner=owner, reason='competing invocation')
        refused(project, 'coordination', action='complete', owner=owner, effect='complete', reason='done')
    refused(project, 'effect', action='resume', owner='confirmed-inactive')
    refused(project, 'effect', action='complete', owner='confirmed-inactive', effect='unknown', reason='unsure')
    stopped = save(project, action='decision', owner='confirmed-inactive', effect='unknown', reason='verify receipt')
    assert stopped == dict(pin, stop=dict(kind='decision', reason='verify receipt', at='read', next='read'))
    refused(project, 'coordination', action='resume', effect='outstanding')
    resumed = save(project, action='resume', owner='confirmed-inactive', effect='outstanding')
    assert resumed == pin
    done = save(project, action='complete', owner='confirmed-inactive', effect='complete', reason='receipt 42')
    assert done['current'] is done['stop'] is None
    assert done['completed'] == [dict(pin['current'], outcome='receipt 42')]


@pytest.mark.parametrize('kind', ['blocked', 'decision'])
@pytest.mark.parametrize('pinned', [False, True])
def test_stop_and_explicit_return(project, kind, pinned):
    owner = {'owner': 'same-run', 'effect': 'outstanding'} if pinned else {}
    prior = save(project)['current'] if pinned else None
    args = dict(action=kind, reason='needs approval', **owner)
    stopped = save(project, **args)
    assert stopped['current'] == prior
    assert stopped['stop'] == dict(kind=kind, at='read', next='read', reason='needs approval')
    if pinned:
        owner['owner'] = 'confirmed-inactive'
    assert save(project, **(args | owner)) == stopped
    resumed = save(project, action='resume' if pinned else 'next', **owner)
    assert resumed['stop'] is None
    assert resumed['current'] == dict(id='read', assignment=dict(step=TASK))


def test_first_break_and_generated_suffix_replacements(project):
    path = project / 'work/sequence.md'
    tasks = [dict(TASK, id=name) for name in ('old', 'second', 'insert')]
    path.write_bytes(document([BREAK, *tasks[:2]], '\r\n'))
    first = save(project)
    assert first['stop'] == dict(kind='break', at='pause', next='old', reason='Session break')
    initial = path.read_bytes()
    for size in range(len(tasks)+1):
        for suffix in permutations(tasks, size):
            path.write_bytes(initial)
            edit(project, [BREAK, *suffix])
            if not suffix:
                refused(project, 'empty remainder')
            result = checkpoint(project, request(project, emptyConfirmed=True))
            target = suffix[0]['id'] if suffix else None
            assert result['hint'] == dict(old='old', new=target)
            after = reader(project)['progress']
            assert after['completed'] == first['completed']
            if suffix:
                assert after['stop'] is None
                assert after['current'] == dict(id=target, assignment=dict(step=suffix[0]))
            else:
                assert after['stop']['kind'] == 'finished' and after['current'] is None


def test_refuse_other_checkout_and_untrusted_history(project):
    git(project, 'add', '.')
    git(project, 'commit', '-qm', 'initial plan')
    clone = project.parent / 'clone'
    git(project, 'clone', '-q', str(project), str(clone))
    refused(clone, 'authoritative', main=str(project))
    git(project, 'switch', '-qc', 'other')
    refused(project, 'branch')
    git(project, 'switch', '-q', 'main')
    # A linked checkout has a .git file, not its own repository directory.
    (clone / '.git').rename(clone / 'gitdir')
    (clone / '.git').write_text('gitdir: gitdir\n')
    refused(clone, 'linked')
    pin = save(project)
    refused(project, 'evidence', verified=dict(pin, current=None), owner='same-run',
            action='complete', effect='complete', reason='done')
    git(project, 'commit', '-qam', 'pinned')
    edit(project, [TASK, dict(BREAK, id='new')])
    done = save(project, action='complete', owner='same-run', effect='complete', reason='done')
    git(project, 'commit', '-qam', 'recorded')
    path = project / 'work/sequence.md'
    path.write_bytes(path.read_bytes().replace(b'"outcome":"done"', b'"outcome":"other"'))
    assert reader(project)['progress'] != done
    refused(project, 'history')
    path.write_bytes(document([TASK, BREAK]))
    assert reader(project)['status'] == 'ready'
    refused(project, 'history')


@pytest.mark.parametrize('point', ['sync', 'lock', 'source', 'author', 'temp', 'partial', 'rename', 'readback'])
def test_interrupted_pin(project, monkeypatch, point):
    work = project / 'work'
    path = work / 'sequence.md'
    original = path.read_bytes()
    lock = work / 'sequence.md.lock'
    sync, replace = os.fsync, os.replace
    foreign = b'other writer'

    def interrupt(fd):
        sync(fd)
        temp, = work.glob('.sequence-*')
        if point == 'sync':
            raise OSError('disk error')
        if point in ('lock', 'temp', 'source'):
            victim = {'lock': lock, 'temp': temp, 'source': path}[point]
            victim.unlink()
            victim.write_bytes(original if victim == path else foreign)
        if point == 'author':
            path.write_bytes(original + foreign)
        if point == 'partial':
            temp.write_bytes(b'partial')

    def rename(src, dst):
        if point == 'rename':
            raise OSError('interrupted')
        replace(src, dst)
        if point == 'readback':
            dst.write_bytes(foreign)

    args = request(project)
    with monkeypatch.context() as patch:
        patch.setattr(os, 'fsync', interrupt)
        patch.setattr(os, 'replace', rename)
        with pytest.raises((ValueError, OSError)):
            checkpoint(project, args)
    assert path.read_bytes() == {'readback': foreign, 'author': original + foreign}.get(point, original)
    assert (lock.read_bytes() if lock.exists() else None) == (foreign if point == 'lock' else None)
    assert [p.read_bytes() for p in work.glob('.sequence-*')] == ([foreign] if point == 'temp' else [])


def test_authority_and_diagnosed_next(project):
    path = project / 'work/sequence.md'
    batch = dict(id='build', kind='deliver', batch='docs')
    path.write_bytes(document([TASK, batch]).replace(b'"batches": {}', b'"batches": {"docs":{"items":["012-intro"]}}'))
    refused(project, 'authority', authorized=False)
    save(project)
    refused(project, 'authority', action='resume', owner='confirmed-inactive', effect='outstanding', authorized=False)
    save(project, action='complete', owner='same-run', effect='complete', reason='log')
    refused(project, 'docs: missing or ambiguous member')
    path.write_bytes(document([dict(TASK, kind='investigate')]))
    refused(project, 'unsupported')


def cli(project, args):
    return subprocess.run([sys.executable, SCRIPT, project], input=json.dumps(args),
                          capture_output=True, text=True, cwd=project.parent)


def test_competing_invocations(project):
    args = request(project)
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda _: cli(project, args), range(2)))
    assert sorted(r.returncode for r in results) == [0, 1]
    winner, loser = sorted(results, key=lambda r: r.returncode)
    assert 'lock' in loser.stderr or 'stale revision' in loser.stderr
    assert json.loads(winner.stdout)['sequence'] == reader(project)
    refused(project, 'coordination')
    assert save(project, action='complete', effect='complete', owner='same-run', reason='log')['current'] is None


def test_source_and_lock_refusals(project):
    path = project / 'work/sequence.md'
    lock = project / 'work/sequence.md.lock'
    args = request(project)

    def stops(message):
        before = path.read_bytes() if path.exists() else None
        result = cli(project, args)
        assert result.returncode == 1 and message in result.stderr and not result.stdout
        assert (path.read_bytes() if path.exists() else None) == before

    lock.write_bytes(b'old lock')
    os.utime(lock, (1, 1))
    stops('sequence.md.lock')
    assert lock.read_bytes() == b'old lock'
    lock.unlink()
    lock.symlink_to(path)
    stops('sequence.md.lock')
    assert lock.is_symlink()
    lock.unlink()
    path.unlink()
    stops('missing sequence.md')
    path.write_bytes(b'bad')
    stops('invalid')
    path.write_bytes(document([TASK]))
    save(project)
    path.write_bytes(path.read_bytes().replace(b'Read handoffs', b'Different task', 1))
    stops('conflict')
    script = project / '.bc-agent/scripts/work_index.py'
    script.write_text('print("{}")')
    stops('unsupported reader')
    assert not lock.exists()


def test_noop_resume_verifies_candidate_support(project):
    save(project)
    args = request(project, action='resume', owner='same-run', effect='outstanding')
    script = project / '.bc-agent/scripts/work_index.py'
    # Old reader ignores candidate bytes; it cannot safely support continuation.
    script.write_text('print(' + repr(json.dumps({'sequence': reader(project)})) + ')')
    result = cli(project, args)
    assert result.returncode == 1 and 'reader' in result.stderr


def test_progress_only_and_protected_drift(project):
    path = project / 'work/sequence.md'
    original = document([TASK, BREAK])
    path.write_bytes(original)
    pin = save(project)
    trailer = b'\nAfter progress.\n'
    path.write_bytes(path.read_bytes() + trailer)
    args = request(project, action='complete', effect='complete', owner='same-run', reason='done')
    path.write_bytes(path.read_bytes().replace(b'Read handoffs', b'Rewrite both'))
    args['revision'] = reader(project)['revision']
    assert reader(project)['status'] == 'running'
    with pytest.raises(ValueError, match='evidence'):
        checkpoint(project, args)
    path.write_bytes(path.read_bytes().replace(b'Rewrite both', b'Read handoffs'))
    done = save(project, action='complete', effect='complete', owner='same-run', reason='done')
    assert done['completed'] == [dict(pin['current'], outcome='done')]
    assert path.read_bytes().startswith(original + b'\n```progress\n')
    assert path.read_bytes().endswith(b'\n```\n' + trailer)


def test_invalid_transitions_leave_pin_intact(project):
    save(project)
    refused(project, 'effect', action='decision', owner='same-run', effect='complete', reason='skip')
    refused(project, 'invalid', action='complete', owner='same-run', effect='complete', reason=' ')
    refused(project, '2 MiB', action='complete', owner='same-run', effect='complete', reason='x' * 2**21)


def test_author_wins_before_pin_and_break_cannot_autoresume(project):
    prior = request(project)
    path = project / 'work/sequence.md'
    edited = document([BREAK, TASK])
    path.write_bytes(edited)
    with pytest.raises(ValueError, match='stale revision'):
        checkpoint(project, prior)
    assert path.read_bytes() == edited
    assert save(project)['stop']['next'] == 'read'
    refused(project, 'explicit', explicit=False)
    assert save(project)['current']['assignment']['step'] == TASK


@pytest.mark.parametrize('gap', ['fence', 'json', 'deleted'])
@pytest.mark.parametrize('prior', [None, 'pinned', 'completed'])
def test_repaired_history(project, gap, prior):
    path = project / 'work/sequence.md'
    original = path.read_bytes()
    if prior:
        save(project)
        if prior == 'completed':
            save(project, action='complete', owner='same-run', effect='complete', reason='done')
    git(project, 'add', 'work/sequence.md')
    git(project, 'commit', '-qm', 'before gap')
    before = git(project, 'rev-parse', 'HEAD').decode().strip()
    if gap == 'deleted':
        path.unlink()
    elif gap == 'json':
        path.write_bytes(original.replace(b'{', b'{?', 1))
    else:
        path.write_bytes(original.replace(b'```sequence', b'``sequence'))
    git(project, 'commit', '-qam', 'gap')
    path.write_bytes(original)
    git(project, 'add', 'work/sequence.md')
    git(project, 'commit', '-qm', 'repaired plan')
    if prior:
        refused(project, f'{before}.*{prior} history diverged')
    else:
        assert save(project)['current']['assignment']['step'] == TASK


@pytest.mark.parametrize('damage', ['truncated', 'conflict', 'missing-blob'])
def test_uncertain_history(project, damage):
    path = project / 'work/sequence.md'
    original = path.read_bytes()
    save(project)
    if damage == 'truncated':
        path.write_bytes(original + b'\n```progress\n{')
    elif damage == 'conflict':
        path.write_bytes(path.read_bytes().replace(b'Read handoffs', b'Changed', 1))
    git(project, 'add', 'work/sequence.md')
    git(project, 'commit', '-qm', damage)
    commit = git(project, 'rev-parse', 'HEAD').decode().strip()
    path.write_bytes(original)
    if damage == 'missing-blob':
        blob = git(project, 'rev-parse', 'HEAD:work/sequence.md').decode().strip()
        (project / '.git/objects' / blob[:2] / blob[2:]).unlink()
        refused(project, f'{commit}.*history read failed.*git')
    else:
        reason = 'conflict' if damage == 'conflict' else 'invalid'
        refused(project, f'{commit}.*{reason}')
