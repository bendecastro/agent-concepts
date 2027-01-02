"""Managed replay: actual driver transactions and two writers on one bare origin."""
import json
import subprocess

import pytest

from test_checkout_status import ABSENT, VECTORS, call, git, head, item, managed, peer, project, reindex, status, tree


ITEM = 'work/2-active/101-local.md'
OTHER = 'work/2-active/102-other.md'
INDEX = 'work/README.md'
OURS = 'Held by: pi sample since 2026-12-27 10:00 UTC\n'
THEIRS = 'Held by: pi teammate since 2026-12-27 10:01 UTC\n'
NEXT = 'Held by: pi next since 2026-12-27 10:02 UTC\n'


def histories():
    # Same target movement, different replay bases for the idle rank save.
    for idle in ('local', 'pushed'):
        yield idle, 'final', 'plain'
    yield 'none', 'claim', 'other'
    yield 'none', 'claim-again', 'plain'
    yield 'local', 'final-again', 'other'
    yield 'none', 'final', 'partial'
    yield 'none', 'reject', 'shared-tip'
    yield 'none', 'reject', 'other'
    yield 'none', 'reject-twice', 'plain'


def commit(repo, message):
    reindex(repo)
    git(repo, 'add', '.')
    git(repo, 'commit', '-qm', message)
    return head(repo)


def claim(repo, name, holder):
    path = repo / name
    path.parent.mkdir(exist_ok=True)
    (repo / name.replace('2-active', '1-ready')).rename(path)
    path.write_text(path.read_text().replace('line 0\n', holder + 'line 0\n'))


def record(root, label):
    parent = head(root)
    commit(root, label)
    call(root, 'record', parent=parent, tree=tree(root))


def blocked(root):
    before = head(root), status(root).read_bytes()
    for kind in ('rank', 'line'):
        with pytest.raises(ValueError, match='protected checkout'):
            peer(root, kind)
        assert (head(root), status(root).read_bytes()) == before
        assert not git(root, 'status', '--porcelain')


def gate(root):
    blocked(root)
    git(root, 'diff', '--check', 'HEAD^', 'HEAD')
    with (root.parent / 'checks').open('a') as log:
        log.write(f'{head(root)} {tree(root)}\n')


def replace(root, previous, damage=None):
    try:
        git(root, 'cherry-pick', '-n', previous)
    except subprocess.CalledProcessError:
        conflicts = git(root, 'diff', '--name-only', '--diff-filter=U').decode().splitlines()
        if conflicts != [INDEX]:
            raise
    # The reader owns only the table; start from the target's surrounding prose.
    index = root / INDEX
    index.write_bytes(git(root, 'show', 'HEAD:' + INDEX))
    stale = index.read_bytes()
    reindex(root)
    if damage == 'stale':
        assert index.read_bytes() != stale
        index.write_bytes(stale)
    if damage == 'edit':
        index.write_text(index.read_text() + 'Extra\n')
    git(root, 'add', INDEX)
    git(root, 'commit', '--allow-empty', '-qC', previous)
    return head(root)


def replay(root, target, closing=None):
    git(root, 'fetch', '-q', 'origin')
    assert git(root, 'rev-parse', 'origin/main').decode().strip() == target
    old = head(root)
    commits = git(root, 'rev-list', '--reverse', f'{target}..{old}').decode().splitlines()
    git(root, 'branch', 'keep-' + old, old)
    git(root, 'switch', '-qC', 'main', target)
    if any(commit != closing for commit in commits):
        before = status(root).read_bytes()
        with pytest.raises(ValueError):
            call(root, 'replay', onto=target, pairs=[])
        assert status(root).read_bytes() == before
    pairs = []
    for previous in commits:
        if previous != closing:
            pairs.append([previous, replace(root, previous)])
    call(root, 'replay', onto=target, pairs=pairs)
    assert json.loads(status(root).read_text())['expectedTip'] == head(root)


def repos(root, idle='none'):
    remote, other = root.parent / 'origin.git', root.parent / 'other'
    for name in ['101-local', '102-other']:
        item(root, name, extra=''.join(f'line {i}\n' for i in range(20)))
    commit(root, 'items')
    git(root, 'clone', '-q', '--bare', '.', str(remote))
    git(root, 'remote', 'add', 'origin', str(remote))
    call(root, 'init', absent=ABSENT)
    if idle != 'none':
        peer(root, 'rank')
        if idle == 'pushed':
            git(root, 'push', '-q', 'origin', 'main')
    git(root, 'clone', '-q', str(remote), str(other))
    with (root.parent / 'manifest.md').open('a') as manifest:
        manifest.write(f'Selected: {ITEM}, {OTHER}\n')
    call(root, 'start', absent=ABSENT)
    return root, other, remote


def push(other):
    commit(other, 'outside')
    git(other, 'push', '-q', 'origin', 'main')
    return head(other)


def resume(root, target):
    call(root, 'protect', phase='mutation')
    replay(root, target)
    call(root, 'reopen', proof='exact', pending=False)
    assert json.loads(status(root).read_text())['phase'] == 'safe'


def refuse_release(root):
    before = status(root).read_bytes()
    with pytest.raises(ValueError, match='outstanding local claims'):
        call(root, 'release', claims='released', disposition='no-landings')
    assert status(root).read_bytes() == before


@pytest.mark.parametrize('idle,point,outside', list(histories()))
def test_publish_after_replay(managed, idle, point, outside):
    root, other, remote = repos(managed, idle)
    local = root / ITEM

    def advance(kind, included=None):
        if kind in ('shared-tip', 'partial'):
            git(other, 'fetch', '-q', str(root), included)
            git(other, 'merge', '--ff-only', 'FETCH_HEAD')
        if kind == 'other':
            claim(other, OTHER, THEIRS)
        else:
            (other / ('outside-' + head(other))).touch()
        return push(other)

    call(root, 'protect', phase='mutation')
    claim(root, ITEM, OURS)
    record(root, 'claim')
    claimed = head(root)
    call(root, 'reopen', proof='exact', pending=False)
    if point in ('claim', 'claim-again'):
        resume(root, advance(outside, claimed))
        if outside == 'other':
            assert THEIRS in (root / OTHER).read_text()
    assert OURS in local.read_text()
    refuse_release(root)

    saves = []
    for kind in (('rank', 'line') if idle == 'none' else ('line',)):
        peer(root, kind)
        saves.append(head(root))
    if point == 'claim-again':
        call(root, 'protect', phase='mutation', intervening=saves)
        replay(root, advance('plain'))
        call(root, 'reopen', proof='exact', pending=False)
        saves = []
    saved = {p: (root / p).read_bytes() for p in ('work/order.md', 'work/sequence.md')}
    assert b'1. 018-index' in saved['work/order.md'] and b'Read reviews' in saved['work/sequence.md']
    call(root, 'protect', phase='landing', intervening=saves)
    local.write_text(local.read_text().replace('line 18\n', 'landed\n'))
    record(root, 'landing')
    call(root, 'protect', phase='final', proof='exact')
    if point in ('final', 'final-again'):
        replay(root, advance(outside, claimed))
        if point == 'final-again':
            replay(root, advance('plain'))

    def close():
        gate(root)
        checked = head(root)
        call(root, 'protect', phase='closeout', gate='passed', command='git diff --check HEAD^ HEAD', tree=tree(root))
        local.write_text(local.read_text().replace(OURS, '') + f'Gate: {checked}\n')
        record(root, 'closeout')
        gate(root)
        call(root, 'protect', phase='publication', proof='exact')
        blocked(root)
        checks = (root.parent / 'checks').read_text().splitlines()
        assert checks[-1] == f'{head(root)} {tree(root)}'
        assert checks[-2].split()[0] == checked
        return checked

    checked = close()
    for _ in range({'reject': 1, 'reject-twice': 2}.get(point, 0)):
        target = advance(outside, checked)
        closing = head(root)
        with pytest.raises(subprocess.CalledProcessError):
            git(root, 'push', 'origin', 'main')
        assert head(remote) == target
        call(root, 'protect', phase='final')
        replay(root, target, closing)
        checked = close()
    git(root, 'push', '-q', 'origin', 'main')
    assert head(remote) == head(root) and tree(remote) == tree(root)
    for path, data in saved.items():
        assert git(remote, 'show', 'HEAD:' + path) == data
    published = git(remote, 'show', 'HEAD:' + ITEM).decode()
    assert 'landed\n' in published and OURS not in published and f'Gate: {checked}\n' in published
    if outside == 'other':
        assert git(remote, 'show', 'HEAD:' + OTHER) == (other / OTHER).read_bytes()
        assert THEIRS in (other / OTHER).read_text()
    call(root, 'release', claims='released', disposition='published')
    assert json.loads(status(root).read_text()) == {'phase': 'idle'}
    assert not git(root, 'status', '--porcelain') and head(root) == head(remote)
    if outside == 'other':
        with pytest.raises(ValueError, match=THEIRS.strip()):
            call(root, 'start', absent=ABSENT)


@pytest.mark.parametrize('same_item', [False, True])
def test_no_landing(managed, same_item):
    root, other, remote = repos(managed)
    call(root, 'protect', phase='mutation')
    claim(root, ITEM, OURS)
    record(root, 'claim')
    if same_item:
        git(root, 'push', '-q', 'origin', 'main')
        path = root / ITEM
        path.write_text(path.read_text().replace(OURS, ''))
        record(root, 'give back')
        git(root, 'push', '-q', 'origin', 'main')
        git(other, 'pull', '--ff-only', 'origin', 'main')
        path = other / ITEM
        path.write_text(path.read_text().replace('line 0\n', THEIRS + 'line 0\n'))
    else:
        claim(other, OTHER, THEIRS)
    call(root, 'reopen', proof='exact', pending=False)
    resume(root, push(other))
    if not same_item:
        refuse_release(root)
        call(root, 'protect', phase='mutation')
        path = root / ITEM
        path.write_text(path.read_text().replace(OURS, ''))
        record(root, 'give back')
        call(root, 'reopen', proof='exact', pending=False)
    foreign = ITEM if same_item else OTHER
    assert OURS not in (root / ITEM).read_text() and THEIRS in (root / foreign).read_text()
    assert (root / foreign).read_bytes() == git(remote, 'show', 'HEAD:' + foreign)
    call(root, 'release', claims='released', disposition='no-landings')
    assert json.loads(status(root).read_text()) == {'phase': 'idle'}
    assert not git(root, 'status', '--porcelain')


def test_changed_holder(managed):
    root, other, _ = repos(managed)
    claim(other, OTHER, THEIRS)
    resume(root, push(other))
    call(root, 'protect', phase='mutation')
    path = root / OTHER
    path.write_text(path.read_text().replace(THEIRS, NEXT))
    record(root, 'changed holder')
    call(root, 'reopen', proof='exact', pending=False)
    assert NEXT in path.read_text() and THEIRS in (other / OTHER).read_text()
    refuse_release(root)


@pytest.mark.parametrize('damage', ['stale', 'edit', 'clean-pick'])
def test_bad_index(managed, damage):
    root, other, _ = repos(managed)
    call(root, 'protect', phase='mutation')
    claim(root, ITEM, OURS)
    if damage == 'clean-pick':
        # Git can apply an unindexed claim exactly, leaving a stale table.
        parent = head(root)
        git(root, 'add', '.')
        git(root, 'commit', '-qm', 'claim without index')
        call(root, 'record', parent=parent, tree=tree(root))
        (other / 'outside').touch()
    else:
        record(root, 'claim')
        claim(other, OTHER, THEIRS)
    old = head(root)
    target = push(other)
    git(root, 'fetch', '-q', 'origin')
    git(root, 'switch', '-qC', 'main', target)
    if damage == 'clean-pick':
        git(root, 'cherry-pick', old)
        bad = head(root)
    else:
        bad = replace(root, old, damage)
    before = status(root).read_bytes()
    with pytest.raises(ValueError, match='work index differs'):
        call(root, 'replay', onto=target, pairs=[[old, bad]])
    assert status(root).read_bytes() == before
    blocked(root)


@pytest.mark.parametrize('phase', ['mutation', 'final'])
def test_order_conflict(managed, phase):
    root, other, _ = repos(managed, 'local')
    call(root, 'protect', phase=phase)
    old = head(root)
    (other / 'work/order.md').write_text('1. 101-local\n2. 012-intro\n3. 018-index\n')
    target = push(other)
    git(root, 'fetch', '-q', 'origin')
    before = status(root).read_bytes()
    git(root, 'switch', '-qc', 'attempt', target)
    with pytest.raises(subprocess.CalledProcessError):
        git(root, 'cherry-pick', old)
    assert b'work/order.md' in git(root, 'diff', '--name-only', '--diff-filter=U').splitlines()
    git(root, 'cherry-pick', '--abort')
    git(root, 'switch', '-q', 'main')
    assert head(root) == old and not git(root, 'status', '--porcelain')
    assert status(root).read_bytes() == before and json.loads(before)['expectedTip'] == old
    if phase == 'mutation':
        call(root, 'reopen', proof='exact', pending=False)
        assert json.loads(status(root).read_text())['phase'] == 'safe'
    else:
        with pytest.raises(ValueError, match='proof or gate pending'):
            call(root, 'reopen', proof='exact', pending=False)
        blocked(root)


def test_multiple_bases(managed):
    root = managed
    base = head(root)
    (root / 'left').touch()
    left = commit(root, 'left')
    git(root, 'switch', '-qc', 'right', base)
    (root / 'right').touch()
    right = commit(root, 'right')
    git(root, 'merge', '-q', '--no-edit', left)
    target = head(root)
    git(root, 'switch', '-q', 'main')
    git(root, 'merge', '-q', '--no-edit', right)
    assert set(git(root, 'merge-base', '--all', 'HEAD', target).decode().splitlines()) == {left, right}
    call(root, 'init', absent=ABSENT)
    call(root, 'start', absent=ABSENT)
    call(root, 'protect', phase='mutation')
    before = status(root).read_bytes()
    git(root, 'switch', '-qC', 'main', target)
    with pytest.raises(ValueError, match='single merge base'):
        call(root, 'replay', onto=target, pairs=[])
    assert status(root).read_bytes() == before


@pytest.mark.parametrize('case', VECTORS['driver'], ids=lambda case: case['target'])
def test_mid_run_replay(managed, case):
    root, other, _ = repos(managed)
    base = head(root)
    target = case['target']
    pairs = []
    if target == 'own claim':
        call(root, 'protect', phase='mutation')
        claim(root, ITEM, OURS)
        record(root, 'our claim')
        call(root, 'reopen', proof='exact', pending=False)
        git(other, 'fetch', '-q', str(root), head(root))
        git(other, 'merge', '--ff-only', 'FETCH_HEAD')
    elif target.startswith('foreign'):
        claim(other, OTHER, THEIRS)
    else:
        (other / 'first').touch()
        commit(other, 'first')
    (other / 'second').touch()
    onto = push(other)
    git(root, 'fetch', '-q', 'origin')
    if case['pairs']:
        resume(root, onto)
        earlier = onto
        git(root, 'switch', '-qc', 'diverged', base)
        (root / 'independent').touch()
        onto = commit(root, 'different target')
        git(root, 'switch', '-q', 'main')
    call(root, 'protect', phase=case['phase'])
    git(root, 'switch', '-qC', 'main', onto)
    if case['pairs']:
        pairs = [[earlier, replace(root, earlier)]]
    call(root, 'replay', onto=onto, pairs=pairs)
    call(root, 'reopen', proof='exact', pending=False)
    assert (root / 'second').exists()
    if target == 'two commits ahead':
        assert (root / 'first').exists() and head(root) == onto
        assert json.loads(status(root).read_text())['phase'] == case['reopen']
        peer(root, 'line')
        assert b'Read reviews' in git(root, 'show', 'HEAD:work/sequence.md')
        return
    if case['release'] == 'stop':
        refuse_release(root)
    else:
        call(root, 'release', claims='released', disposition='no-landings')
        assert json.loads(status(root).read_text()) == {'phase': 'idle'}
    name = ITEM if target == 'own claim' else OTHER
    assert (root / name).read_bytes() == (other / name).read_bytes()


@pytest.mark.parametrize('edit', ['distant', 'already-landed', 'already-ranked'])
def test_replay_preserves_both_sides(managed, edit):
    root = managed
    guide = root / 'guide'
    guide.write_text('first\n' + 'middle\n' * 12 + 'last\n')
    base = commit(root, 'guide')
    call(root, 'init', absent=ABSENT)
    if edit == 'already-ranked':
        peer(root, 'rank')
    call(root, 'start', absent=ABSENT)
    if edit != 'already-ranked':
        call(root, 'protect', phase='landing')
        guide.write_text(guide.read_text().replace('last', 'reviewed'))
        record(root, 'landing')
        call(root, 'reopen', proof='exact', pending=False)
    old = head(root)
    git(root, 'switch', '-qc', 'teammate', base)
    guide.write_text(guide.read_text().replace('first', 'outside'))
    commit(root, 'independent')
    if edit != 'distant':
        replace(root, old)
    onto = head(root)
    git(root, 'switch', '-q', 'main')
    call(root, 'protect', phase='mutation')
    git(root, 'switch', '-qC', 'main', onto)
    before = status(root).read_bytes()
    with pytest.raises(ValueError, match='incomplete replay'):
        call(root, 'replay', onto=onto, pairs=[])
    assert status(root).read_bytes() == before
    replacement = replace(root, old)
    call(root, 'replay', onto=onto, pairs=[[old, replacement]])
    assert git(root, 'rev-parse', 'HEAD^').decode().strip() == onto
    assert guide.read_text().startswith('outside\n')
    diff = git(root, 'diff', 'HEAD^', 'HEAD')
    if edit == 'already-ranked':
        assert not diff and (root / 'work/order.md').read_text().startswith('1. 018-index')
    else:
        assert guide.read_text().endswith('reviewed\n')
        if edit == 'already-landed':
            # The replay is exact, but the reviewed change is now empty. Stop here.
            assert not diff and json.loads(status(root).read_text())['phase'] == 'mutation'
            blocked(root)
            return
        assert b'+reviewed' in diff
    call(root, 'reopen', proof='exact', pending=False)
    assert json.loads(status(root).read_text())['phase'] == 'safe'


def test_replay_refuses_merge_in_old_chain(managed):
    root = managed
    base = head(root)
    git(root, 'switch', '-qc', 'side')
    (root / 'side').touch()
    commit(root, 'side')
    git(root, 'switch', '-q', 'main')
    git(root, 'merge', '-q', '--no-ff', '--no-edit', 'side')
    old = head(root)
    call(root, 'init', absent=ABSENT)
    call(root, 'start', absent=ABSENT)
    call(root, 'protect', phase='mutation')
    git(root, 'switch', '-qC', 'main', base)
    (root / 'outside').touch()
    onto = commit(root, 'outside')
    git(root, 'cherry-pick', '-m', '1', old)
    before = status(root).read_bytes()
    with pytest.raises(ValueError, match='unexpected parent'):
        call(root, 'replay', onto=onto, pairs=[[old, head(root)]])
    assert status(root).read_bytes() == before


@pytest.mark.parametrize('source,phase', [('idle', 'mutation'), ('idle', 'final'), ('landing', 'final')])
def test_stale_original(managed, source, phase):
    root = managed
    call(root, 'init', absent=ABSENT)
    base = head(root)
    if source == 'landing':
        call(root, 'start', absent=ABSENT)
        call(root, 'protect', phase='landing')
    (root / 'work/order.md').write_text('1. 018-index\n2. 012-intro\n')
    reindex(root)
    (root / 'work/0-ideas.md').write_text('- Another idea\n')
    git(root, 'add', '.')
    git(root, 'commit', '-qm', 'stale table')
    stale = head(root)
    if source == 'landing':
        call(root, 'record', parent=base, tree=tree(root))
        call(root, 'protect', phase='final', proof='exact')
        record(root, 'fix index')
    else:
        commit(root, 'fix index')
        call(root, 'start', absent=ABSENT)
        call(root, 'protect', phase=phase)
    fixed = head(root)
    git(root, 'switch', '-qC', 'main', base)
    (root / 'outside').touch()
    onto = commit(root, 'outside')
    pairs = [[old, replace(root, old)] for old in (stale, fixed)]
    call(root, 'replay', onto=onto, pairs=pairs)
    assert git(root, 'show', 'HEAD^:' + INDEX) == git(root, 'show', fixed + ':' + INDEX)
    if phase == 'mutation':
        call(root, 'reopen', proof='exact', pending=False)
        call(root, 'release', claims='released', disposition='no-landings')
    else:
        gate(root)
        call(root, 'protect', phase='closeout', gate='passed', command='git diff --check HEAD^ HEAD', tree=tree(root))
        call(root, 'release', claims='released', disposition='local')
    assert json.loads(status(root).read_text()) == {'phase': 'idle'}


@pytest.mark.parametrize('markers', ['start-start-end', 'start-end-end', 'end-start', 'start', 'end'])
def test_uncomparable_original(managed, markers):
    root = managed
    base = head(root)
    call(root, 'init', absent=ABSENT)
    call(root, 'start', absent=ABSENT)
    call(root, 'protect', phase='mutation')
    (root / INDEX).write_text('# Work\n\n' + ''.join(f'<!-- work-index:{m} -->\n' for m in markers.split('-')))
    git(root, 'commit', '-qam', 'bad markers')
    old = head(root)
    call(root, 'record', parent=base, tree=tree(root))
    git(root, 'switch', '-qC', 'main', base)
    new = replace(root, old)
    with pytest.raises(ValueError, match='ambiguous work index markers'):
        call(root, 'replay', onto=base, pairs=[[old, new]])


def test_replacement_cannot_drop_index(managed):
    root = managed
    base = head(root)
    call(root, 'init', absent=ABSENT)
    call(root, 'start', absent=ABSENT)
    call(root, 'protect', phase='mutation')
    git(root, 'commit', '--allow-empty', '-qm', 'original')
    old = head(root)
    call(root, 'record', parent=base, tree=tree(root))
    git(root, 'switch', '-qC', 'main', base)
    git(root, 'rm', INDEX)
    git(root, 'commit', '-qm', 'drop index')
    with pytest.raises(ValueError):
        call(root, 'replay', onto=base, pairs=[[old, head(root)]])
