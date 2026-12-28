"""A pinned delivery on a real managed checkout: serial closeouts, stops, returns and dead drivers."""
import json
from pathlib import Path
import re
import subprocess
import sys

import pytest

from test_checkout_recovery import recovery
from test_checkout_status import (ABSENT, HELPER, call, git, head, managed, peer, project, reindex,
                                  status, tree)
from test_checkpoint import (BREAK, BUILD, DOCS, INDEX, INTRO, NAMES, TASK, build, checkpoint, close, item,
                             line, reader, request)
from test_managed_progress import LINE, clean_copy

HOLDER = 'pi 01a293f2 since 2026-12-20 17:43 UTC'
RUN = 'request 31 / run 41'


@pytest.fixture
def delivery(managed):
    """The second name waits for the first; a break and a later task follow."""
    item(managed, INDEX, blocked=INTRO)
    return pinned(managed, [BUILD, BREAK, TASK])


@pytest.fixture
def independent(managed):
    """Neither name waits for the other, so both can land before one gate."""
    return pinned(managed, [BUILD, BREAK, TASK])


def pinned(root, steps):
    line(root, steps, docs=DOCS)
    commit(root, 'line')
    call(root, 'init', absent=ABSENT)
    save(root, 'next', scope=steps[0].get('items', NAMES))
    return root


def commit(root, message):
    reindex(root)
    git(root, 'add', '-A', '--', '.', ':!' + LINE)
    if message == 'line':
        git(root, 'add', LINE)
    git(root, 'commit', '-qm', message)


def member(root, name, **values):
    """What the drain reads back from the item and its own manifest."""
    path = next((root / 'work').rglob(name + '.md'))
    blocked, holder = (re.search(rf'^{key}: (.*)$', path.read_text(), re.M) for key in ('Blocked by', 'Held by'))
    state = path.relative_to(root / 'work').parts[0]
    proof = dict(path=str(path.relative_to(root / 'work')), blocked_by=blocked[1], effect='outstanding',
                 evidence='manifest and review records', run=RUN, ownership='before-claim')
    if state == '2-active':
        proof.update(ownership='recovered', holder=holder and holder[1])
    if state == '3-done':
        proof.update(ownership='released', effect='complete')
    return proof | values


def ask(root, action, holder=None, scope=NAMES, proof=(), **values):
    members = {n: member(root, n) for n in scope}
    if holder:
        members[INTRO]['holder'] = holder
    members[INTRO].update(proof) if INTRO in members else None
    if action != 'next':
        values = dict(owner='confirmed-inactive', effect='outstanding') | values
    return checkpoint(root, request(root, action=action, items=NAMES, members=members, **values))


def save(root, action, **values):
    before = head(root), status(root).read_bytes()
    result = ask(root, action, **values)
    assert before == (head(root), status(root).read_bytes())
    return result['sequence']['progress']


def refused(root, match, action='resume', **values):
    before = (root / LINE).read_bytes()
    with pytest.raises(ValueError, match=match):
        ask(root, action, **values)
    assert (root / LINE).read_bytes() == before


def record(root, message, phase='mutation', reopen=True):
    """One protected commit: the work tree already holds the change."""
    parent = head(root)
    commit(root, message)
    call(root, 'record', parent=parent, tree=tree(root))
    if reopen:
        call(root, 'reopen', proof='exact', pending=False)


def hold(root, name, holder=HOLDER, marker=''):
    """Write or remove the holder line, taking the item from Ready when it is still there."""
    path = next((root / 'work').rglob(name + '.md'))
    text = re.sub(r'^(Held by|Replanning):.*\n', '', path.read_text(), flags=re.M)
    target = root / 'work/2-active' / path.name
    target.parent.mkdir(exist_ok=True)
    path.unlink()
    target.write_text(text.replace('Blocked by:', (f'Held by: {holder}\n' if holder else '') + marker + 'Blocked by:'))


def claim(root, name, **event):
    call(root, 'protect', phase='mutation', **event)
    hold(root, name)
    record(root, f'claim {name}')


def land(root, name, **event):
    call(root, 'protect', phase='landing', **event)
    (root / f'{name}.txt').write_text('built\n')
    record(root, f'land {name}')


def closed(root, name):
    path = root / 'work' / close(root, name, member(root, name))['path']
    path.write_text(path.read_text() + '\n## Outcome\n\nBuilt and checked.\n')


def finish(root, *names):
    """One final gate on a clean copy of the exact tip, then every closeout and the release."""
    call(root, 'protect', phase='final')
    copy = clean_copy(root, 'gate-' + names[0])
    assert all((copy / f'{name}.txt').read_text() == 'built\n' for name in names)
    call(root, 'protect', phase='closeout', gate='passed', command='check', tree=tree(root))
    for name in names:
        closed(root, name)
        record(root, f'close {name}', reopen=False)
    assert call(root, 'release', claims='released', disposition='local') == {'phase': 'idle'}


def groups(result):
    return result['outstanding'], result['recover'], result['waiting']


def start(root):
    assert call(root, 'start', absent=ABSENT)['phase'] == 'safe'


def stop(root, marker='', **values):
    """Save, then lose the holder, then release: the order line-delivery.md asks for."""
    saved = save(root, 'blocked', reason='deferred', **values)
    assert saved['stop']['at'] == 'first' and saved['current']['id'] == 'first'
    call(root, 'protect', phase='mutation')
    hold(root, INTRO, holder=None, marker=marker)
    record(root, 'defer')


def test_serial_closeouts_in_one_run(delivery):
    root = delivery
    base = head(root)
    refused(root, 'outstanding', action='complete', effect='complete', reason='too early')
    start(root)
    assert groups(ask(root, 'resume')) == ([INTRO], [], {INDEX: [INTRO]})
    claim(root, INTRO)
    assert groups(ask(root, 'resume')) == ([], [INTRO], {INDEX: [INTRO]})
    land(root, INTRO)
    # Landed is not closed: the second name still waits, and the first is not built again.
    assert groups(ask(root, 'resume')) == ([], [INTRO], {INDEX: [INTRO]})
    finish(root, INTRO)
    refused(root, 'outstanding', action='complete', effect='complete', reason='one of two')
    start(root)
    assert groups(ask(root, 'resume')) == ([INDEX], [], {})
    claim(root, INDEX)
    assert groups(ask(root, 'resume')) == ([], [INDEX], {})
    land(root, INDEX)
    finish(root, INDEX)
    done = save(root, 'complete', effect='complete', reason='both closeouts')
    assert done['current'] is None and [r['id'] for r in done['completed']] == ['first']
    trace = git(root, 'log', '--reverse', '--format=%s', base + '..HEAD').decode().splitlines()
    assert trace == [f'{act} {name}' for name in NAMES for act in ('claim', 'land', 'close')]
    owners = [json.loads(row.partition(': ')[2])['run'] for row in
              (root.parent / 'manifest.md').read_text().splitlines() if row.startswith('Checkout owner: ')]
    assert owners == ['sample', 'sample']


def results(root, field):
    rows = (root.parent / 'manifest.md').read_text().splitlines()
    return [json.loads(row.partition(': ')[2])[field] for row in rows if row.startswith('Checkout result: ')]


def test_independent_names_share_one_gate(independent):
    root = independent
    base = head(root)
    seen = reader(root)['progress']['seen']
    start(root)
    claim(root, INTRO)
    land(root, INTRO)
    landed = head(root)
    # Landed and still held: enough to choose the next name, never enough to count as done.
    assert groups(ask(root, 'resume')) == ([INDEX], [INTRO], {})
    for proof in ({}, dict(effect='complete')):
        refused(root, 'unverified completion' if proof else 'outstanding', action='complete',
                effect='complete', reason='landed', proof=proof)
    refused(root, 'unverified completion', proof=dict(effect='complete'))
    peer(root, 'rank')
    peer(root, 'line')
    saves = git(root, 'rev-list', '--reverse', landed + '..HEAD').decode().split()
    for missing in ([], saves[:1], saves[1:], saves[::-1]):
        with pytest.raises(ValueError, match='intervening|parent'):
            call(root, 'protect', phase='mutation', intervening=missing)
    assert groups(ask(root, 'resume')) == ([INDEX], [INTRO], {})
    staged = git(root, 'ls-files', '-s')
    claim(root, INDEX, intervening=saves)
    line_and_rank = [row for row in staged.splitlines() if row.endswith((b'order.md', b'sequence.md'))]
    assert len(line_and_rank) == 2 and set(line_and_rank) <= set(git(root, 'ls-files', '-s').splitlines())
    land(root, INDEX)
    assert groups(ask(root, 'resume')) == ([], NAMES, {})
    tip = head(root)
    finish(root, *NAMES)
    trace = git(root, 'log', '--reverse', '--format=%s', base + '..HEAD').decode().splitlines()
    assert trace == [f'claim {INTRO}', f'land {INTRO}', 'rank', 'line', f'claim {INDEX}', f'land {INDEX}',
                     f'close {INTRO}', f'close {INDEX}']
    phases = results(root, 'phase')
    gates = [t for t, phase, before in zip(results(root, 'tip'), phases, [None, *phases]) if phase == 'final' != before]
    assert gates == [tip] and 'early' not in phases
    assert (root / 'work/order.md').read_bytes() == git(root, 'show', saves[0] + ':work/order.md')
    done = save(root, 'complete', effect='complete', reason='one gate, both closeouts')
    assert done['current'] is None and done['seen'] == seen


@pytest.mark.parametrize('between', [[], [TASK], [BREAK]])
def test_another_step_never_joins_the_gate(managed, between):
    first, second = build('first', INTRO), build('second', INDEX)
    root = pinned(managed, [first, *between, second])
    start(root)
    claim(root, INTRO)
    land(root, INTRO)
    only = dict(scope=[INTRO])
    refused(root, 'outstanding', action='complete', effect='complete', reason='landed', **only)
    refused(root, 'verify exact member evidence', scope=[INDEX])
    assert groups(ask(root, 'resume', **only)) == ([], [INTRO], {})
    finish(root, INTRO)
    save(root, 'complete', effect='complete', reason='closed', **only)
    after = save(root, 'next', scope=[INDEX]) if not between else checkpoint(root, request(root))['sequence']['progress']
    expected = (between or [second])[0]
    assert (after['current'] or after['completed'][-1])['id'] == expected['id']


def test_recovery_goes_on_after_a_landed_name(independent):
    root = independent
    subprocess.run([sys.executable, '-c', 'from test_ordered_delivery import *; root = Path(sys.argv[1]); '
                    'start(root); claim(root, INTRO); land(root, INTRO)', root], cwd=Path(__file__).parent, check=True)
    tip = head(root)
    records = git(root, 'rev-list', '--reverse', '-2', 'HEAD').decode().split()
    facts = dict(recovery(root), claims=[['work/' + member(root, INTRO)['path'], 'Held by: ' + HOLDER]])
    refused(root, 'recover that run')
    with pytest.raises(ValueError, match='record'):
        call(root, 'recover', **facts)
    call(root, 'recover', **dict(facts, records=records))
    assert head(root) == tip and groups(ask(root, 'resume')) == ([INDEX], [INTRO], {})
    claim(root, INDEX)
    land(root, INDEX)
    finish(root, *NAMES)
    assert git(root, 'log', '--format=%s', '--', INTRO + '.txt').decode().splitlines() == [f'land {INTRO}']


@pytest.mark.parametrize('marker', ['', 'Replanning: revise the check — decides: agent\n'])
def test_stopped_member_returns(delivery, marker):
    root = delivery
    start(root)
    claim(root, INTRO)
    stop(root, marker)
    pinned = (root / LINE).read_bytes()
    call(root, 'release', disposition='no-landings', claims='released')
    refused(root, 'original claim')
    if marker:
        hold(root, INTRO, holder=None)
        commit(root, 'replan approved')
    refused(root, 'original claim', holder=HOLDER)
    start(root)
    refused(root, 'original claim', holder=HOLDER)
    call(root, 'protect', phase='mutation')
    hold(root, INTRO)
    refused(root, 'dirty checkout')
    record(root, 'return', reopen=False)
    refused(root, 'protected checkout')
    call(root, 'reopen', proof='exact', pending=False)
    assert (root / LINE).read_bytes() == pinned
    assert groups(ask(root, 'resume')) == ([], [INTRO], {INDEX: [INTRO]})
    assert reader(root)['progress']['stop'] is None


def test_replanned_within_the_run(delivery):
    root = delivery
    start(root)
    claim(root, INTRO)
    assert save(root, 'blocked', reason='two reviews found new sequences')['stop']['at'] == 'first'
    call(root, 'protect', phase='mutation')
    hold(root, INTRO, marker='Replanning: revise the check — decides: agent\n')
    record(root, 'replan')
    refused(root, 'original claim')
    call(root, 'protect', phase='mutation')
    hold(root, INTRO)
    record(root, 'approved revision')
    assert groups(ask(root, 'resume')) == ([], [INTRO], {INDEX: [INTRO]})
    assert reader(root)['progress']['stop'] is None


@pytest.mark.parametrize('late', ['holder gone', 'replanning', 'final gate'])
def test_stop_too_late_to_save(delivery, late):
    root = delivery
    start(root)
    claim(root, INTRO)
    if late == 'final gate':
        land(root, INTRO)
        call(root, 'protect', phase='final')
    else:
        call(root, 'protect', phase='mutation')
        marker = 'Replanning: revise the check — decides: agent\n' if late == 'replanning' else ''
        hold(root, INTRO, holder=HOLDER if marker else None, marker=marker)
        record(root, late)
    for action in ('blocked', 'decision'):
        refused(root, 'protected checkout' if late == 'final gate' else 'original claim', action=action, reason='stop')
    assert reader(root)['progress']['current']['id'] == 'first'


def test_return_while_the_run_is_open(delivery):
    root = delivery
    start(root)
    claim(root, INTRO)
    stop(root)
    with pytest.raises(ValueError, match='another run owns checkout'):
        call(root, 'start', absent=ABSENT)
    claim(root, INTRO)
    assert ask(root, 'resume')['recover'] == [INTRO]


@pytest.mark.parametrize('cut', ['started', 'protected', 'committed'])
def test_driver_dies_before_the_holder_is_recorded(delivery, cut):
    root = delivery
    start(root)
    claim(root, INTRO)
    stop(root)
    call(root, 'release', disposition='no-landings', claims='released')
    parent = head(root)
    steps = 'start(root)' + ('; call(root, "protect", phase="mutation")' if cut != 'started' else '')
    if cut == 'committed':
        steps += '; hold(root, INTRO); commit(root, "return")'
    subprocess.run([sys.executable, '-c', 'from test_ordered_delivery import *; root = Path(sys.argv[1]); ' + steps,
                    root], cwd=Path(__file__).parent, check=True)
    refused(root, 'recover that run', holder=HOLDER)
    facts = recovery(root)
    if cut == 'committed':
        with pytest.raises(ValueError, match='reconcile claims'):
            call(root, 'recover', **facts)
        facts.update(claims=[['work/' + member(root, INTRO)['path'], 'Held by: ' + HOLDER]])
        with pytest.raises(ValueError, match='unexpected HEAD'):
            call(root, 'recover', **facts)
        facts.update(interrupted='record', parent=parent, tree=tree(root))
    call(root, 'recover', **facts)
    refused(root, 'original claim' if cut == 'started' else 'protected checkout', holder=HOLDER)
    if cut == 'started':
        call(root, 'protect', phase='mutation')
    if cut != 'committed':
        hold(root, INTRO)
        record(root, 'return')
    else:
        call(root, 'reopen', proof='exact', pending=False)
    assert ask(root, 'resume')['recover'] == [INTRO]


def test_another_holder_keeps_the_pin(delivery):
    root = delivery
    start(root)
    claim(root, INTRO)
    stop(root)
    call(root, 'release', disposition='no-landings', claims='released')
    hold(root, INTRO, holder='pi someone since 2026-12-21 09:00 UTC')
    commit(root, 'other claim')
    for action in ('resume', 'blocked', 'decision'):
        refused(root, 'original claim', action=action, holder=HOLDER, reason='held elsewhere')
    with pytest.raises(ValueError, match='outstanding local claims'):
        call(root, 'start', absent=ABSENT)
    assert reader(root)['progress']['stop']['reason'] == 'deferred'


def test_later_edit_does_not_stop_the_next_name(delivery):
    root = delivery
    seen = reader(root)['progress']['seen']
    start(root)
    claim(root, INTRO)
    land(root, INTRO)
    peer(root, 'line')
    saved = head(root)
    call(root, 'protect', phase='landing', intervening=[saved])
    (root / 'note.txt').touch()
    record(root, 'note')
    finish(root, INTRO)
    peer(root, 'rank')
    assert reader(root)['pending'] is True and reader(root)['progress']['seen'] == seen
    assert groups(ask(root, 'resume')) == ([INDEX], [], {})
    start(root)
    claim(root, INDEX)
    land(root, INDEX)
    finish(root, INDEX)
    done = save(root, 'complete', effect='complete', reason='both closeouts')
    assert done['seen'] == seen and reader(root)['pending'] is True


def test_changed_blocker_keeps_the_pin(delivery):
    root = delivery
    start(root)
    claim(root, INTRO)
    land(root, INTRO)
    finish(root, INTRO)
    pinned = reader(root)['progress']['current']
    item(root, INDEX, blocked='030-maps')
    item(root, '030-maps')
    commit(root, 'new wait')
    refused(root, 'keep the pin and return to the original drain once it closes')
    assert save(root, 'blocked', reason='waits for 030-maps')['current'] == pinned
    closed(root, '030-maps')
    commit(root, 'maps closed')
    assert groups(ask(root, 'resume')) == ([INDEX], [], {})
