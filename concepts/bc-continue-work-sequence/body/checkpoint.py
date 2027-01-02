"""One guarded Sequence checkpoint. Never executes a task."""
from contextlib import contextmanager
from copy import deepcopy
from graphlib import TopologicalSorter
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import stat
import subprocess
import sys
import tempfile


# Keep the installed sibling for a skills-bus symlink. A standalone alias
# points into the pack; a packaged body has the parallel skill/body layout.
HERE = Path(__file__).absolute().parent
if HERE.name != 'bc-continue-work-sequence':
    HERE = HERE.resolve()
SETUP = (HERE.parents[1] / 'bc-setup-project/body' if HERE.name == 'body'
         else HERE.parent / 'bc-setup-project')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def indexed(root, raw=None):
    script = SETUP / 'work_index.py'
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
    return data


def external_waits(item, proof, declarations):
    targets = {d for d in declarations if ':' in d}
    edges = item.get('external_dependencies', [])
    if not targets and not edges and 'external_dependencies_complete' not in item:
        return
    source = proof.get('source', '')
    start = f"{source}:{item['name']}"
    repair = f'{start} → {sorted(targets)}: incomplete evidence; upgrade reader or verify registration'
    direct = set()
    for edge in edges:
        path, target = edge['path'], edge['target']
        require(edge['status'] == 'done', f"{path}: {target} {edge['status']}: {edge['reason']}; resolve upstream wait")
        require(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', source) and isinstance(path, list)
                and len(path) >= 2 and path[0] == start and path[-1] == target
                and all(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*:[0-9]{3,}-[^\s/:,]+', n) for n in path)
                and edge['direct'] is (target in targets) and (not edge['direct'] or len(path) == 2)
                and isinstance(edge['reason'], str) and edge['reason'].strip(), repair)
        if edge['direct']:
            direct.add(target)
    require(item.get('external_dependencies_complete') is True and direct == targets, repair)


def check_member(root, item, proof, planning, request):
    name = item['name']
    require(proof.get('path') == item['path'] and proof.get('blocked_by') == item['header']['blocked_by'],
            f'{name}: item changed')
    path = root / 'work' / item['path']
    require(path.resolve() == path and path.is_relative_to(root / 'work') and path.is_file(),
            f'{name}: unsafe item path')
    header = re.split(r'^## ', path.read_text(encoding='utf-8'), maxsplit=1, flags=re.M)[0]
    blockers = re.findall(r'^Blocked by:[ \t]*(.*)$', header, re.M)
    require([b.strip() for b in blockers] == ([proof['blocked_by']] if proof['blocked_by'] else []),
            f'{name}: ambiguous or changed header')
    require(isinstance(proof.get('evidence'), str) and proof['evidence'].strip(), f'{name}: missing evidence')
    active = item['folder'] == 'active'
    holder = item['header']['held_by']
    if not planning and (active or request.get('owner') == 'confirmed-inactive'):
        require(isinstance(proof.get('run'), str) and proof['run'].strip(), f'{name}: verify original run')
        if active:
            require(request['action'] != 'next' and proof.get('ownership') == 'recovered'
                    and holder and proof.get('holder') == holder and item['state'] == 'held',
                    f'{name}: verify original claim through drain recovery')
        else:
            require(proof.get('ownership') == 'released' or
                    item['folder'] == 'ready' and proof.get('ownership') == 'before-claim',
                    f'{name}: verify original claim or release')
    require(not (planning and active), f'{name}: competing claim; keep any pin until that build closes')
    require(active or not holder, f'{name}: competing claim')
    return active


def check_order(first, later, names, rows, unresolved):
    # Other waits are checked per member; these can be repaired by editing the line.
    own = names(first)
    for i, name in enumerate(own):
        for dep in rows[name][0]['waits_on'] if name in unresolved else []:
            require(dep not in own[i + 1:], f"{first['id']}: {name} waits for {dep}, listed after it; "
                                            f"give {first['id']} items with {dep} before {name}")
    for position, step in enumerate(later):
        if step['kind'] != 'deliver':
            continue
        planner = [s['id'] for s in later[:position] if s['kind'] == 'plan' and set(names(s)) & set(names(step))]
        for name in [n for n in names(first) if n in unresolved]:
            for dep in rows[name][0]['waits_on']:
                if dep in names(first) or dep not in names(step):
                    continue
                require(name not in rows[dep][0]['blockers'], f'{name}: dependency cycle with {dep}; repair the items')
                back = any(set(rows[n][0]['blockers']) & set(names(first)) for n in names(step) if n in rows)
                repair = (f"split {first['id']} or {step['id']}, each also waits for the other" if back else
                          f"move {' and '.join([*planner, step['id']])} earlier, before {first['id']}")
                raise ValueError(f"{first['id']}: {name} waits for {dep} in {step['id']}; {repair}")


def check_next(seq, names, rows, unresolved):
    steps = seq['plan']['steps']
    position = len(seq['progress']['completed'])
    step, later = steps[position], steps[position + 1:]
    plans = [s for s in steps if s['kind'] == 'plan' and s['batch'] == step['batch']]
    if len(plans) > 1 and plans[-1] in steps[position:]:
        raise ValueError(f"{plans[-1]['id']}: {plans[0]['id']} already plans {step['batch']}; remove {plans[-1]['id']}")
    if step['kind'] == 'deliver':
        for plan in later:
            both = [n for n in names(step) if n in names(plan)] if plan['kind'] == 'plan' else []
            require(not both, f"{step['id']}: builds {', '.join(both)} before {plan['id']} plans it; "
                              f"move {plan['id']} before {step['id']}")
        # A prerequisite listed first in one Build stays valid: resume returns the other as waiting.
        check_order(step, later, names, rows, unresolved)


def check_batch(root, data, assignment, request):
    require(type(data.get('format_version')) is int and data['format_version'] in (1, 2, 3), 'unsupported work data')
    step = assignment['step']
    planning = step['kind'] == 'plan'
    names = assignment['items']
    require(request.get('items') == names, 'batch membership changed')
    scope = step.get('items', names)
    members = request['members']
    require(set(members) == set(scope), 'verify exact member evidence')
    seq = data['sequence']
    deliveries = [s for s in seq['plan']['steps'] if s['kind'] == 'deliver' and s['batch'] == step['batch']]
    rows = {}
    for row in data['items']:
        rows.setdefault(row['name'], []).append(row)
    stopping = request['action'] in ('blocked', 'decision')
    if not stopping:
        for record in data['sequence']['progress']['completed']:
            earlier = record['assignment']['step']
            if earlier['kind'] == 'deliver' and earlier['batch'] == step['batch']:
                for name in earlier.get('items', names):
                    require(rows[name][0]['folder'] == 'done', f'{name}: reconcile prior closeout')
        graph = {n: rows[n][0]['waits_on'] for n in names}
        TopologicalSorter(graph).prepare()

        def named(s):
            return s.get('items') or seq['batches'][s['batch']]['items'] or []

        unresolved = [n for n in scope if members[n]['effect'] != 'complete']
        if request['action'] == 'next':
            check_next(seq, named, rows, unresolved)
            # A pinned Plan can finish whatever the later Builds' order: each is refused at its own turn.
            for i, delivery in enumerate(deliveries if planning else []):
                check_order(delivery, deliveries[i + 1:], named, rows, unresolved)
        if planning and request['action'] == 'complete':
            order = {member: i for i, group in enumerate(request['suggestion']['groups']) for member in group}
            for name, deps in graph.items():
                for dep in deps:
                    require(dep not in order or order[dep] <= order[name], f'{name}: move {dep} earlier')
    outstanding, recover, waiting = [], [], {}
    for name in scope:
        item, = rows[name]
        proof = members[name]
        active = check_member(root, item, proof, planning, request)
        if stopping:
            continue
        require(item['state'] not in ('waiting-on-owner', 'replanning', 'shelved', 'dropped'),
                f"{name}: {item['state']}")
        require(not deliveries or (item['header']['kind'] or '').lower() != 'map', f'{name}: map in build scope')
        # A planned draft keeps its waits for its Build.
        if item['folder'] != 'done' and not (planning and proof['effect'] == 'complete'):
            declarations = [d.strip() for d in (proof['blocked_by'] or '').split(',')]
            external_waits(item, proof, declarations)
            for dep in declarations:
                if ':' in dep or declarations == ['nothing']:
                    continue
                if dep in scope and rows[dep][0]['folder'] != 'done' and not active:
                    if not planning:
                        waiting.setdefault(name, []).append(dep)
                    continue
                repair = ('move it earlier' if request['action'] == 'next' else
                          f"keep the pin and return to the original {'planner' if planning else 'drain'} once it closes")
                require(len(rows.get(dep, [])) == 1 and rows[dep][0]['folder'] == 'done',
                        f'{name}: verify unique completed {dep} or {repair}')
        if proof['effect'] == 'complete':
            require(item['folder'] == 'done' or planning and item['folder'] == 'ready', f'{name}: unverified completion')
        else:
            eligible = item['folder'] == 'draft' if planning else active or item['folder'] == 'ready'
            require(proof['effect'] == 'outstanding' and eligible, f'{name}: not eligible')
            if name not in waiting:
                (recover if active else outstanding).append(name)
    if request['action'] == 'complete':
        require(not outstanding and not recover and not waiting, f'outstanding: {outstanding}')
    if request['action'] == 'resume':
        require(outstanding or recover, 'already complete')
    return dict(outstanding=outstanding, recover=recover, waiting=waiting)


def record_findings(progress, step, request):
    key = step['id']
    saved = progress['results'].get(key)
    if saved:
        review = request.get('review', {})
        require('report' not in request and saved['decision'] == 'pending'
                and isinstance(review, dict) and review.get('source') == key
                and same(review.get('result'), saved) and 'accepted' in review,
                f'{key}: review the exact saved report')
        saved.update(decision='reviewed', accepted=review['accepted'])
        return

    report = request.get('report', {})
    require(isinstance(report, dict) and report.get('source') == key, f'{key}: verify report source')
    findings = report['findings']
    result = dict(findings=findings, evidence=report['evidence'], decision='reviewed', accepted=[])
    progress['results'][key] = result
    ids = [finding['id'] for finding in findings]
    if step.get('acceptAll'):
        result.update(decision='preapproved', accepted=ids)
    elif ids:
        result['decision'] = 'pending'
        progress['stop'] = dict(kind='decision', at=key, next=key,
                                reason=f'{key}: which findings do you accept from {ids}, if any?')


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
            if diagnostic['id'] == step.get('batch') and (current or action not in ('blocked', 'decision')):
                raise ValueError(f"{diagnostic['id']}: {diagnostic['message']}")
        require(step['kind'] in ('task', 'break', 'plan', 'deliver', 'investigate', 'act')
                and not (current and step['kind'] == 'break'),
                f"unsupported step: {step['id']} ({step['kind']})")
        if step['kind'] != 'break' and action in ('next', 'resume'):
            require(request.get('authorized') is True, 'verify step authority')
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
    if remaining and step['kind'] == 'act':
        source_id = step['from']
        result = progress['results'][source_id]
        require(same(request.get('binding'), dict(source=source_id, result=result)),
                f'{source_id}: verify exact action binding')
        if not result['accepted']:
            require(action != 'resume', f'{source_id}: complete as a no-op')
    if remaining and step.get('acceptAll'):
        approval = request.get('preapproval', {})
        evidence = approval.get('evidence') if isinstance(approval, dict) else None
        require(isinstance(evidence, str) and evidence.strip() and same(approval.get('step'), step),
                f"{step['id']}: verify scoped pre-start approval")
    if current:
        if action == 'resume':
            require(step['id'] not in progress['results'], 'review the saved findings first')
            require(effect == 'outstanding', 'verify outstanding effect before resume')
            return progress
        require(action == 'complete' and effect == 'complete', 'unverified completion effect')
        outcome = request['reason']
        require(isinstance(outcome, str) and outcome.strip(), 'invalid completion evidence')
        if step['kind'] == 'investigate':
            record_findings(progress, step, request)
            if progress['stop']:
                return progress
            if step.get('acceptAll'):
                outcome = f'{outcome}; preapproval: {evidence}'
        elif step['kind'] == 'act' and not result['accepted']:
            outcome = f'{outcome}; no-op: nothing accepted from {source_id}'
        if step['kind'] == 'plan':
            progress['suggestions'][step['batch']] = request['suggestion']
        done.append(dict(current, outcome=outcome))
        progress['current'] = None
        return progress
    require(action == 'next', 'no current task')
    if not remaining:
        require(not seq['pending'] or request.get('emptyConfirmed') is True, 'confirm intentional empty remainder')
        progress['stop'] = dict(kind='finished', at=done[-1]['id'] if done else None,
                                reason='No remaining steps', next=None)
        return progress
    record = dict(id=step['id'], assignment=dict(step=step))
    if step['kind'] == 'act':
        record['assignment']['result'] = result
    if 'batch' in step:
        key = step['batch']
        names = seq['batches'][key]['items']
        definition = seq['plan']['batches'][key]
        record['assignment'].update(batch=definition, items=names)
        if 'live' in definition:
            progress['frozen'][key] = names
    if step['kind'] == 'break':
        require('text' not in step, f"{step['id']}: break text needs reviewed repair")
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
    require(digest(raw) == expected, 'stale revision; reread work/sequence.md before retrying')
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
            latest = now[field].get(key)
            if (field == 'results' and value['decision'] == 'pending' and latest and
                    latest['decision'] == 'reviewed' and n < len(now['completed'])):
                value = dict(value, decision='reviewed', accepted=latest['accepted'])
            require(same(latest, value), f'{field} history diverged')
    if n == len(now['completed']) and not now['current']:
        require(not old['stop'] or now['stop'], 'lost stop history')


def policy(root, head, previous=None):
    script = SETUP / 'sequence_policy.py'
    remedy = 'install the current bc-setup-project pack beside this skill'
    require(script.is_file() and not script.is_symlink(), remedy)
    revision = digest(script.read_bytes())
    require(previous is None or previous == revision, 'policy reader changed')
    try:
        reader = runpy.run_path(str(script))
    except (OSError, ImportError, SyntaxError, SystemExit) as error:
        raise ValueError(remedy) from error
    require(type(reader.get('VERSION')) is int and reader['VERSION'] == 1 and callable(reader.get('resolve')), remedy)
    result = reader['resolve'](root)
    require('line' in result['allowed'] or result['decision'].startswith('managed:'), result['remedy'])
    require(result['revision'] == head, 'checkout changed')
    return revision, result


@contextmanager
def interlock(root, authority):
    if not authority['decision'].startswith('managed:'):
        yield None
        return
    script = SETUP / 'checkout_status.py'
    require(script.is_file() and not script.is_symlink(), 'install the current checkout helper')
    helper = runpy.run_path(str(script))
    require('checkpoint_lock' in helper, 'upgrade the checkout helper')
    with helper['checkpoint_lock'](root) as receipt:
        yield receipt


def checkpoint(root, request):
    require(request.get('explicit') is True, 'explicit continuation required')
    head = checkout(root, request)
    authority = policy(root, head)
    path = root / 'work/sequence.md'
    lock = path.with_suffix('.md.lock')
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW
    with interlock(root, authority[1]) as receipt, owned(lock, os.open(lock, flags, 0o600)) as (owner, token):
        owner.write(f'checkpoint pid={os.getpid()}\n'.encode())
        owner.flush()
        data = indexed(root)
        seq = data['sequence']
        require(seq['revision'] == request['revision'], 'stale revision; reread work/sequence.md before retrying')
        original, raw = source(path, seq['revision'])
        history(root, head, seq, request['verified'])
        progress = transition(seq, request)
        response = {}
        pin = seq['progress']['current'] or progress['current']
        batch = pin and 'batch' in pin['assignment']
        if pin and 'result' in pin['assignment'] and request['action'] == 'resume':
            assignment = pin['assignment']
            response['proposed'] = dict(source=assignment['step']['from'], ids=assignment['result']['accepted'])
        if batch:
            checked = check_batch(root, data, pin['assignment'], request)
            if request['action'] == 'resume':
                response = checked
        stop = seq['progress']['stop']
        upcoming = seq['steps'][len(seq['progress']['completed']):]
        hint = dict(old=stop['next'], new=upcoming[0]['id'] if upcoming else None) if stop else None

        def recheck():
            if batch:
                fresh = indexed(root)
                key = pin['assignment']['step']['batch']
                require(fresh['sequence']['revision'] == seq['revision'] and
                        fresh['sequence']['batches'][key] == seq['batches'][key] and
                        not any(d['id'] == key for d in fresh['sequence']['diagnostics']) and
                        check_batch(root, fresh, pin['assignment'], request) == checked, f'{key}: batch changed')
            require(checkout(root, request) == head, 'checkout changed')
            require(policy(root, head, authority[0]) == authority, 'checkout authority changed')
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
            if receipt:
                receipt([lock])
            return dict(sequence=result, hint=hint, **response)
        fd, name = tempfile.mkstemp(dir=path.parent, prefix='.sequence-')
        temp = Path(name)
        with owned(temp, fd) as (stream, identity):
            os.fchmod(fd, stat.S_IMODE(original.st_mode))
            require(stream.write(candidate) == len(candidate), 'short write')
            stream.flush()
            os.fsync(fd)
            require(os.path.samestat(identity, source(temp, result['revision'])[0]), 'temporary file replaced')
            if receipt:
                recheck()
                receipt([lock, temp], seq['revision'], result['revision'])
            recheck()
            os.replace(temp, path)
            saved, contents = source(path, result['revision'])
            require(os.path.samestat(identity, saved) and contents == candidate, 'failed readback')
            require(os.path.samestat(token, lock.lstat()), 'lock replaced during save')
            if receipt:
                receipt([lock])
    return dict(sequence=result, hint=hint, **response)


if __name__ == '__main__':
    try:
        project, = sys.argv[1:]
        print(json.dumps(checkpoint(Path(project), json.load(sys.stdin))))
    except (ValueError, KeyError, TypeError, OSError, subprocess.CalledProcessError) as error:
        sys.exit(f'Stopped: {error}. Reload and reconcile before continuing; never replay an effect.')
