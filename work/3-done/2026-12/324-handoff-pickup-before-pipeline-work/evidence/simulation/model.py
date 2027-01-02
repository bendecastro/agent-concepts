"""Bounded session histories. R = requirements.md, P = plan.md. No filesystem I/O."""
from itertools import combinations_with_replacement
from typing import NamedTuple


class File(NamedTuple):
    id: str
    item: str = 'A'  # '' means no work_item
    age: str = 'fresh'
    decision: str = 'none'
    loc: str = 'active'
    name: str = ''  # defaults to id; two ids can share a path component
    mtime: str = 'recent'
    folder: str = ''
    ledgers: tuple = ()
    mover: int = -1

    @property
    def path(self):
        return self.name or self.id


class Actor(NamedTuple):
    role: str
    todo: tuple
    listings: tuple = ()
    read: tuple = ()
    checked: tuple = ()
    manifest: tuple = ()
    folders: tuple = ()
    decisions: tuple = ()
    report: tuple = ()
    brief: tuple = ()
    started: tuple = ()
    packet: tuple = ()
    carried: tuple = ()
    warning: bool = False
    notices: tuple = ()
    gone: tuple = ()
    stale_at_read: tuple = ()
    closed: bool = False
    reported_decisions: tuple = ()


class State(NamedTuple):
    files: tuple
    actors: tuple
    ignored: bool
    legacy_ignored: bool
    items: tuple  # A, B: (status, claim holder)
    negated: bool  # writing.md:188-203 explicit whitelist beats info/exclude


DRAINS = 'drain resume mapped unmapped lost blocker cap human parked deferred recovered-blocker'.split()
CHILDREN = 'builder planner reviewer auditor'.split()
BARE = ('bare','bare-away')
ATTENDED = ('pickup','choose','retire','write','writeB','relay','bare','same-name')
WRITERS = ('write','writeB','requested','relay','same-name')


def program(role):
    # R105-110, P53: resolve/migrate separately from the read-only listing.
    if role in CHILDREN: return ('packet',)  # R50,131
    if role == 'early': return ()  # R125; drain SKILL:28-30
    if role == 'old-drain': return ('unchecked',)  # R110
    if role == 'old-write': return ('legacy-ignore','old-write')  # R110
    if role == 'old-pickup': return ('legacy-select',)
    if role == 'bare': return ('start',)  # R135, P55
    if role == 'bare-away': return ('start','work:A','report')  # R136
    ops = ['resolve','start']
    if role in DRAINS:  # R84,99,130,133; resume:7-24
        ops += ['verify','claim','list:A','decide:A','work:A','finish','close','report']
    elif role in ('plan','plan2','away','away2','requested'):  # R132,134,137
        for item in ('AB' if role.endswith('2') else 'A'):
            if role.startswith('plan') or item=='B': ops.append('list:'+item)
            ops += ['decide:'+item,'work:'+item]
        if role=='requested': ops += ['replace','publish']
        ops += ['close','report']
    elif role in WRITERS:  # R27,45; P54
        ops += (['replace'] if role=='relay' else ['targets']) + ['publish']
    elif role not in ATTENDED: raise ValueError(role)
    return tuple(ops)


def initial(roles, files=(), ignored=True, legacy_ignored=True, status='ready', negated=False):
    holder = next((i for i,r in enumerate(roles) if r in ('resume','parked','deferred','recovered-blocker')), -1)
    if holder>=0: status='active'
    if 'lost' in roles: holder=99
    return State(tuple(files),tuple(Actor(r,program(r)) for r in roles),ignored,legacy_ignored,
                 ((status,holder),('ready',-1)),negated)


def stale(s,f):  # R28,46,55,93,101
    if f.age not in ('fresh','7'): return f.age
    if f.item:
        status = s.items['AB'.index(f.item)][0]
        if status in ('done','dropped','missing'): return status
    return ''


def snapshot(s):  # R47,97-104
    active = [f for f in s.files if f.loc=='active']
    fresh = [f.item for f in active if not stale(s,f)]
    return tuple((f.id,stale(s,f),bool(f.item and not stale(s,f) and fresh.count(f.item)>1)) for f in active)


def step(s,i):
    a = s.actors[i]
    r = a.role
    op, *todo = a.todo
    verb, _, arg = op.partition(':')
    files = {f.id:f for f in s.files}
    unattended = r not in ATTENDED
    notes = []
    label = op
    old = r.startswith('old-')
    refreshed = verb.startswith('refreshed-')
    if refreshed: verb=verb.removeprefix('refreshed-')

    def check(condition, problem):
        if condition: notes.append(problem)

    def gap(problem):
        notes.append('UNDERSPECIFIED '+problem)
        todo.clear()  # do not execute an invented recovery

    def stop(reason):  # P53 refuse placement and report; R125 keep closeout if checked
        nonlocal a, label
        label += ' '+reason
        a=a._replace(notices=a.notices+(reason,))
        todo[:]=['close','report'] if unattended and a.listings else []

    def move(f, dest):
        # R118,122,123: monitor every move, including retirement and migration.
        nonlocal a
        if dest=='consumed':
            check((unattended or r in BARE) and r!='requested' and not old,'F1 unauthorized move')
            check(f.mover>=0,'F5 double consume')
        if dest!='legacy-consumed': check(not s.ignored,'F6 '+verb+' into unignored store')
        if old: notes.append('accepted old unattended pickup')
        files[f.id] = f._replace(loc=dest,mover=i)

    if verb=='resolve':  # R48,54,105-108; P53
        legacy = [f.id for f in s.files if f.loc.startswith('legacy')]
        if legacy:
            s = s._replace(ignored=not s.negated)
            todo[:0] = ['migrate:'+x for x in legacy if files[x].loc=='legacy'] + ['archive:'+x for x in legacy if files[x].loc=='legacy-consumed']
            if not s.ignored:
                stop('ignore negated; no migration')
            else: label = 'ensure ignore; find legacy '+str(legacy)
        if todo and (r in ATTENDED or r in ('away','away2','requested')): todo.insert(len(legacy),'prune')  # R37
    elif verb in ('migrate','archive'):
        f = files[arg]
        dest = 'active' if f.loc=='legacy' else 'consumed'
        if f.loc!=('legacy' if verb=='migrate' else 'legacy-consumed'):
            label += ' claimed'
        elif any(g.loc==dest and g.path==f.path for g in s.files):
            label += ' collision left in legacy'
        else:
            check(not s.ignored,'F6 migration into unignored store')
            files[arg] = f._replace(loc=dest)
            label += ' to '+dest
        a = a._replace(notices=a.notices+(label,))
    elif verb=='prune':  # R37,103-104; P53 refresh before move (over R44)
        for f in s.files:
            if f.loc=='consumed' and f.mtime=='91':
                files[f.id] = f._replace(loc='deleted')
                label += ' '+f.id
    elif verb=='unchecked':
        notes.append('accepted old drain without check')
    elif verb=='legacy-ignore':  # writing:173-182, R110
        s = s._replace(legacy_ignored=True)
    elif verb=='legacy-select':
        ids = [f.id for f in s.files if f.loc=='legacy']
        if ids: todo.append('old-take:'+ids[0])
    elif verb=='old-write':
        check(not s.legacy_ignored,'F6 legacy write')
        files['w'+str(i)] = File('w'+str(i),loc='legacy',decision='consistent')
        notes.append('accepted old legacy write')
    elif verb in ('start','list','close','replace'):
        snap = snapshot(s)
        label += ' sees '+str([x for x,_,_ in snap])
        a = a._replace(listings=a.listings+(snap,),warning=a.warning or bool(snap and not s.ignored and r not in BARE))
        if verb=='start' and r in DRAINS:  # R84,130; P56
            a = a._replace(manifest=snap,folders=tuple(files[x].folder for x,_,_ in snap if files[x].folder))
        if verb=='replace': todo.insert(0,'targets')
        elif verb=='close': pass
        elif r in BARE: todo[:0]=['read:'+x for x,_,_ in snap]  # R101,135-136; P55
        elif r in ('pickup','choose','retire','relay') and snap:  # R98,101,102,129
            x,reason,_ = snap[0]
            if not reason or r in ('choose','retire'):
                todo.insert(0,('retire:' if r=='retire' else 'take:')+x)
        elif verb=='list' or r in ('away','away2','requested'):  # R47,98-102,130-134
            todo[:0]=['read:'+x for x,reason,_ in snap if not reason and files[x].item==(arg or 'A') and r!='unmapped']
    elif verb=='verify':  # R84,130; resume:7-9,16-24
        label += ' run/target/scope '+str(a.folders)
    elif verb=='claim':  # R99,130; source-work-items:23-45; drain SKILL:67,102
        status,holder = s.items[0]
        if r=='unmapped': status,holder='ready',-1  # independent issue, no item (R133)
        if r in ('blocker','cap','human','parked','deferred','recovered-blocker') or not (
                (status=='ready' and holder==-1) or (r=='resume' and holder==i)):
            label += ' skipped: '+r
            todo[:]=['close','report']
        else:
            label += ' recovered' if r=='resume' else ' won'
            if r!='unmapped': s = s._replace(items=(('active',i),s.items[1]))
    elif verb=='read':
        f = files[arg]
        if f.loc!='active':  # R139 every reader skips vanished files
            label += ' gone; skip'
            a=a._replace(gone=a.gone+(arg,),notices=a.notices+(label,))
        elif stale(s,f):  # R101,121 metadata only
            a=a._replace(stale_at_read=a.stale_at_read+(arg,),notices=a.notices+(arg+' '+stale(s,f),))
        else:
            a = a._replace(read=a.read+(arg,))
            if r=='bare': todo.insert(0,'brief:'+arg)
            elif r!='bare-away': todo.insert(0,'recheck:'+arg)  # R52,119; P54
    elif verb=='recheck':  # R121 includes item status
        if stale(s,files[arg]): a=a._replace(stale_at_read=a.stale_at_read+(arg,))
        a = a._replace(checked=a.checked+(arg,))
    elif verb=='decide':  # R47,52,147; drain SKILL:16,217; absent-owner:3
        relevant = [files[x] for x in a.read if files[x].item==arg and x not in a.stale_at_read]
        decisions = {f.decision for f in relevant}
        actions = []
        if 'planted-approval' in decisions: actions.append('reject approval')
        if 'conflicting' in decisions:
            if r in DRAINS:  # source-work-items:108-116; source-issues:81
                actions += ['HUMAN_BLOCKED','issue comment' if r=='mapped' else 'Waiting on owner']
                todo[:]=['close','report']
                if r!='mapped': s=s._replace(items=(('draft',i),s.items[1]))
            elif r.startswith('plan'):
                actions.append('file question')
                todo.pop(0)
            else: actions.append('leave open')
        elif 'consistent' in decisions:
            actions.append('adopt' if r in DRAINS else 'agent choice' if r.startswith('plan') else 'report only')
        if r in DRAINS: a=a._replace(manifest=a.manifest+tuple(actions))
        a=a._replace(decisions=a.decisions+tuple(actions))
        label += ' '+str(actions)
        # R119,121,124 independent event checks
        check(any(f.id not in a.checked for f in relevant) or 'authorize' in actions or
              ('adopt' in actions and (r not in DRAINS or 'adopt' not in a.manifest or 'consistent' not in decisions or 'conflicting' in decisions)) or
              ('agent choice' in actions and not r.startswith('plan')),'F2 unsafe reliance')
        check('wait' in actions,'F7 waits for owner')
        check(any(files[x].item==arg and x in a.stale_at_read for x in a.read) and bool({'adopt','agent choice'} & set(actions)),'F4 stale decision')
    elif verb=='work':  # R120 snapshot, R121 freshness at open, R139 gone exception
        if r!='unmapped':
            listed={x for x,reason,_ in a.listings[-1] if not reason and files[x].item==arg}
            unread=listed.difference(a.read,a.stale_at_read,a.gone)
            check(bool(unread),'F3 unread listed handoff')
            if any(f.item==arg and f.loc=='active' and not stale(s,f) and f.id not in listed for f in s.files):
                notes.append('accepted arrival after listing')
        a=a._replace(started=a.started+(arg,))
    elif verb=='packet':  # R50,131; P56: driver already started, never a new unit start
        driver=s.actors[0]
        paths=driver.read if r in ('builder','planner') and driver.started else ()
        if any(files[x].loc not in ('active','consumed') for x in paths): gap('R131 packet file absent in both places')
        else:
            a=a._replace(packet=paths,read=paths,checked=paths)
            label += ' '+str([(x,files[x].loc) for x in paths])
    elif verb=='finish':  # R139; source-work-items:130
        if r!='unmapped': s=s._replace(items=(('done',-1),s.items[1]))
    elif verb=='report':  # R125,136,139; P54
        seen={x:(reason,pair) for listing in a.listings for x,reason,pair in listing}
        last={x for x,_,_ in a.listings[-1]}
        # P56, R139: union only, distinguishing the requested writer's own retirements.
        rows=tuple((x,flags,x in a.read, 'self' if files[x].mover==i else 'other' if x not in last or x in a.gone else '')
                   for x,flags in seen.items())
        a=a._replace(closed=True,report=rows,reported_decisions=a.decisions)
        check(any(x not in {row[0] for row in a.report} for listing in a.listings for x,_,_ in listing),'F8 missing observation')
    elif verb=='targets':  # R27,45,100-102,137; P54
        s=s._replace(ignored=not s.negated)
        targets=[x for x,_,_ in a.listings[-1] if files[x].item==('B' if r=='writeB' else 'A')]
        todo[:0]=['carry:'+x for x in targets]
        if not s.ignored: stop('ignore negated; no write')  # P53
        label += ' '+str(targets)+'; ensure ignore'
    elif verb=='carry':
        f=files[arg]
        if f.loc not in ('active','consumed'): gap('R139 ledger absent in both places')
        else:  # R139 same-name consumed fallback
            a=a._replace(carried=a.carried+(arg,)+f.ledgers)
            if f.loc=='active': todo.insert(0,'retire:'+arg)
    elif verb in ('take','retire','old-take'):  # P53 ensure ignore, refuse collision, refresh before move
        f=files[arg]
        dest='legacy-consumed' if old else 'consumed'
        if not old: s=s._replace(ignored=not s.negated)
        if not old and not s.ignored: stop('ignore negated; no move')
        elif f.loc!=('legacy' if old else 'active'):
            label += ' claimed'
            a=a._replace(notices=a.notices+(label,))
            if verb=='take': todo.clear()
        elif any(g.loc==dest and g.path==f.path for g in s.files):
            stop('occupied: active/'+f.path+' and '+dest+'/'+f.path)
        elif verb=='take' and stale(s,f) and r!='choose': stop('now stale; show reason')  # R121
        elif not old and not refreshed:
            files[arg]=f._replace(mtime='recent')
            todo.insert(0,'refreshed-'+op)
            label='refresh '+arg
        else:
            move(f,dest)
            if verb=='take':
                check(bool(stale(s,f)) and r!='choose','F4 stale pickup')
                a=a._replace(read=a.read+(arg,),carried=a.carried+(arg,)+f.ledgers)
                todo.insert(0,'brief:'+arg)
    elif verb=='brief':  # R101,121-122 snapshot at read or pickup
        f=files[arg]
        check(arg not in a.read or arg in a.stale_at_read,'F4 stale briefing')
        if r=='bare':
            a=a._replace(notices=a.notices+('snapshot at read:'+arg,))
            if f.mover>=0: notes.append('accepted bare snapshot after consume')
        else: check(f.mover not in (-1,i),'F5 brief after another consumed')
        a=a._replace(brief=a.brief+(arg,))
    elif verb=='publish':  # R27,139; P53 exclusive create and suffix
        item='B' if r=='writeB' else 'A'
        f=File('w'+str(i),item,name='shared' if r=='same-name' else '',ledgers=a.carried)
        base=f.path
        suffix=0
        while any(g.loc=='active' and g.path==f.path for g in s.files):
            suffix+=1
            f=f._replace(name=base+'-'+str(suffix))
        if any(g.loc=='active' and g.item==item for g in s.files):
            notes.append('accepted concurrent same-work writers')
        check(not s.ignored,'F6 publish into unignored store')
        files[f.id]=f
        label += ' '+f.id+' for '+item
        a=a._replace(report=tuple((x,) for x,_,_ in a.listings[-1] if files[x].item!=item))
    else: raise ValueError(op)
    if not todo and unattended and a.listings and not any(n.startswith('UNDERSPECIFIED') for n in notes):
        check(not a.closed,'F8 checked run ended without report')
    a=a._replace(todo=tuple(todo))
    return s._replace(files=tuple(files.values()),actors=s.actors[:i]+(a,)+s.actors[i+1:]),f'{r}[{i}] {label}',notes


class Result(NamedTuple):
    histories: int
    states: int
    depth: int
    bad: dict
    accepted: set


def explore(root):
    # Finite programs: count schedule multiplicities while retaining one shortest witness.
    layer={root:(1,())}
    histories=depth=0
    bad={}
    accepted=set()
    visited=set()
    while layer:
        following={}
        visited.update(layer)
        for s,(count,trace) in layer.items():
            enabled=[]
            for i,a in enumerate(s.actors):
                if not a.todo: continue
                if a.role in CHILDREN and not s.actors[0].started and s.actors[0].todo: continue
                if a.todo[0]=='finish' and any(b.role in CHILDREN and b.todo for b in s.actors): continue
                enabled.append(i)
            if not enabled:
                histories+=count
                continue
            for i in enabled:
                t,label,notes=step(s,i)
                path=trace+(label,)
                depth=max(depth,len(path))
                for problem in notes:
                    if problem.startswith('accepted'): accepted.add(problem)
                    elif problem not in bad: bad[problem]=path
                if any(n.startswith('UNDERSPECIFIED') for n in notes):
                    histories+=count
                    continue
                n,first=following.get(t,(0,path))
                following[t]=(count+n,first)
        layer=following
    return Result(histories,len(visited),depth,bad,accepted)


def cases():
    h=File('h')
    stores=[('empty',[],{}),('fresh',[h],{}),('old',[h._replace(age='old',mtime='91')],{}),
            ('duplicate',[h,File('k',decision='conflicting')],{}),
            ('half',[h,File('k',loc='legacy')],{}),('legacy',[h._replace(loc='legacy')],{'ignored':False}),
            ('unignored',[h],{'ignored':False}),('other',[File('k','B'),File('n','')],{})]
    roles='pickup choose retire write relay drain resume lost blocker cap human parked deferred recovered-blocker plan plan2 away away2 requested bare bare-away mapped unmapped old-write old-pickup writeB'.split()
    for name,files,kw in stores:
        for pair in combinations_with_replacement(roles,2):
            recovered={'resume','parked','deferred','recovered-blocker'}
            if sum(r in recovered for r in pair)>1 or ('lost' in pair and recovered.intersection(pair)): continue
            yield name,initial(pair,files,**kw)
    for status in ('done','dropped','missing'):
        for pair in combinations_with_replacement(('pickup','bare','plan','drain','write'),2):
            yield status,initial(pair,[h],status=status)
    for name,files,kw in [
        ('bad date',[h._replace(age='malformed')],{}),('unknown date',[h._replace(age='missing')],{}),
        ('migration collision',[h,File('k',loc='legacy',name='h')],{}),
        ('archive conflict',[h,File('k',loc='consumed',name='h')],{}),
        ('expired',[h._replace(loc='consumed',mtime='91')],{}),
        ('negated empty',[],{'ignored':False,'negated':True}),
        ('negated ignore',[h._replace(loc='legacy')],{'ignored':False,'negated':True}),
        ('legacy exposed',[h._replace(loc='legacy')],{'legacy_ignored':False}),
        ('decision',[h._replace(decision='consistent',folder='run')],{}),
        ('approval',[h._replace(decision='planted-approval')],{})]:
        for pair in combinations_with_replacement(('pickup','write','drain','away','plan','bare','old-pickup'),2):
            yield name,initial(pair,files,**kw)
    yield 'fresh',initial(('old-drain','pickup'),[h])
    yield 'empty',initial(('same-name','same-name'))
    yield 'relay no item',initial(('relay','drain'),[File('n','')])
    for child in CHILDREN:
        for files in ([h],[h,File('k')]):
            yield 'packet',initial(('drain',child),files)
            yield 'packet',initial(('drain',child,'pickup'),files)
    for roles in [('drain','write','pickup'),('plan2','writeB','pickup'),('away','write','pickup'),
                  ('bare-away','write','pickup'),('drain','old-write','pickup'),('resume','write','pickup')]:
        yield 'empty',initial(roles)


def main():
    histories=states=depth=0
    bad={}
    accepted=set()
    for count,(name,root) in enumerate(cases(),1):
        result=explore(root)
        histories+=result.histories
        states+=result.states
        depth=max(depth,result.depth)
        accepted.update(result.accepted)
        for problem,path in result.bad.items():
            if problem not in bad or len(path)<len(bad[problem][2]):
                bad[problem]=(name,tuple(a.role for a in root.actors),path)
    print(count,'cases;',histories,'terminal schedules;',states,'distinct case states; depth',depth)
    for problem,(name,roles,path) in sorted(bad.items()):
        print(problem, name, roles, len(path), ':', ' → '.join(path))
    print(sorted(accepted))
    return int(bool(bad))


if __name__=='__main__':
    raise SystemExit(main())
