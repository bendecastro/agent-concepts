"""Exercise the local checkpoint, peer and drain on the same real checkout."""
from itertools import product
import os
from pathlib import Path
import json
import runpy
import subprocess
import sys

import pytest

from test_checkpoint import SCRIPT, checkpoint, reader, request
from test_checkout_recovery import recovery
from test_checkout_status import (ABSENT, CONTENDER, HELPER, call, evidence, git, head, managed,
                                  peer, project, start, status, tree)


LINE = 'work/sequence.md'


def pin(root, **values):
    before = head(root), status(root).read_bytes(), git(root, 'ls-files', '-s')
    checkpoint(root, request(root, **values))
    assert before == (head(root), status(root).read_bytes(), git(root, 'ls-files', '-s'))
    return (root / LINE).read_bytes()


@pytest.mark.parametrize('bad', ['missing', 'invalid', 'foreign', 'staged', 'mode', 'prose', 'new-base',
                                 'unrelated', 'linked', 'linked-line', 'large-line', 'type', 'extra',
                                 'repeated', 'text', 'bytes', 'list'])
def test_progress_evidence(managed, bad):
    root = managed
    start(root)
    path = root / LINE
    pinned = pin(root)
    journal = status(root).with_name('progress.json')
    data = json.loads(journal.read_text())
    if bad == 'missing':
        journal.unlink()
    elif bad == 'linked':
        (root.parent / 'copy').hardlink_to(journal)
    elif bad == 'linked-line':
        (root.parent / 'copy').hardlink_to(path)
    elif bad == 'large-line':
        path.write_bytes(b' ' * (2 * 1024**2 + 1))
    elif bad in ('invalid', 'foreign', 'type', 'extra'):
        data.update({'invalid': {'prior': 'wrong'}, 'foreign': {'root': 'wrong'},
                     'type': {'prior': 1}, 'extra': {'phase': 'writing'}}[bad])
        journal.write_text(json.dumps(data))
    elif bad == 'repeated':
        journal.write_text(json.dumps(data)[:-1] + f', "after": "{data["after"]}"}}')
    elif bad in ('text', 'bytes', 'list'):
        journal.write_bytes({'text': b'{', 'bytes': b'\xff', 'list': b'[]'}[bad])
    elif bad == 'staged':
        git(root, 'add', LINE)
    elif bad == 'mode':
        path.chmod(0o755)
    elif bad == 'prose':
        path.write_bytes(b'other' + pinned)
    elif bad == 'new-base':
        path.write_bytes(b'other' + pinned)
        git(root, 'commit', '-qam', 'outside')
        path.write_bytes(pinned)
    else:
        (root / 'extra').touch()
    before = path.read_bytes(), status(root).read_bytes(), git(root, 'ls-files', '-s'), head(root)
    with pytest.raises(ValueError, match={'large-line': '2 MiB', 'linked-line': 'unsafe file',
                                         **dict.fromkeys(('type', 'repeated', 'text', 'bytes', 'list'),
                                                         'invalid progress.json')}.get(bad)):
        with runpy.run_path(str(HELPER))['locked'](root):
            pytest.fail('unverified checkout admitted')
    assert before == (path.read_bytes(), status(root).read_bytes(), git(root, 'ls-files', '-s'), head(root))


def histories():
    yield from map(''.join, product('csr', repeat=2))
    yield 'csc'


@pytest.mark.parametrize('events', list(histories()))
def test_save_order(managed, events):
    root = managed
    start(root)
    saved = []
    for number, action in enumerate(events):
        if action == 'c':
            pin(root, action='decision', reason=str(number))
        else:
            peer(root, 'rank' if action == 'r' else 'line')
            saved.append(head(root))
        seen = events[:number + 1]
        if 'c' in seen:
            assert reader(root)['progress']['stop']['reason'] == str(seen.rindex('c'))
        assert (b'Read reviews' in (root / LINE).read_bytes()) == bool(seen.count('s') % 2)
        assert (root / 'work/order.md').read_text().startswith('1. 018-index') == bool(seen.count('r') % 2)
        assert not git(root, 'diff', '--cached', '--name-only')
        assert json.loads(status(root).read_text())['expectedTip'] == head(root)
    call(root, 'release', intervening=saved, disposition='no-landings', claims='released')
    assert json.loads(status(root).read_text()) == {'phase': 'idle'}


CUTS = ['flush1', 'flush2', 'sync1', 'sync2', 'write1', 'sync3', 'replace1', 'sync4', 'replace2', 'sync5']


def interrupt(root, point, death, action):
    # Stop immediately after each flushed write, fsync or rename, including the
    # gap between a durable receipt and the line. Never run in the test process.
    if action == 'start-and-checkpoint':
        call(root, 'start', absent=ABSENT)
        action = 'checkpoint'
    if action == 'checkpoint':
        req = request(root, action='decision', reason=point)
    def cut(name, function):
        count = 0
        def run(*args, **kwargs):
            nonlocal count
            result = function(*args, **kwargs)
            count += 1
            if name + str(count) == point:
                if death:
                    os._exit(31)
                raise OSError('fixture refusal')
            return result
        return run
    fdopen = os.fdopen
    flush = cut('flush', lambda f: f())
    def open_stream(*args, **kwargs):
        stream = fdopen(*args, **kwargs)
        if args[1] == 'wb' and 'buffering' not in kwargs:
            original = stream.flush
            stream.flush = lambda: flush(original)
        return stream
    os.fdopen = open_stream
    write = os.write
    receipt = cut('write', write)
    os.write = lambda fd, data: (receipt if bytes(data).startswith((b'{"root":', b'{"phase":')) else write)(fd, data)
    os.replace = cut('replace', os.replace)
    os.fsync = cut('sync', os.fsync)
    try:
        if action == 'checkpoint':
            checkpoint(root, req)
        else:
            runpy.run_path(str(HELPER))['transition'](root, action, root.parent / 'manifest.md')
    except (ValueError, OSError) as exc:
        assert 'fixture refusal' in str(exc)
        sys.exit(32)


def stopped(root, cut, killed, action):
    child = subprocess.run([sys.executable, '-c',
        'from test_managed_progress import *; interrupt(Path(sys.argv[1]), sys.argv[2], sys.argv[3]=="1", sys.argv[4])',
        root, cut, str(int(killed)), action], cwd=SCRIPT.parents[1] / 'tests')
    assert child.returncode == (31 if killed else 32)


@pytest.mark.parametrize('active,point,death', list(product([False, True], CUTS, [False, True])))
def test_interrupted_checkpoints(managed, active, point, death):
    root = managed
    start(root) if active else call(root, 'init', absent=ABSENT)
    line = root / LINE
    if death:
        pin(root, action='decision', reason='initial')
    fixed = head(root), status(root).read_bytes(), git(root, 'ls-files', '-s')
    for cut, killed in [(point, death), (CUTS[-1 - CUTS.index(point)], not death)]:
        prior = line.read_bytes()
        stopped(root, cut, killed, 'checkpoint')
        if killed:
            lock = line.with_suffix('.md.lock')
            assert lock.read_text().startswith('checkpoint pid=')
            # Authorized cleanup only after joining the identified fixture writer.
            for draft in line.parent.glob('.sequence-*'):
                draft.rename(root.parent / 'retained-draft')
            lock.unlink()
        assert fixed == (head(root), status(root).read_bytes(), git(root, 'ls-files', '-s'))
        if cut in ('replace2', 'sync5'):
            assert reader(root)['progress']['stop']['reason'] == cut
        else:
            assert line.read_bytes() == prior
    saved = line.read_bytes()
    call(root, 'renew') if active else call(root, 'start', absent=ABSENT)
    assert line.read_bytes() == saved
    pin(root, action='decision', reason='continued')
    assert reader(root)['progress']['stop']['reason'] == 'continued'


@pytest.mark.parametrize('cut', ['replace1', 'replace2'])
def test_dead_checkpoint_and_driver(managed, cut):
    root = managed
    call(root, 'init', absent=ABSENT)
    pin(root, action='decision', reason='initial')
    stopped(root, cut, True, 'start-and-checkpoint')
    with pytest.raises(ValueError, match='sibling lock'):
        call(root, 'recover', **recovery(root))
    for draft in (root / 'work').glob('.sequence-*'):
        draft.rename(root.parent / 'retained-draft')
    (root / 'work/sequence.md.lock').unlink()
    with pytest.raises(ValueError, match='phase safe.*recover that run'):
        checkpoint(root, request(root, action='decision', reason='continued'))
    call(root, 'recover', **recovery(root))
    call(root, 'renew')
    assert reader(root)['progress']['stop']['reason'] == ('initial' if cut == 'replace1' else cut)
    pin(root, action='decision', reason='continued')
    assert reader(root)['progress']['stop']['reason'] == 'continued'


@pytest.mark.parametrize('active,kind,point', [
    (active, kind, point) for active, kind in product([False, True], ['line', 'rank'])
    for point in (['draft', 'replaced', 'staged', 'committed'] + (['indexed'] if kind == 'rank' else [])
                  + (['before-status', 'after-status'] if active else []))
])
def test_interrupted_save(managed, active, kind, point):
    root = managed
    start(root) if active else call(root, 'init', absent=ABSENT)
    pinned = pin(root, action='decision', reason='pause')
    path = root / (LINE if kind == 'line' else 'work/order.md')
    before = path.read_bytes()
    draft = (pinned.replace(b'Read handoffs', b'Read reviews') if kind == 'line'
             else b'1. 018-index\n2. 012-intro\n')
    if point in ('indexed', 'staged', 'committed'):
        with pytest.raises(ValueError) as error:
            peer(root, kind, crash=point)
        assert isinstance(error.value.__cause__, InterruptedError)
    else:
        target = kind if point.endswith('status') else kind + '-file'
        mode = 'before' if point in ('draft', 'before-status') else 'after'
        child = subprocess.run([sys.executable, CONTENDER, target, mode], cwd=root)
        assert child.returncode == (31 if mode == 'before' else 32)
    if kind == 'line':
        path.with_suffix('.md.lock').unlink()
    if point == 'draft':
        assert path.read_bytes() == before and path.with_suffix('.draft').read_bytes() == draft
        path.with_suffix('.draft').rename(root.parent / 'retained-draft')
        peer(root, kind)
    elif point in ('replaced', 'indexed', 'staged'):
        assert path.read_bytes() == draft
        with pytest.raises(ValueError):
            pin(root)
        # Authorized manual reconciliation of the known incomplete write, draft retained.
        git(root, 'restore', '--staged', 'work')
        git(root, 'restore', 'work/README.md')
        path.write_bytes(before)
        peer(root, kind)
    elif active and point != 'after-status':
        blob = subprocess.check_output(['git', 'hash-object', '--stdin'], input=draft, cwd=root).decode().strip()
        call(root, 'recover', **recovery(root), intervening=[head(root)], saved=dict(kind=kind, blob=blob))
    call(root, 'renew') if active else call(root, 'start', absent=ABSENT)
    assert path.read_bytes() == draft == git(root, 'show', 'HEAD:' + str(path.relative_to(root)))
    assert reader(root)['progress']['stop']['reason'] == 'pause'
    assert not git(root, 'diff', '--cached', '--name-only')


@pytest.mark.parametrize('kind', ['crlf', 'submodule'])
def test_ordinary_landing(managed, kind):
    root = managed
    start(root)
    pinned = pin(root)
    parent = head(root)
    call(root, 'protect', phase='landing')
    if kind == 'crlf':
        (root / '.gitattributes').write_text('*.bat text eol=crlf\n')
        (root / 'run.bat').write_bytes(b'echo hello\r\n')
        git(root, 'add', '.gitattributes', 'run.bat')
    else:
        git(root, '-c', 'protocol.file.allow=always', 'submodule', 'add', '-q', str(root), 'lib')
    git(root, 'commit', '-qm', kind)
    assert git(root, 'status', '--porcelain') == b' M work/sequence.md\n'
    call(root, 'record', parent=parent, tree=tree(root))
    call(root, 'reopen', proof='exact', pending=False)
    assert (root / LINE).read_bytes() == pinned


def clean_copy(root, name):
    copy = root.parent / name
    git(root, 'clone', '-q', '--no-local', '.', str(copy))
    assert head(copy) == head(root) and tree(copy) == tree(root)
    assert not git(copy, 'status', '--porcelain')
    subprocess.run([sys.executable, '-I', HELPER.with_name('work_index.py'), '--check', copy / 'work'], check=True)
    git(copy, 'diff', '--check', 'HEAD^', 'HEAD')
    assert not git(copy, 'status', '--porcelain')
    return copy


def interrupted_transition(root, action, cut, phase, landed, **event):
    if cut is None:
        call(root, action, **event)
        return
    evidence(root, action, **event)
    # Before manifest publication the successor proves the change with its own evidence.
    # Afterwards the manifest is authoritative even if status was not replaced.
    stopped(root, cut, phase == 'final' or cut in ('replace1', 'sync3'), action)
    pending = cut in ('write1', 'sync1')
    facts = recovery(root)
    if pending:
        facts.update(event, interrupted=action)
    if action == 'replay' or not pending:
        facts['records'] = [landed]
    if phase == 'final':
        facts['gate'] = 'pending'
    call(root, 'recover', **facts)
    state = json.loads(status(root).read_text())
    assert state['phase'] == phase and state['expectedTip'] == head(root)


@pytest.mark.parametrize('phase,cut', list(product(
    ['mutation', 'final'], [None, 'write1', 'sync1', 'sync2', 'replace1', 'sync3'])))
def test_progress_survives_delivery_and_replay(managed, phase, cut):
    root = managed
    call(root, 'init', absent=ABSENT)
    base = head(root)
    pin(root, action='decision', reason='check scope')
    call(root, 'start', absent=ABSENT)
    peer(root, 'line')
    saved = head(root)
    committed = git(root, 'show', 'HEAD:' + LINE)
    pinned = pin(root)
    assert committed != pinned and b'Read reviews' in pinned
    call(root, 'protect', phase='landing', intervening=[saved])
    (root / 'intro').write_text('reviewed\n')
    git(root, 'add', 'intro')
    git(root, 'commit', '-qm', 'landing')
    landed = head(root)
    interrupted_transition(root, 'record', cut, 'landing', landed, parent=saved, tree=tree(root))
    call(root, 'protect', phase='early', proof='exact')
    early = clean_copy(root, 'early')
    assert (early / LINE).read_bytes() == committed
    call(root, 'reopen', proof='exact', pending=False, command='check', gate='passed', tree=tree(root))
    call(root, 'protect', phase=phase)
    # The replay crosses the line Save. Its intermediate target lacks that Save,
    # so reconstruct the chain away from the authoritative progress file.
    git(early, 'switch', '-qc', 'teammate', base)
    (early / 'other').touch()
    git(early, 'add', 'other')
    git(early, 'commit', '-qm', 'teammate')
    onto = head(early)
    pairs = []
    for old in [saved, landed]:
        git(early, 'cherry-pick', old)
        pairs.append([old, head(early)])
    git(root, 'fetch', '-q', str(early), 'teammate')
    git(root, 'switch', '-qC', 'main', 'FETCH_HEAD')
    assert (root / LINE).read_bytes() == pinned
    interrupted_transition(root, 'replay', cut, phase, landed, onto=onto, pairs=pairs)
    if phase == 'mutation':
        call(root, 'reopen', proof='exact', pending=False)
        call(root, 'protect', phase='final')
    final = clean_copy(root, 'final')
    assert (final / LINE).read_bytes() == committed and (final / 'other').is_file()
    assert (final / 'intro').read_text() == 'reviewed\n'
    call(root, 'protect', phase='closeout', gate='passed', command='check', tree=tree(root))
    before = head(root)
    (root / 'records').touch()
    git(root, 'add', 'records')
    git(root, 'commit', '-qm', 'closeout')
    call(root, 'record', parent=before, tree=tree(root))
    assert (clean_copy(root, 'closeout') / 'records').is_file()
    call(root, 'release', claims='released', disposition='local')
    assert json.loads(status(root).read_text()) == {'phase': 'idle'}
    assert git(root, 'status', '--porcelain') == b' M work/sequence.md\n'
    assert (root / LINE).read_bytes() == pinned
    pin(root, action='complete', effect='complete', owner='same-run', reason='closed')
    assert reader(root)['progress']['completed'][0]['outcome'] == 'closed'


def test_first_checkpoint_requires_raw_head_line(managed):
    root = managed
    path = root / LINE
    (root / '.gitattributes').write_text('work/sequence.md text eol=lf\n')
    git(root, 'add', '.gitattributes')
    git(root, 'add', '--renormalize', LINE)
    git(root, 'commit', '-qm', 'normalized')
    original = path.read_bytes()
    path.write_bytes(git(root, 'show', 'HEAD:' + LINE))
    git(root, 'add', LINE)
    start(root)
    path.write_bytes(original)
    git(root, 'add', LINE)
    assert path.read_bytes() != git(root, 'show', 'HEAD:' + LINE)
    assert not git(root, 'status', '--porcelain')
    with pytest.raises(ValueError, match='line differs from HEAD'):
        pin(root)
    assert not status(root).with_name('progress.json').exists()


def test_checkpoint_cannot_adopt_an_outside_commit(managed):
    start(managed)
    git(managed, 'commit', '--allow-empty', '-qm', 'unrelated')
    with pytest.raises(ValueError, match='unexpected HEAD'):
        pin(managed)
    assert not git(managed, 'status', '--porcelain')


def test_save_wins_before_checkpoint(managed):
    start(managed)
    stale = request(managed)
    helper = runpy.run_path(str(HELPER))
    with helper['locked'](managed):
        with pytest.raises(ValueError, match='another writer'):
            checkpoint(managed, stale)
        assert not (managed / 'work/sequence.md.lock').exists()
    peer(managed, 'line')
    with pytest.raises(ValueError, match='stale revision.*reread.*fix what is named here'):
        checkpoint(managed, stale)
    assert (managed / LINE).read_bytes() == git(managed, 'show', 'HEAD:' + LINE)
    assert b'Read reviews' in pin(managed)


@pytest.mark.parametrize('bad', ['missing', 'old', 'link'])
def test_requires_current_managed_helper(managed, bad):
    from test_checkpoint import installed_client
    start(managed)
    client = installed_client(managed)
    script = managed.parent / 'skills/bc-setup-project/checkout_status.py'
    if bad == 'old':
        script.write_text('def locked(root): raise AssertionError()\n')
    if bad == 'link':
        script.symlink_to(HELPER)
    with pytest.raises(ValueError, match='checkout helper'):
        client(managed, request(managed))
    assert not git(managed, 'status', '--porcelain')


def test_missing_receipt_with_clean_filter(managed):
    start(managed)
    before = pin(managed)
    status(managed).with_name('progress.json').unlink()
    # The filter projects the committed line even when the file holds progress.
    (managed / '.git/info/attributes').write_text('work/sequence.md filter=hide\n')
    git(managed, 'config', 'filter.hide.clean', 'git cat-file blob HEAD:work/sequence.md')
    git(managed, 'add', LINE)
    assert not git(managed, 'status', '--porcelain')
    with pytest.raises(ValueError, match='line differs from HEAD'):
        call(managed, 'renew')
    assert (managed / LINE).read_bytes() == before


def test_progress_ignores_fsmonitor(managed):
    start(managed)
    pin(managed)
    hook = managed / '.git/monitor'
    hook.write_text('#!/bin/sh\ntouch .git/ran-monitor\n')
    hook.chmod(0o755)
    git(managed, 'config', 'core.fsmonitor', str(hook))
    call(managed, 'renew')
    assert not (managed / '.git/ran-monitor').exists()


@pytest.mark.parametrize('point', ['source', 'dirty', 'after-receipt', 'unchanged', 'late-source', 'after-line'])
def test_refusal_preserves_progress(managed, monkeypatch, point):
    root = managed
    start(root)
    line = root / LINE
    receipt = status(root).with_name('progress.json')
    prior = pin(root, action='decision', reason='old')
    original = receipt.read_bytes()
    req = request(root, action='decision', reason='old' if point == 'unchanged' else 'new')
    sync, replace, load = os.fsync, os.replace, subprocess.check_output
    extra = root / 'extra'
    def swap():
        other = root.parent / 'copy'
        other.write_bytes(prior)
        replace(other, line)

    def interfere(fd):
        sync(fd)
        if point == 'source':
            swap()
        elif point == 'dirty':
            extra.touch()
    def publish(src, dst):
        replace(src, dst)
        if point == 'late-source' and dst == receipt:
            swap()
        if (point == 'after-receipt' and dst == receipt) or (point == 'after-line' and dst == line):
            extra.touch()
    def inspect(command, *args, **kwargs):
        result = load(command, *args, **kwargs)
        if point == 'unchanged' and '--sequence-stdin' in command:
            extra.touch()
        return result
    with monkeypatch.context() as m:
        m.setattr(os, 'fsync', interfere)
        m.setattr(os, 'replace', publish)
        m.setattr(subprocess, 'check_output', inspect)
        with pytest.raises(ValueError, match='source replaced' if point.endswith('source') else 'dirty checkout'):
            checkpoint(root, req)
    if point == 'after-line':
        assert reader(root)['progress']['stop']['reason'] == 'new'
        prior = line.read_bytes()
    assert line.read_bytes() == prior
    assert (receipt.read_bytes() == original) == (point in ('source', 'dirty', 'unchanged'))
    extra.unlink(missing_ok=True)
    call(root, 'renew')
    assert line.read_bytes() == prior


@pytest.mark.parametrize('saved', [False, True])
def test_deleted_line_is_not_progress(managed, saved):
    start(managed)
    if saved:
        pin(managed)
    (managed / LINE).unlink()
    before = status(managed).read_bytes(), head(managed)
    with pytest.raises(ValueError, match='dirty checkout'):
        call(managed, 'renew')
    assert before == (status(managed).read_bytes(), head(managed)) and not (managed / LINE).exists()


def test_ignored_submodule_change_is_dirt(managed):
    git(managed, '-c', 'protocol.file.allow=always', 'submodule', 'add', '-q', str(managed), 'lib')
    git(managed, 'commit', '-qm', 'lib')
    git(managed, 'config', 'submodule.lib.ignore', 'all')
    start(managed)
    pin(managed)
    (managed / 'lib/extra').touch()
    assert git(managed, 'status', '--porcelain') == b' M work/sequence.md\n'
    with pytest.raises(ValueError, match='dirty checkout'):
        call(managed, 'renew')


def test_untracked_line_needs_reconciliation(managed):
    git(managed, 'rm', '--cached', LINE)
    git(managed, 'commit', '-qm', 'no line')
    with pytest.raises(ValueError, match='reconcile.*work/sequence.md'):
        call(managed, 'init', absent=ABSENT)


def test_checkout_without_a_line(managed):
    git(managed, 'rm', '-q', LINE)
    git(managed, 'commit', '-qm', 'no line')
    start(managed)
    peer(managed, 'rank')
    parent = head(managed)
    call(managed, 'protect', phase='landing', intervening=[parent])
    (managed / 'result').touch()
    git(managed, 'add', 'result')
    git(managed, 'commit', '-qm', 'land')
    call(managed, 'record', parent=parent, tree=tree(managed))
    call(managed, 'reopen', proof='exact', pending=False)
    assert not (managed / LINE).exists() and not git(managed, 'status', '--porcelain')


def test_landing_removes_a_line_with_progress(managed):
    start(managed)
    pin(managed)
    parent = head(managed)
    call(managed, 'protect', phase='landing')
    git(managed, 'rm', '-qf', LINE)
    git(managed, 'commit', '-qm', 'remove line')
    call(managed, 'record', parent=parent, tree=tree(managed))
    call(managed, 'reopen', proof='exact', pending=False)
    peer(managed, 'rank')
    assert not (managed / LINE).exists() and not git(managed, 'status', '--porcelain')


def test_sparse_needs_full_checkout(managed):
    (managed / 'docs').mkdir()
    (managed / 'docs/a').touch()
    git(managed, 'add', 'docs')
    git(managed, 'commit', '-qm', 'docs')
    git(managed, 'sparse-checkout', 'set', 'work')
    with pytest.raises(ValueError, match='restore a full checkout'):
        call(managed, 'init', absent=ABSENT)


@pytest.mark.parametrize('saved', [False, True])
def test_original_line_is_clean_even_after_two_checkpoints(managed, saved):
    root = managed
    call(root, 'init', absent=ABSENT)
    original = (root / LINE).read_bytes()
    pin(root, action='decision', reason='first')
    pin(root, action='decision', reason='second')
    if saved:
        peer(root, 'line')
    (root / LINE).write_bytes(original)
    if saved:
        git(root, 'commit', '-qam', 'restore original')
    call(root, 'start', absent=ABSENT)
    assert (root / LINE).read_bytes() == original


def test_next_receipt_syncs_prior_line_first(managed, monkeypatch):
    start(managed)
    events = []
    sync, replace = os.fsync, os.replace
    def record_sync(fd):
        sync(fd)
        if os.path.samestat(os.fstat(fd), (managed / 'work').stat()):
            events.append('sync')
    def record_replace(src, dst):
        replace(src, dst)
        events.append(dst.name)
    monkeypatch.setattr(os, 'fsync', record_sync)
    monkeypatch.setattr(os, 'replace', record_replace)
    for reason in ('first', 'second'):
        pin(managed, action='decision', reason=reason)
        assert events == ['sync', 'progress.json', 'sequence.md', 'sync']
        events.clear()


def test_resume_syncs_a_line_whose_writer_died(managed, monkeypatch):
    start(managed)
    stopped(managed, 'replace2', True, 'checkpoint')
    (managed / 'work/sequence.md.lock').unlink()
    synced = []
    sync = os.fsync
    def record(fd):
        sync(fd)
        synced.append(os.path.samestat(os.fstat(fd), (managed / 'work').stat()))
    monkeypatch.setattr(os, 'fsync', record)
    # Saving the same stop again changes no bytes but must make the found ones durable.
    pin(managed, action='decision', reason='replace2')
    assert synced == [True]


@pytest.mark.parametrize('active,failed', list(product([False, True], ['progress.json', 'sequence.md'])))
def test_failed_folder_sync_does_not_strand_progress(managed, monkeypatch, active, failed):
    root = managed
    start(root) if active else call(root, 'init', absent=ABSENT)
    pin(root, action='decision', reason='old')
    fixed = head(root), status(root).read_bytes(), git(root, 'ls-files', '-s')
    replace, sync = os.replace, os.fsync
    renamed = None

    def record(src, dst):
        nonlocal renamed
        replace(src, dst)
        renamed = dst

    def fail(fd):
        if renamed and renamed.name == failed and os.path.samestat(renamed.parent.stat(), os.fstat(fd)):
            raise OSError('folder sync failed')
        sync(fd)

    with monkeypatch.context() as m:
        m.setattr(os, 'replace', record)
        m.setattr(os, 'fsync', fail)
        with pytest.raises(ValueError, match='folder sync failed'):
            pin(root, action='decision', reason='new')
    assert fixed == (head(root), status(root).read_bytes(), git(root, 'ls-files', '-s'))
    expected = 'old' if failed == 'progress.json' else 'new'
    assert reader(root)['progress']['stop']['reason'] == expected
    if active:
        call(root, 'recover', **recovery(root))
    else:
        call(root, 'start', absent=ABSENT)
    peer(root, 'rank')
    assert reader(root)['progress']['stop']['reason'] == expected
    pin(root, action='decision', reason='continued')
    assert reader(root)['progress']['stop']['reason'] == 'continued'


@pytest.mark.parametrize('staged', [False, True])
def test_task_output_precedes_completion(managed, staged):
    root = managed
    call(root, 'init', absent=ABSENT)
    pinned = pin(root)
    output = root / 'report.md'
    output.write_text('Handoffs checked')
    if staged:
        git(root, 'add', output.name)
    done = dict(action='complete', effect='complete', owner='same-run', reason=output.name)
    with pytest.raises(ValueError, match='dirty checkout'):
        checkpoint(root, request(root, **done))
    assert (root / LINE).read_bytes() == pinned
    git(root, 'add', output.name)
    git(root, 'commit', '-qm', 'record report')
    assert git(root, 'show', 'HEAD:report.md') == b'Handoffs checked'
    # Another run starts after verification. Only the checkpoint remains.
    call(root, 'start', absent=ABSENT)
    pin(root, **done)
    assert [row['id'] for row in reader(root)['progress']['completed']] == ['read']


@pytest.mark.parametrize('promoted', [False, True])
def test_planner_tells_its_own_changes_from_another_run(managed, promoted):
    """The two refusals bc-draft-to-ready reads right before a commit."""
    root = managed
    ready = next((root / 'work/1-ready').glob('012-intro*'))

    def inspect():
        return subprocess.run([sys.executable, '-I', HELPER, root, 'inspect'], capture_output=True, text=True)

    def change():
        if promoted:
            git(root, 'mv', ready, root / 'work/1-ready/013-intro.md')
        else:
            (root / 'work/1-ready/030-maps.md').write_text('# Maps\n')

    call(root, 'init', absent=ABSENT)
    assert inspect().returncode == 0
    change()
    own = inspect()
    assert own.returncode and 'phase idle' in own.stderr and 'dirty checkout' in own.stderr
    git(root, 'add', '-A')
    git(root, 'commit', '-qm', 'plan')
    assert inspect().returncode == 0
    call(root, 'start', absent=ABSENT)
    (root / 'work/1-ready/040-late.md').write_text('# Late\n')
    other = inspect()
    assert other.returncode and 'phase safe' in other.stderr and 'run sample holds this checkout' in other.stderr
    assert 'phase idle' not in other.stderr
