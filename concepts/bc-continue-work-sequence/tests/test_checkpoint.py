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
def project(tmp_path, monkeypatch):
    monkeypatch.setenv('GIT_CONFIG_GLOBAL', str(tmp_path / 'gitconfig'))
    monkeypatch.delenv('GIT_CONFIG_COUNT', raising=False)
    root = tmp_path / 'project'
    (root / 'work').mkdir(parents=True)
    (root / '.bc-agent/scripts').mkdir(parents=True)
    (root / '.bc-agent/AGENTS.md').write_text('# demo\n\nStages: now, next, later\n')
    shutil.copy(CONCEPTS / 'bc-setup-project/body/work_index.py', root / '.bc-agent/scripts')
    (root / 'work/sequence.md').write_bytes(document([TASK, BREAK], '\r\n'))
    git(root, 'init', '-q', '-b', 'main')
    (root / 'AGENTS.md').write_text('Sequence coordination: standalone-v1\n')
    git(root, 'add', 'AGENTS.md')
    git(root, 'commit', '-qm', 'fixture')
    evidence = root / '.git/bc-drain/checkout.json'
    evidence.parent.mkdir()
    evidence.write_text(json.dumps(dict(version=1, project=git(root, 'rev-parse', 'HEAD').decode().strip(),
                                        main=str(root), branch='main', policy='standalone-v1')))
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


def installed_client(root):
    # Supply a test pack for protocol variations; a project file cannot extend the reader.
    skills = root.parent / 'skills'
    setup = skills / 'bc-setup-project'
    helper = skills / 'bc-continue-work-sequence/checkpoint.py'
    setup.mkdir(parents=True, exist_ok=True)
    helper.parent.mkdir(exist_ok=True)
    shutil.copy(SCRIPT, helper)
    shutil.copy(CONCEPTS / 'bc-setup-project/body/sequence_policy.py', setup)
    shutil.copytree(root / '.bc-agent/scripts', setup, dirs_exist_ok=True)
    return runpy.run_path(str(helper))['checkpoint']


def refused(root, match, client=checkpoint, **values):
    path = root / 'work/sequence.md'
    original = path.read_bytes()
    with pytest.raises(ValueError, match=match):
        client(root, request(root, **values))
    assert path.read_bytes() == original


@pytest.mark.parametrize('move_to_task', [False, True])
def test_reviewed_break_repair(project, move_to_task):
    note = dict(BREAK, text='  Review “café”\nthen stop  ')
    pin = save(project)['current']
    edit(project, [TASK, note])
    done = save(project, action='complete', owner='same-run', effect='complete', reason='log')
    assert done['completed'] == [dict(pin, outcome='log')]
    refused(project, 'pause.*repair')
    decision = dict(action='decision', reason='Review break repair', authorized=False)
    stopped = save(project, **decision)
    assert stopped == dict(done, seen=reader(project)['planRevision'],
                           stop=dict(kind='decision', at='pause', next='pause', reason=decision['reason']))
    later = dict(TASK, id='later')
    edit(project, [TASK, note, later])
    assert save(project, **decision) == dict(stopped, seen=reader(project)['planRevision'])
    assert reader(project)['plan']['steps'][1] == note
    refused(project, 'pause.*repair', emptyConfirmed=True)
    stale = request(project, **decision)
    task = dict(id='review', kind='task', text=note['text'])
    edit(project, [TASK, task, BREAK, later] if move_to_task else [TASK, BREAK, later])
    path = project / 'work/sequence.md'
    repaired = path.read_bytes()
    with pytest.raises(ValueError, match='stale revision'):
        checkpoint(project, stale)
    assert path.read_bytes() == repaired
    if move_to_task:
        refused(project, 'authority', authorized=False)
        result = checkpoint(project, request(project))
        assert result['hint'] == dict(old='pause', new='review')
        assert result['sequence']['progress']['current'] == dict(id='review', assignment=dict(step=task))
        done = save(project, action='complete', owner='same-run', effect='complete', reason='review log')
    after = save(project)
    assert after['completed'] == done['completed'] + [dict(id='pause', assignment=dict(step=BREAK), outcome='Session break')]
    assert after['stop'] == dict(kind='break', at='pause', next='later', reason='Session break')


def test_inserted_break_overrides_hint_and_only_one_writer_stops(project):
    first = dict(BREAK, id='first')
    edit(project, [first, TASK])
    prior = save(project)
    edit(project, [first, dict(BREAK, text='Note'), TASK])
    refused(project, 'pause.*repair')
    args = request(project, action='decision', reason='Review break repair')
    result = competing_invocations(project, args)
    assert result['hint'] == dict(old='read', new='pause')
    stopped = result['sequence']['progress']
    assert stopped['completed'] == prior['completed']
    assert stopped['stop'] == dict(kind='decision', at='pause', next='pause', reason=args['reason'])
    refused(project, 'pause.*repair')


def test_completed_legacy_break_is_history_not_work(project):
    old = dict(BREAK, text='Old instruction')
    path = project / 'work/sequence.md'
    edit(project, [old, TASK])
    seq = reader(project)
    record = dict(id='pause', assignment=dict(step=old), outcome='Session break')
    progress = dict(seq['progress'], seen=seq['planRevision'], completed=[record],
                    stop=dict(kind='break', at='pause', next='read', reason='Session break'))
    path.write_bytes(path.read_bytes() + f'\r\n```progress\r\n{json.dumps(progress)}\r\n```\r\n'.encode())
    git(project, 'add', 'work/sequence.md')
    git(project, 'commit', '-qm', 'Old writer consumed a note')
    assert reader(project, path.read_bytes())['progress'] == progress
    edit(project, [old, TASK, dict(BREAK, id='end')])
    assert save(project) == dict(progress, seen=reader(project)['planRevision'], stop=None,
                                 current=dict(id='read', assignment=dict(step=TASK)))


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
    refused(clone, 'setup')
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


@pytest.mark.parametrize('point', ['sync', 'lock', 'source', 'author', 'temp', 'partial', 'rename', 'readback',
                                   'decision-lock'])
def test_interrupted_pin(project, monkeypatch, point):
    work = project / 'work'
    path = work / 'sequence.md'
    if point == 'decision-lock':
        point = 'lock'
        edit(project, [dict(BREAK, text='Review me')])
        args = request(project, action='decision', reason='Review break repair')
    else:
        args = request(project)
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


def cli(project, args):
    return subprocess.run([sys.executable, SCRIPT, project], input=json.dumps(args),
                          capture_output=True, text=True, cwd=project.parent)


@pytest.mark.parametrize('authorized', [True, False, None])
@pytest.mark.parametrize('text', ['/bc-council-find-bugs', 'Review “café”\n$(example)', None])
def test_break_consumption_depends_only_on_text(project, text, authorized):
    step = BREAK if text is None else dict(BREAK, text=text)
    edit(project, [step])
    path = project / 'work/sequence.md'
    before = path.read_bytes()
    args = request(project, authorized=authorized, emptyConfirmed=True)
    if authorized is None:
        del args['authorized']
    result = cli(project, args)
    if text is not None:
        assert result.returncode == 1 and not result.stdout
        assert 'pause' in result.stderr and 'repair' in result.stderr
        assert path.read_bytes() == before
    else:
        assert result.returncode == 0
        progress = reader(project)['progress']
        assert progress['completed'] == [dict(id='pause', assignment=dict(step=BREAK), outcome='Session break')]
        assert progress['stop'] == dict(kind='break', at='pause', next=None, reason='Session break')
    assert list(path.parent.iterdir()) == [path]


def competing_invocations(project, args):
    with ThreadPoolExecutor(max_workers=2) as pool:
        results = list(pool.map(lambda _: cli(project, args), range(2)))
    assert sorted(r.returncode for r in results) == [0, 1]
    winner, loser = sorted(results, key=lambda r: r.returncode)
    assert 'lock' in loser.stderr or 'stale revision' in loser.stderr
    result = json.loads(winner.stdout)
    assert result['sequence'] == reader(project)
    return result


def test_competing_invocations(project):
    competing_invocations(project, request(project))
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
    client = installed_client(project)
    script = project.parent / 'skills/bc-setup-project/work_index.py'
    script.write_text('print("{}")')
    refused(project, 'unsupported reader', client=client)
    assert not lock.exists()


def test_noop_resume_verifies_candidate_support(project):
    save(project)
    client = installed_client(project)
    script = project.parent / 'skills/bc-setup-project/work_index.py'
    # Old reader ignores candidate bytes; it cannot safely support continuation.
    script.write_text('print(' + repr(json.dumps({'sequence': reader(project)})) + ')')
    refused(project, 'reader', client=client, action='resume', owner='same-run', effect='outstanding')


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


INTRO, INDEX = '012-intro', '018-index'
NAMES = [INTRO, INDEX]
PLAN = dict(id='prep', kind='plan', batch='docs')
BUILD = dict(id='first', kind='deliver', batch='docs')
LIVE = dict(live=dict(folder='ready', take=2, exclude=['001-other']))


def batch(root, steps, definition, tail=b''):
    path = root / 'work/sequence.md'
    (root / 'work/0-ideas.md').touch()
    plan = json.dumps(dict(version=1, batches=dict(docs=definition), steps=steps))
    path.write_bytes(f'```sequence\n{plan}\n```\n'.encode() + tail)
    return path


def item(root, name, folder='1-ready', blocked='nothing', extra=''):
    path = root / 'work' / folder / (name + '.md')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f'# {name}\n\nWhy: docs.\nDone when: published.\nStage: now\nBlocked by: {blocked}\n{extra}\n')
    return dict(path=str(path.relative_to(root / 'work')), blocked_by=blocked,
                effect='outstanding', evidence='verified original request and clean run log')


@pytest.mark.parametrize('definition', [dict(items=NAMES), LIVE])
def test_first_subset_freezes_whole_batch(project, definition):
    first = dict(BUILD, items=[INTRO])
    batch(project, [first, BREAK, dict(BUILD, id='second', items=[INDEX])], definition)
    item(project, '001-other')
    item(project, INDEX)
    members = {INTRO: item(project, INTRO)}
    assert reader(project)['batches']['docs']['items'] == NAMES
    pin = save(project, items=NAMES, members=members)
    assert pin['current']['assignment'] == dict(step=first, batch=definition, items=NAMES)
    assert pin['frozen'] == ({'docs': NAMES} if definition == LIVE else {})


def close(root, name, record):
    (root / 'work' / record['path']).unlink()
    return dict(item(root, name, '3-done/2026-12'), effect='complete', evidence='review, gate and release log')


@pytest.mark.parametrize('count', range(3))
@pytest.mark.parametrize('order', list(permutations(NAMES)))
def test_interruption_returns_only_proven_outstanding(project, count, order):
    batch(project, [BUILD], LIVE)
    members = {n: item(project, n) for n in order}
    save(project, items=NAMES, members=members)
    item(project, '002-new')
    for name in order[:count]:
        members[name] = close(project, name, members[name])
    for n in NAMES:
        members[n].update(run='request 31 / run 41', ownership='released' if n in order[:count] else 'before-claim')
    remaining = [n for n in NAMES if n not in order[:count]]
    values = dict(items=NAMES, members=members, action='resume', owner='confirmed-inactive', effect='outstanding')
    if remaining:
        result = checkpoint(project, request(project, **values))
        assert result['outstanding'] == remaining
        refused(project, 'outstanding', **(values | dict(action='complete', effect='complete', reason='all done')))
    else:
        refused(project, 'complete', **values)
        done = save(project, **(values | dict(action='complete', effect='complete', reason='gate log')))
        assert done['current'] is None and len(done['completed']) == 1
    assert reader(project)['progress']['frozen'] == {'docs': NAMES}


def test_claim_and_recovery(project):
    batch(project, [BUILD], dict(items=[INTRO]))
    record = item(project, INTRO)
    values = dict(items=[INTRO], members={INTRO: record})
    save(project, **values)
    values.update(action='resume', effect='outstanding', owner='confirmed-inactive')
    refused(project, 'original run', **values)
    record.update(run='request 31 / run 41', ownership='before-claim')
    assert checkpoint(project, request(project, **values))['outstanding'] == [INTRO]
    (project / 'work' / record['path']).unlink()
    holder = 'pi 01a293f2 since 2026-12-20 17:43 UTC'
    record.update(item(project, INTRO, '2-active', extra='Held by: ' + holder))
    for action in ('resume', 'decision', 'blocked'):
        refused(project, 'claim', **(values | dict(action=action, reason='live claim')))
    record.update(ownership='recovered', holder='someone else')
    refused(project, 'claim', **values)
    record.update(holder=holder)
    result = checkpoint(project, request(project, **values))
    assert result['recover'] == [INTRO] and not result['outstanding']
    path = project / 'work' / record['path']
    held = path.read_text()
    holding = f'Held by: {holder}\n'
    for marker in ('', 'Replanning: revise the check — decides: agent\n'):
        # The stop is saved while the holder stands; the commit that follows removes it.
        stopped = save(project, **(values | dict(action='blocked', reason='deferred')))
        assert stopped['stop']['kind'] == 'blocked' and stopped['current']['id'] == 'first'
        for gone in dict.fromkeys(('', marker)):
            path.write_text(held.replace(holding, gone))
            for action in ('resume', 'blocked', 'decision'):
                refused(project, 'original claim', **(values | dict(action=action, reason='too late')))
        path.write_text(held.replace(holding, 'Held by: someone else\n'))
        refused(project, 'original claim', **values)
        if marker:
            path.write_text(held + marker)
            refused(project, 'original claim', **values)
        path.write_text(held)
        refused(project, 'original run', **(values | dict(members={INTRO: {
            k: v for k, v in record.items() if k != 'run'}})))
        assert checkpoint(project, request(project, **values))['recover'] == [INTRO]
    released = close(project, INTRO, record)
    values['members'][INTRO] = released
    values.update(action='complete', effect='complete', reason='verified closeout')
    refused(project, 'original run', **values)
    released.update(run='request 31 / run 41', ownership='released')
    assert save(project, **values)['current'] is None


def test_planning_and_revised_divider(project):
    definition = dict(items=NAMES)
    path = batch(project, [PLAN, BUILD], definition)
    members = {INTRO: item(project, INTRO, '1-drafts'), INDEX: item(project, INDEX, '1-drafts', INTRO)}
    values = dict(items=NAMES, members=members)
    pin = save(project, **values)
    refused(project, 'coordination', **values, action='resume', effect='outstanding')
    resume = dict(action='resume', owner='confirmed-inactive', effect='outstanding')
    for name in NAMES:
        result = checkpoint(project, request(project, **values, **resume))
        assert result['outstanding'] == NAMES[NAMES.index(name):]
        (project / 'work' / members[name]['path']).unlink()
        members[name] = dict(item(project, name, blocked=members[name]['blocked_by']),
                             effect='complete', evidence='independent approval and planner closeout')
    first = dict(BUILD, items=[INTRO])
    second = dict(BUILD, id='second', items=[INDEX])
    tail = b'```progress' + path.read_bytes().split(b'```progress')[1]
    batch(project, [PLAN, first, BREAK, second], definition, tail)
    authored = path.read_bytes().split(b'```progress')[0]
    suggestion = dict(groups=[[INTRO], [INDEX]], reason='Short prerequisite before complex index')
    complete = dict(action='complete', owner='same-run', effect='complete', reason='review records')
    refused(project, '018-index.*012-intro', **values, **complete, suggestion=dict(suggestion, groups=[[INDEX], [INTRO]]))
    planned = save(project, **values, **complete, suggestion=suggestion)
    assert planned['suggestions'] == {'docs': suggestion} and pin['seen'] == planned['seen']
    for name in NAMES:
        proof = dict(members[name], effect='outstanding', evidence='not delivered, ready and unclaimed')
        delivery = dict(items=NAMES, members={name: proof})
        save(project, **delivery)
        result = checkpoint(project, request(project, **delivery, **(resume | dict(owner='same-run'))))
        assert result['outstanding'] == [name]
        delivery['members'][name] = close(project, name, proof)
        done = save(project, **delivery, **complete)
        if name == INTRO:
            assert save(project)['stop']['next'] == 'second'
            item(project, '001-other')
    assert [r['id'] for r in done['completed']] == ['prep', 'first', 'pause', 'second']
    assert path.read_bytes().startswith(authored)


def test_qualified_wait_reopened_and_older_reader(project, monkeypatch):
    monkeypatch.setenv('XDG_STATE_HOME', str(project.parent))
    registry = project.parent / 'agent-concepts/projects.json'
    registry.parent.mkdir()
    upstream = project.parent / 'schema'
    registry.write_text(json.dumps(dict(version=1, projects=dict(client=str(project), schema=str(upstream)))))
    api = '1000-api'
    target = 'schema:' + api
    remote = item(upstream, api)
    batch(project, [BUILD], dict(live=dict(folder='ready', take=1)))
    proof = dict(item(project, INTRO, blocked=target), source='client')
    values = dict(items=[INTRO], members={INTRO: proof})
    script = project / '.bc-agent/scripts/work_index.py'
    args = [sys.executable, script, '--json', '--no-history', project / 'work']
    row = json.loads(subprocess.check_output(args))['items'][0]
    assert row['waits_on'] == row['blockers'] == []
    refused(project, 'client:012-intro.*schema:1000-api.*open', **values)
    closed = close(upstream, api, remote)
    pin = save(project, **values)
    values.update(action='resume', owner='same-run', effect='outstanding')
    assert checkpoint(project, request(project, **values))['outstanding'] == [INTRO]
    old = json.loads(subprocess.check_output(args))
    (upstream / 'work' / closed['path']).unlink()
    item(upstream, api)
    refused(project, 'schema:1000-api.*open', **values)
    assert reader(project)['progress'] == pin
    for field in ('external_dependencies_complete', 'external_dependencies'):
        legacy = json.loads(json.dumps(old))
        del legacy['items'][0][field]
        script.write_text('print(' + repr(json.dumps(legacy)) + ')')
        refused(project, 'schema:1000-api.*upgrade', client=installed_client(project), **values)


@pytest.mark.parametrize('folder', [None, '1-shelved', '1-drafts', '1-ready', '2-active', '3-done/2026-12', '4-dropped/2026-12'])
def test_local_blocker_only_done_clears(project, folder):
    batch(project, [BUILD], dict(items=[INDEX]))
    proof = item(project, INDEX, blocked=INTRO)
    if folder:
        item(project, INTRO, folder)
    values = dict(items=[INDEX], members={INDEX: proof})
    if folder == '3-done/2026-12':
        save(project, **values)
        item(project, INTRO)
        values.update(action='resume', owner='same-run', effect='outstanding')
    refused(project, '018-index.*012-intro', **values)


@pytest.mark.parametrize('extra', ['Waiting on owner: scope?', 'Replanning: yes', 'Kind: map',
                                   'Held by: pi 01a293f2 since 2026-12-20 17:43 UTC'])
def test_held_or_map_draft_not_silently_substituted(project, extra):
    batch(project, [PLAN, BUILD], dict(live=dict(folder='draft', take=1)))
    proof = item(project, INTRO, '1-drafts', extra=extra)
    item(project, INDEX, '1-drafts')
    refused(project, '012-intro', items=[INTRO], members={INTRO: proof})


def test_divider_and_protected_drift(project):
    first = dict(BUILD, items=[INDEX])
    second = dict(BUILD, id='second', items=[INTRO])
    definition = dict(items=NAMES)
    path = batch(project, [PLAN, BUILD], definition)
    members = {INTRO: item(project, INTRO, '1-drafts'), INDEX: item(project, INDEX, '1-drafts', INTRO)}
    values = dict(items=NAMES, members=members)
    save(project, **values)
    tail = b'```progress' + path.read_bytes().split(b'```progress')[1]
    batch(project, [PLAN, first, BREAK, second], definition, tail)
    values.update(action='resume', owner='same-run', effect='outstanding')
    # Planning can finish; the reversed Build is refused at its own turn.
    assert checkpoint(project, request(project, **values))['outstanding'] == NAMES
    batch(project, [dict(PLAN, text='replace'), BUILD], definition, tail)
    refused(project, 'conflict', **values)
    batch(project, [PLAN, first, BREAK, dict(second, items=[INDEX])], definition, tail)
    refused(project, 'partition', **values)


def test_same_delivery_waits_for_closeout(project):
    batch(project, [BUILD], dict(items=NAMES))
    members = {INTRO: item(project, INTRO), INDEX: item(project, INDEX, blocked=INTRO)}
    values = dict(items=NAMES, members=members)
    save(project, **values)
    values.update(action='resume', owner='same-run', effect='outstanding')
    result = checkpoint(project, request(project, **values))
    assert result['outstanding'] == [INTRO] and result['waiting'] == {INDEX: [INTRO]}
    members[INTRO] = close(project, INTRO, members[INTRO])
    assert checkpoint(project, request(project, **values))['outstanding'] == [INDEX]


RESUME = dict(action='resume', owner='same-run', effect='outstanding')
DOCS = dict(items=NAMES)


def line(root, steps, progress=None, **batches):
    path = root / 'work/sequence.md'
    (root / 'work/0-ideas.md').touch()
    plan = json.dumps(dict(version=1, batches=batches, steps=steps))
    path.write_text(f'```sequence\n{plan}\n```\n')
    if progress:
        saved = dict(reader(root)['progress'], seen=reader(root)['planRevision']) | progress
        path.write_text(path.read_text() + f'```progress\n{json.dumps(saved)}\n```\n')


def build(name, *items, batch='docs'):
    return dict(id=name, kind='deliver', batch=batch) | (dict(items=list(items)) if items else {})


@pytest.mark.parametrize('steps,batches,match', [
    # A Build before the Plan of the same names: same batch, a subset, another batch, a live draft list.
    ([build('build'), PLAN], dict(docs=DOCS), 'build: builds 012-intro, 018-index before prep.*move prep before build'),
    ([build('build', INTRO), PLAN, build('rest', INDEX)], dict(docs=DOCS),
     'build: builds 012-intro before prep.*move prep before build'),
    ([build('build'), BREAK, dict(PLAN, batch='more')], dict(docs=DOCS, more=dict(items=[INDEX])),
     'build: builds 018-index before prep.*move prep before build'),
    ([build('build'), dict(PLAN, batch='more')], dict(docs=DOCS, more=dict(live=dict(folder='draft', take=1))),
     'build: builds 012-intro before prep.*move prep before build'),
    ([PLAN, dict(PLAN, id='again')], dict(docs=DOCS), 'again: prep already plans docs; remove again'),
])
def test_reversed_or_duplicate_plan_names_the_repair(project, steps, batches, match):
    line(project, steps, **batches)
    members = {n: item(project, n, '1-drafts') for n in NAMES}
    refused(project, match, items=NAMES, members={n: members[n] for n in steps[0].get('items', NAMES)})
    assert reader(project)['progress']['current'] is None


def test_duplicate_plan_added_after_the_first_closed(project):
    line(project, [PLAN], docs=DOCS)
    members = {n: item(project, n, '1-drafts') for n in NAMES}
    save(project, items=NAMES, members=members)
    members = {n: planned(project, n, members[n]) for n in NAMES}
    advice = dict(groups=[NAMES], reason='Both short')
    done = save(project, items=NAMES, members=members, suggestion=advice, **PLANNED)
    line(project, [PLAN, dict(PLAN, id='again'), BUILD], done, docs=DOCS)
    refused(project, 'again: prep already plans docs; remove again', items=NAMES, members=members)
    line(project, [PLAN, BUILD, dict(PLAN, id='again')], done, docs=DOCS)
    members = {n: dict(members[n], effect='outstanding') for n in NAMES}
    refused(project, 'again: prep already plans docs; remove again', items=NAMES, members=members)
    line(project, [PLAN, BUILD], done, docs=DOCS)
    assert save(project, items=NAMES, members=members)['current']['id'] == 'first'


def test_two_finished_plans_from_an_older_helper_block_nothing(project):
    again = dict(PLAN, id='again')
    advice = dict(groups=[NAMES], reason='Both short')
    history = [dict(id=s['id'], assignment=dict(step=s, batch=DOCS, items=NAMES), outcome='review records') for s in (PLAN, again)]
    line(project, [PLAN, again, BUILD], dict(completed=history, suggestions=dict(docs=advice)), docs=DOCS)
    members = {n: item(project, n) for n in NAMES}
    assert save(project, items=NAMES, members=members)['current']['id'] == 'first'


@pytest.mark.parametrize('steps,batches,waits,match', [
    ([build('one', INTRO), BREAK, build('two', INDEX)], dict(docs=DOCS), {INTRO: INDEX},
     'one: 012-intro waits for 018-index in two; move two earlier, before one'),
    ([build('one'), build('two', batch='more')], dict(docs=dict(items=[INTRO]), more=dict(items=[INDEX])), {INTRO: INDEX},
     'one: 012-intro waits for 018-index in two; move two earlier, before one'),
    ([build('one', INTRO, '020-links'), build('two', INDEX, '030-maps')], dict(docs=dict(items=[*NAMES, '020-links', '030-maps'])),
     {INTRO: INDEX, '030-maps': '020-links'},
     'one: 012-intro waits for 018-index in two; split one or two, each also waits for the other'),
    ([build('one'), build('two', batch='more')],
     dict(docs=dict(items=[INTRO, '020-links']), more=dict(items=[INDEX, '030-maps'])),
     {INTRO: INDEX, '030-maps': '020-links'},
     'one: 012-intro waits for 018-index in two; split one or two, each also waits for the other'),
    ([build('one'), build('two', batch='more')], dict(docs=dict(items=[INTRO]), more=dict(items=[INDEX])),
     {INTRO: INDEX, INDEX: INTRO}, '012-intro: dependency cycle with 018-index; repair the items'),
    ([build('one'), dict(PLAN, batch='more'), build('two', batch='more')],
     dict(docs=dict(items=[INTRO]), more=dict(items=[INDEX])), {INTRO: INDEX},
     'one: 012-intro waits for 018-index in two; move prep and two earlier, before one'),
    ([build('one')], dict(docs=DOCS), {INTRO: INDEX},
     'one: 012-intro waits for 018-index, listed after it; give one items with 018-index before 012-intro'),
])
def test_impossible_build_order_names_the_repair(project, steps, batches, waits, match):
    line(project, steps, **batches)
    names = {n for definition in batches.values() for n in definition['items']}
    members = {n: item(project, n, blocked=waits.get(n, 'nothing')) for n in names}
    ordered = batches['docs']['items']
    args = dict(items=ordered, members={n: members[n] for n in steps[0].get('items', ordered)})
    refused(project, match, **args)
    reason = 'Reviewed repair needed'
    stopped = save(project, action='blocked', reason=reason, **args)
    assert stopped['current'] is None and stopped['stop']['at'] == 'one'


def planned(root, name, record):
    (root / 'work' / record['path']).unlink()
    return record | dict(item(root, name, blocked=record['blocked_by']), effect='complete', evidence='approved, planner closeout')


PLANNED = dict(action='complete', owner='same-run', effect='complete', reason='review records')


def test_live_plan_keeps_order_across_ranks(project):
    live = dict(live=dict(folder='draft', take=2))
    line(project, [PLAN], docs=live)
    members = {n: item(project, n, '1-drafts') for n in [INTRO, INDEX, '020-links']}
    order = project / 'work/order.md'
    order.write_text(f'1. {INDEX}\n2. {INTRO}\n3. 020-links\n')
    names = [INDEX, INTRO]
    refused(project, 'membership', items=NAMES, members={n: members[n] for n in NAMES})
    # Before the pin a new rank changes the preview, so the reviewed list is stale.
    order.write_text(f'1. 020-links\n2. {INDEX}\n3. {INTRO}\n')
    refused(project, 'membership', items=names, members={n: members[n] for n in names})
    order.write_text(f'1. {INDEX}\n2. {INTRO}\n3. 020-links\n')
    values = dict(items=names, members={n: members[n] for n in names})
    save(project, **values)
    order.write_text(f'1. 020-links\n2. {INTRO}\n3. {INDEX}\n')
    assert checkpoint(project, request(project, **values, **RESUME))['outstanding'] == names
    values['members'][INDEX] = planned(project, INDEX, members[INDEX])
    assert checkpoint(project, request(project, **values, **RESUME))['outstanding'] == [INTRO]
    assert reader(project)['progress']['frozen'] == {'docs': names}


def pinned(step, definition, names):
    return dict(current=dict(id=step['id'], assignment=dict(step=step, batch=definition, items=names)))


def test_legacy_reversed_pin_judges_only_real_closeouts(project):
    """An older helper pinned these; nothing may ask for an edit to them."""
    first, second = build('one', INDEX), build('two', INTRO)
    line(project, [first, second], pinned(first, DOCS, NAMES), docs=DOCS)
    intro = item(project, INTRO)
    proof = item(project, INDEX, blocked=INTRO)
    values = dict(items=NAMES, members={INDEX: proof})
    refused(project, '018-index: verify unique completed 012-intro or keep the pin and return to the original drain',
            **values, **RESUME)
    close(project, INTRO, intro)
    assert checkpoint(project, request(project, **values, **RESUME))['outstanding'] == [INDEX]


def test_legacy_pin_with_its_prerequisite_listed_second(project):
    """The helper only sorts; the first name waits until the owner lets the second close first."""
    names = [INDEX, INTRO]
    docs = dict(items=names)
    line(project, [BUILD], pinned(BUILD, docs, names), docs=docs)
    members = {INDEX: item(project, INDEX, blocked=INTRO), INTRO: item(project, INTRO)}
    values = dict(items=names, members=members)
    result = checkpoint(project, request(project, **values, **RESUME))
    assert result['waiting'] == {INDEX: [INTRO]} and result['outstanding'] == [INTRO]
    asked = save(project, **(values | RESUME | dict(action='decision', reason='May the original drain build 012-intro first?')))
    assert asked['current']['assignment']['items'] == names and asked['stop']['at'] == 'first'
    members[INTRO] = close(project, INTRO, members[INTRO])
    result = checkpoint(project, request(project, **values, **RESUME))
    assert result['outstanding'] == [INDEX] and not result['waiting']


def test_legacy_plan_pin_judges_only_unresolved_drafts(project):
    again = dict(PLAN, id='again')
    names = [*NAMES, '020-links']
    docs = dict(items=names)
    reversed_builds = [build('one', INDEX), build('two', INTRO, '020-links')]
    line(project, [PLAN, again, *reversed_builds], pinned(PLAN, docs, names), docs=docs)
    waits = {INDEX: INTRO}
    members = {n: item(project, n, '1-drafts', waits.get(n, 'nothing')) for n in names}
    values = dict(items=names, members=members)
    assert checkpoint(project, request(project, **values, **RESUME))['outstanding'] == names
    for n in NAMES:
        members[n] = planned(project, n, members[n])
    assert checkpoint(project, request(project, **values, **RESUME))['outstanding'] == ['020-links']
    members['020-links'] = planned(project, '020-links', members['020-links'])
    advice = dict(groups=[names], reason='Intro first')
    assert save(project, **values, **PLANNED, suggestion=advice)['current'] is None


def test_planned_draft_keeps_its_waits_for_its_build(project, monkeypatch):
    monkeypatch.setenv('XDG_STATE_HOME', str(project.parent))
    registry = project.parent / 'agent-concepts/projects.json'
    registry.parent.mkdir()
    upstream = project.parent / 'schema'
    registry.write_text(json.dumps(dict(version=1, projects=dict(client=str(project), schema=str(upstream)))))
    api = item(upstream, '1000-api')
    line(project, [PLAN, build('maps', batch='more'), build('one')], docs=DOCS, more=dict(items=['030-maps']))
    maps = dict(item(project, '030-maps'), source='client')
    members = {n: dict(item(project, n, '1-drafts'), source='client') for n in NAMES}
    values = dict(items=NAMES, members=members)
    save(project, **values)
    # Planning finds both waits; neither can close before this Plan does.
    members[INTRO] = planned(project, INTRO, dict(members[INTRO], blocked_by='030-maps, schema:1000-api'))
    assert checkpoint(project, request(project, **values, **RESUME))['outstanding'] == [INDEX]
    members[INDEX] = planned(project, INDEX, dict(members[INDEX], blocked_by=INTRO))
    save(project, **values, **PLANNED, suggestion=dict(groups=[NAMES], reason='Intro first'))
    more = dict(items=['030-maps'], members={'030-maps': maps})
    save(project, **more)
    more['members']['030-maps'] = dict(close(project, '030-maps', maps), source='client')
    save(project, **more, **PLANNED)
    for n in NAMES:
        members[n] = dict(members[n], effect='outstanding')
    refused(project, 'schema:1000-api.*open', **values)
    close(upstream, '1000-api', api)
    assert save(project, **values)['current']['id'] == 'one'


def test_reordering_one_build_after_its_plan_froze_the_batch(project):
    docs = dict(items=[INDEX, INTRO])
    line(project, [PLAN, BUILD], docs=docs)
    members = {n: item(project, n, '1-drafts') for n in NAMES}
    values = dict(items=[INDEX, INTRO], members=members)
    save(project, **values)
    for n, wait in ((INDEX, INTRO), (INTRO, 'nothing')):
        members[n] = planned(project, n, dict(members[n], blocked_by=wait))
    done = save(project, **values, **PLANNED, suggestion=dict(groups=[NAMES], reason='Intro first'))
    for n in NAMES:
        members[n] = dict(members[n], effect='outstanding')
    refused(project, 'first: 018-index waits for 012-intro, listed after it; give first items with 012-intro before 018-index',
            **values)
    line(project, [PLAN, build('first', *NAMES)], done, docs=docs)
    save(project, **values)
    result = checkpoint(project, request(project, **values, **RESUME))
    assert result['outstanding'] == [INTRO] and result['waiting'] == {INDEX: [INTRO]}


def test_plan_pin_waits_for_an_outside_closeout(project):
    line(project, [PLAN], pinned(PLAN, dict(items=[INDEX]), [INDEX]), docs=dict(items=[INDEX]))
    blocker = item(project, INTRO)
    values = dict(items=[INDEX], members={INDEX: item(project, INDEX, '1-drafts', INTRO)})
    refused(project, 'keep the pin and return to the original planner', **values, **RESUME)
    close(project, INTRO, blocker)
    assert checkpoint(project, request(project, **values, **RESUME))['outstanding'] == [INDEX]


def test_promoted_draft_claimed_by_a_build_keeps_the_pin(project):
    line(project, [PLAN], docs=dict(items=[INTRO]))
    record = item(project, INTRO, '1-drafts')
    values = dict(items=[INTRO], members={INTRO: record})
    pin = save(project, **values)
    # Interrupted between promotion and closeout: the folder alone proves nothing.
    (project / 'work' / record['path']).unlink()
    record.update(item(project, INTRO), effect='unknown')
    values['suggestion'] = dict(groups=[[INTRO]], reason='One short draft')
    refused(project, 'not eligible', **values, **PLANNED)
    refused(project, 'not eligible', **values, **RESUME)
    ready = record['path']
    record.update(item(project, INTRO, '2-active', extra='Held by: pi 01a293f2 since 2026-12-20 17:43 UTC'), effect='complete')
    (project / 'work' / ready).unlink()
    for args in (PLANNED, RESUME, dict(RESUME, action='blocked', reason='claimed')):
        refused(project, '012-intro: competing claim; keep any pin until that build closes', **values, **args)
    assert reader(project)['progress'] == pin
    values['members'][INTRO] = close(project, INTRO, record)
    assert save(project, **values, **PLANNED)['completed'][0]['id'] == 'prep'


@pytest.mark.parametrize('step,folder', [(PLAN, '1-drafts'), (BUILD, '1-ready')])
def test_local_cycle(project, step, folder):
    batch(project, [step], dict(items=NAMES))
    members = {INTRO: item(project, INTRO, folder, INDEX), INDEX: item(project, INDEX, folder, INTRO)}
    refused(project, 'cycle', items=NAMES, members=members)


def test_changed_candidates_during_save(project):
    batch(project, [BUILD], LIVE)
    members = {n: item(project, n) for n in NAMES}
    script = project / '.bc-agent/scripts/work_index.py'
    # A new first candidate arrives after selection but before candidate validation.
    script.rename(script.with_name("reader.py"))
    script.write_text("""import runpy
import sys
from pathlib import Path
if '--sequence-stdin' in sys.argv:
    ready = Path(sys.argv[-1]) / '1-ready'
    (ready / '002-new.md').write_bytes((ready / '012-intro.md').read_bytes())
runpy.run_path(str(Path(__file__).with_name("reader.py")), run_name="__main__")
""")
    refused(project, 'batch changed', client=installed_client(project), items=NAMES, members=members)


def test_exact_names_and_item_header(project):
    name = '012-intro.md'
    batch(project, [BUILD], dict(items=[name]))
    proof = item(project, name)
    item(project, INTRO)
    refused(project, 'membership', items=[INTRO], members={INTRO: proof})
    refused(project, 'exact member', items=[name], members={INTRO: proof})
    path = project / 'work' / proof['path']
    path.write_text(path.read_text() + 'Blocked by: schema:1000-api\n')
    refused(project, 'header', items=[name], members={name: proof})


@pytest.mark.parametrize('obstacle', ['short', 'unranked', 'ambiguous'])
def test_diagnosed_live_batch_can_only_stop(project, obstacle):
    batch(project, [BUILD], LIVE)
    item(project, INTRO)
    if obstacle != 'short':
        item(project, INDEX)
    if obstacle == 'unranked':
        (project / 'work/0-ideas.md').unlink()
    if obstacle == 'ambiguous':
        item(project, INTRO, '1-drafts')
    diagnostic, = reader(project)['diagnostics']
    refused(project, 'docs:')
    reason = 'docs: ' + diagnostic['message']
    stopped = save(project, action='blocked', reason=reason)
    assert stopped['current'] is None and not stopped['frozen']
    assert stopped['stop'] == dict(kind='blocked', at='first', next='first', reason=reason)


def test_unsupported_work_data(project):
    batch(project, [BUILD], dict(items=[INTRO]))
    proof = item(project, INTRO)
    script = project / '.bc-agent/scripts/work_index.py'
    script.rename(script.with_name('reader.py'))
    script.write_text("""import json, subprocess, sys
from pathlib import Path
data = json.loads(subprocess.check_output([sys.executable, Path(__file__).with_name('reader.py'), *sys.argv[1:]]))
if 'sequence' in data:
    data['format_version'] = 4
print(json.dumps(data))
""")
    refused(project, 'unsupported work data', client=installed_client(project), items=[INTRO], members={INTRO: proof})


def test_ambiguous_planning_effect_and_competing_writer(project):
    batch(project, [PLAN], dict(items=[INTRO]))
    proof = item(project, INTRO, '1-drafts')
    values = dict(items=[INTRO], members={INTRO: proof})
    pin = save(project, **values)
    proof.update(effect='unknown', evidence='review recorded, publication unclear')
    values.update(action='decision', effect='unknown', reason='was this published?')
    refused(project, 'coordination', **values)
    values.update(owner='confirmed-inactive')
    assert save(project, **values)['current'] == pin['current']
    refused(project, 'eligible', **(values | dict(action='resume', effect='outstanding')))
    (project / 'work' / proof['path']).unlink()
    proof.update(item(project, INTRO, '2-active', extra='Held by: pi 01a293f2 since 2026-12-20 17:43 UTC'))
    refused(project, 'competing claim', **(values | dict(reason='changed ownership')))


def test_previous_delivery_reopened_after_break(project):
    first = dict(BUILD, items=[INTRO])
    second = dict(BUILD, id='second', items=[INDEX])
    batch(project, [first, BREAK, second], LIVE)
    other = item(project, INDEX)
    proof = item(project, INTRO)
    save(project, items=NAMES, members={INTRO: proof})
    closed = close(project, INTRO, proof)
    save(project, action='complete', effect='complete', owner='same-run', reason='gate and closure',
         items=NAMES, members={INTRO: closed})
    assert save(project)['stop']['next'] == 'second'
    (project / 'work' / closed['path']).unlink()
    item(project, INTRO)
    refused(project, '012-intro.*closeout', items=NAMES, members={INDEX: other})


AUDIT = dict(id='links', kind='investigate', text='Check links')
ACT = {'id': 'fix', 'kind': 'act', 'text': 'Apply accepted fixes', 'from': 'links'}
REPORT = dict(source='links', findings=[dict(id='one', text='Fix'), dict(id='two', text='Release')],
              evidence='Audit log 17')
RECOVER = dict(action='complete', owner='confirmed-inactive', effect='complete', reason='Verified log 17')


def test_inherited_investigation_stops_for_review(project):
    edit(project, [AUDIT])
    pin = save(project)['current']
    refused(project, 'coordination', **dict(RECOVER, owner=None), report=REPORT)
    refused(project, 'effect', **dict(RECOVER, effect='unknown'), report=REPORT)
    question = save(project, action='decision', owner='confirmed-inactive', effect='unknown',
                    reason='Was audit 17 finished?')
    assert question['current'] == pin and not question['results']
    refused(project, 'source', **RECOVER, report=dict(REPORT, source='other'))
    pending = save(project, **RECOVER, report=REPORT, acceptAll=True)
    assert pending['current'] == pin and not pending['completed']
    assert pending['results'] == {'links': dict(findings=REPORT['findings'], evidence='Audit log 17',
                                               decision='pending', accepted=[])}
    stop = pending['stop']
    assert stop['kind'] == 'decision' and stop['at'] == stop['next'] == 'links'
    assert 'links' in stop['reason'] and 'one' in stop['reason'] and 'two' in stop['reason']
    refused(project, 'review', action='resume', owner='confirmed-inactive', effect='outstanding')
    refused(project, 'review', **RECOVER, report=dict(REPORT, evidence='superseded'),
            review=dict(source='links', result=pending['results']['links'], accepted=['one']))


@pytest.mark.parametrize('accepted', [[], ['one'], ['two'], ['one', 'two'], ['two', 'one']])
def test_scoped_review_across_committed_pending(project, accepted):
    edit(project, [AUDIT, ACT])
    save(project)
    pending = save(project, **RECOVER, report=REPORT)['results']['links']
    git(project, 'add', 'work/sequence.md')
    git(project, 'commit', '-qm', 'pending')
    path = project / 'work/sequence.md'
    original = path.read_bytes()
    review = dict(source='links', result=pending, accepted=accepted)
    proof = dict(RECOVER, reason='Owner response 18')
    for wrong in [dict(review, source='other'), dict(review, result=dict(pending, evidence='different')),
                  dict(review, result=dict(pending, findings=pending['findings'][::-1]))]:
        refused(project, 'review', **proof, review=wrong)
    done = save(project, **proof, review=review)
    assert done['results']['links'] == dict(pending, accepted=accepted, decision='reviewed')
    assert done['stop'] is done['current'] is None
    assert done['completed'][0]['outcome'] == 'Owner response 18'
    resolved = path.read_bytes()
    path.write_bytes(resolved.replace(b'Audit log 17', b'Audit log 19'))
    refused(project, 'results history diverged')
    path.write_bytes(resolved)
    git(project, 'commit', '-qam', 'reviewed')
    binding = dict(source='links', result=done['results']['links'])
    save(project, binding=binding)
    if accepted:
        proposal = checkpoint(project, request(project, action='resume', owner='same-run',
                                               effect='outstanding', binding=binding))
        assert proposal['proposed'] == dict(source='links', ids=accepted)
    path.write_bytes(original)
    refused(project, 'completed history diverged')


def test_preapproval_only_for_verified_original_step(project):
    first = dict(AUDIT, acceptAll=True)
    repeat = dict(AUDIT, id='repeat')
    edit(project, [first, repeat])
    approval = dict(step=first, evidence='Owner before audit: message 16')
    refused(project, 'pre-start')
    refused(project, 'pre-start', preapproval=dict(approval, step=dict(first, id='repeat')))
    save(project, preapproval=approval)
    refused(project, 'pre-start', action='resume', owner='same-run', effect='outstanding')
    refused(project, 'pre-start', **RECOVER, report=REPORT, preapproval=dict(approval, evidence=' '))
    refused(project, 'evidence', **dict(RECOVER, reason=' '), report=REPORT, preapproval=approval)
    done = save(project, **RECOVER, report=REPORT, preapproval=approval)
    assert done['results']['links'] == dict(findings=REPORT['findings'], evidence=REPORT['evidence'],
                                            decision='preapproved', accepted=['one', 'two'])
    assert approval['evidence'] in done['completed'][0]['outcome']
    save(project)
    edit(project, [first, dict(repeat, acceptAll=True)])
    refused(project, 'conflict', **RECOVER, report=dict(REPORT, source='repeat'), preapproval=approval)
    edit(project, [first, repeat])
    second = save(project, **RECOVER, report=dict(REPORT, source='repeat'), preapproval=approval)
    assert second['results']['repeat']['decision'] == 'pending'
    assert second['results']['repeat']['accepted'] == []


@pytest.mark.parametrize('empty', ['no findings', 'none accepted'])
def test_empty_action_is_evidenced_noop(project, empty):
    edit(project, [AUDIT, ACT])
    save(project)
    report = dict(REPORT, findings=[]) if empty == 'no findings' else REPORT
    progress = save(project, **RECOVER, report=report)
    if report['findings']:
        review = dict(source='links', result=progress['results']['links'], accepted=[])
        progress = save(project, **RECOVER, review=review)
    result = progress['results']['links']
    assert result == dict(findings=report['findings'], evidence=report['evidence'], decision='reviewed', accepted=[])
    binding = dict(source='links', result=result)
    assert save(project, binding=binding)['current']['assignment'] == dict(step=ACT, result=result)
    refused(project, 'no-op', action='resume', owner='same-run', effect='outstanding', binding=binding)
    done = save(project, **RECOVER, binding=binding)
    assert 'no-op' in done['completed'][-1]['outcome'] and 'links' in done['completed'][-1]['outcome']


def test_interrupted_action_rechecks_source_effect_and_release(project):
    repeat = dict(AUDIT, id='repeat')
    edit(project, [AUDIT, repeat, ACT])
    for step, accepted in [(AUDIT, ['one']), (repeat, ['two'])]:
        save(project)
        key = step['id']
        pending = save(project, **RECOVER, report=dict(REPORT, source=key))['results'][key]
        results = save(project, **RECOVER, review=dict(source=key, result=pending, accepted=accepted))['results']
    binding = dict(source='links', result=results['links'])
    refused(project, 'binding', binding=dict(binding, source='repeat'))
    refused(project, 'binding', binding=dict(binding, result=results['repeat']))
    pin = save(project, binding=binding)['current']
    assert pin['assignment'] == dict(step=ACT, result=results['links'])
    resume = dict(action='resume', owner='confirmed-inactive', effect='outstanding', binding=binding)
    refused(project, 'coordination', **dict(resume, owner='possibly-live'))
    refused(project, 'effect', **dict(resume, effect='unknown'))
    question = save(project, **dict(resume, action='decision', effect='unknown', reason='Did fix one land?'))
    assert question['current'] == pin and question['stop']['next'] == 'fix'
    refused(project, 'authority', **resume, authorized=False)
    stopped = save(project, **dict(resume, action='blocked', authorized=False, reason='Release denied; ask owner'))
    assert stopped['current'] == pin and stopped['stop']['at'] == stopped['stop']['next'] == 'fix'
    stale = dict(binding, result=dict(results['links'], evidence='revised audit'))
    refused(project, 'binding', **dict(resume, binding=stale))
    refused(project, 'binding', **RECOVER, binding=stale)
    response = checkpoint(project, request(project, **resume))
    assert response['proposed'] == dict(source='links', ids=['one'])
    assert response['sequence']['progress']['stop'] is None
    done = save(project, **dict(RECOVER, reason='Verified fix one'), binding=binding)
    assert done['completed'][-1] == dict(pin, outcome='Verified fix one')


@pytest.mark.parametrize('change', ['replaced', 'missing', 'symlink', 'ignores-candidate'])
def test_unsupported_project_reader_never_runs(project, change):
    args = request(project)
    script = project / '.bc-agent/scripts/work_index.py'
    data = {'sequence': reader(project)} if change == 'ignores-candidate' else {}
    script.unlink()
    if change == 'symlink':
        script.symlink_to(CONCEPTS / 'bc-setup-project/body/work_index.py')
    elif change != 'missing':
        script.write_text('open("executed", "w").close()\nprint(' + repr(json.dumps(data)) + ')')
    result = cli(project, args)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)['sequence']['progress']['current']
    assert not (project / 'executed').exists()
    assert not (project / 'work/sequence.md.lock').exists()


@pytest.mark.parametrize('defect', ['missing', 'old', 'symlink'])
def test_requires_current_installed_policy(project, defect):
    client = installed_client(project)
    script = project.parent / 'skills/bc-setup-project/sequence_policy.py'
    script.unlink()
    if defect == 'old':
        script.write_text('VERSION = 0\ndef resolve(root): return dict(allowed=["line"], remedy="")')
    elif defect == 'symlink':
        script.symlink_to(CONCEPTS / 'bc-setup-project/body/sequence_policy.py')
    # Neither a project copy nor a stale helper's optimistic answer is a fallback.
    shutil.copy(CONCEPTS / 'bc-setup-project/body/sequence_policy.py', project / '.bc-agent/scripts')
    refused(project, 'install.*bc-setup-project', client=client)


@pytest.mark.parametrize('action,change', [
    *[(action, 'registration') for action in ('next', 'resume', 'complete', 'blocked', 'decision')],
    *[('resume', change) for change in ('marker', 'branch', 'symlink', 'pack', 'both', 'policy', 'git', 'work', 'anchor')],
])
def test_policy_rechecked_after_candidate(project, monkeypatch, action, change):
    client = installed_client(project)
    if action != 'next':
        save(project)
    git(project, 'commit', '--allow-empty', '-qm', 'later tip')
    args = request(project, action=action, owner='same-run', reason='log',
                   effect='complete' if action == 'complete' else 'outstanding')
    path = project / 'work/sequence.md'
    original = path.read_bytes()
    pack = project.parent / 'skills/bc-setup-project'
    record = project / '.git/bc-drain/checkout.json'
    run = subprocess.check_output

    def race(cmd, **kwargs):
        result = run(cmd, **kwargs)
        if '--sequence-stdin' in cmd:
            if change == 'registration':
                record.unlink()
            elif change == 'marker':
                (project / 'AGENTS.md').write_text('Sequence coordination: managed-v1\n')
                git(project, 'commit', '-qam', 'changed enrollment')
            elif change == 'branch':
                git(project, 'switch', '-qc', 'topic')
            elif change == 'symlink':
                (pack / 'work_index.py').unlink()
                (pack / 'work_index.py').symlink_to(project / '.bc-agent/scripts/work_index.py')
            elif change == 'pack':
                (pack / 'work_index.py').unlink()
            elif change == 'both':
                (pack / 'work_index.py').write_text('print("{}")')
                shutil.copy(pack / 'work_index.py', project / '.bc-agent/scripts')
            elif change == 'policy':
                (pack / 'sequence_policy.py').unlink()
            elif change == 'git':
                monkeypatch.setenv('GIT_INDEX_FILE', 'other')
            elif change == 'work':
                path.parent.rename(project / 'moved')
                path.parent.symlink_to(project / 'moved')
            else:
                value = json.loads(record.read_text())
                value['project'] = git(project, 'rev-parse', 'HEAD').decode().strip()
                record.write_text(json.dumps(value))
        return result

    monkeypatch.setattr(subprocess, 'check_output', race)
    with pytest.raises(ValueError):
        client(project, args)
    assert path.read_bytes() == original and list(path.parent.iterdir()) == [path]


@pytest.mark.parametrize('action', ['next', 'resume', 'complete', 'blocked', 'decision'])
def test_managed_refusal_precedes_lock_even_with_attestations(project, monkeypatch, action):
    if action != 'next':
        save(project)
    args = request(project, action=action, owner='same-run', reason='log',
                   effect='complete' if action == 'complete' else 'outstanding')
    (project / 'AGENTS.md').write_text('Sequence coordination: managed-v1\n')
    git(project, 'commit', '-qam', 'managed')
    record = project / '.git/bc-drain/checkout.json'
    data = json.loads(record.read_text())
    data.update(project=git(project, 'rev-parse', 'HEAD').decode().strip(), policy='managed-v1', copiesAgree=True)
    record.write_text(json.dumps(data))
    monkeypatch.setenv('XDG_CONFIG_HOME', str(project.parent))
    path = project / 'work/sequence.md'
    original = path.read_bytes()
    lock = path.with_suffix('.md.lock')
    lock.write_bytes(b'other writer')
    with pytest.raises(ValueError, match='Restore the shared settings binding'):
        checkpoint(project, args)
    result = cli(project, args)
    assert result.returncode == 1 and 'Restore the shared settings binding' in result.stderr
    assert lock.read_bytes() == b'other writer' and path.read_bytes() == original


def test_alias_uses_installed_pack_not_launch_directory(project):
    installed_client(project)
    alias = project.parent / 'alias'
    alias.symlink_to(project.parent / 'skills/bc-continue-work-sequence', target_is_directory=True)
    result = subprocess.run([sys.executable, '-I', alias / 'checkpoint.py', project],
                            input=json.dumps(request(project)), capture_output=True, text=True, cwd=project)
    assert result.returncode == 0, result.stderr
    assert json.loads(result.stdout)['sequence'] == reader(project)
