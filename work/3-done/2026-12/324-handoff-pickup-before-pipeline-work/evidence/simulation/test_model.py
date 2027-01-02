"""Run named histories; pauses are after the specified atomic step."""
from model import File, initial, step, explore


def run(roles, files=(), schedule=(), expected=(), **kw):
    s = initial(roles.split(), files, **kw)
    problems=[]
    for i, stop in schedule:
        while s.actors[i].todo:
            op = s.actors[i].todo[0]
            s, label, findings = step(s, i)
            problems.extend(n for n in findings if not n.startswith("accepted"))
            if op == stop:
                break
        else:
            assert stop is None, stop
    for i in range(len(s.actors)):
        while s.actors[i].todo:
            s, label, findings = step(s, i)
            problems.extend(n for n in findings if not n.startswith("accepted"))
    assert tuple(problems)==expected, problems
    return s


H = File('h')

def test_r1_never_claimed():
    for role in 'lost blocker cap human parked deferred recovered-blocker'.split():
        s = run(role, [H])
        a = s.actors[0]
        assert not a.read and a.report and s.files == (H,)


def test_r1_empty_bad_dates_and_boundaries():
    assert not run('pickup', ignored=False).ignored
    for age in ['missing','malformed','old','7']:
        assert bool(run('pickup',[H._replace(age=age)]).actors[0].brief) == (age=='7')
    for age in ['90','91']:
        assert (run('pickup',[H._replace(loc='consumed',mtime=age)]).files[0].loc=='deleted') == (age=='91')


def test_r1_migration_races():
    for pair in [('pickup','old-pickup'),('pickup','pickup')]:
        r = explore(initial(pair,[H._replace(loc='legacy')],ignored=False))
        assert not r.bad and r.histories > 1
    assert run('drain',[H._replace(loc='legacy')],ignored=False).ignored


def test_r2_resume_pointer_and_standalone():
    a = run('resume',[H._replace(folder='run')],status='active').actors[0]
    assert a.folders == ('run',) and a.read == ('h',) and a.started
    assert run('plan',[H]).actors[0].read == ('h',)


def test_r3_duplicate_after_legacy_write():
    s = run('old-write drain',[H._replace(decision='conflicting')],[(0,None)])
    assert len(s.actors[1].read)==2 and 'Waiting on owner' in s.actors[1].decisions


def test_r3_recheck_evidence_and_approval():
    for role, expected in [('drain','adopt'),('plan','agent choice'),('away','report only')]:
        a = run(role,[H._replace(decision='consistent')]).actors[0]
        assert a.checked and expected in a.reported_decisions and a.report
    assert 'reject approval' in run('drain',[H._replace(decision='planted-approval')]).actors[0].decisions


def test_r3_requested_supersede():
    s = run('requested',[H])
    assert s.actors[0].report[0][-1]=='self'
    assert s.files[0].loc=='consumed' and 'h' in s.files[1].ledgers and s.actors[0].read


def test_r3_late_replacement_and_close():
    s = run('drain write',[H],[(0,'start'),(1,None)])
    assert s.actors[0].read==('w1',) and len(s.actors[0].report)==2
    for role in ['away','plan','drain']:
        a = run(role+' write',[],[(0,'work:A'),(1,None)]).actors[0]
        assert a.report and not a.read


def test_r1_r3_children_and_moved_packet():
    for child in ['planner','builder','reviewer','auditor']:
        s = run('drain '+child+' pickup',[H],[(0,'work:A'),(2,None),(1,None)])
        a = s.actors[1]
        assert not a.listings and bool(a.read)==(child in ('planner','builder'))


def test_r3_no_skill_and_early_stop():
    assert run('bare-away',[H]).actors[0].report
    assert not run('early',[H]).actors[0].listings
    assert not run('bare',[H._replace(loc='legacy')]).actors[0].brief


def test_r3_issue_and_handwritten():
    for role in ['mapped','unmapped']:
        a = run(role,[H],ignored=False).actors[0]
        assert bool(a.read)==(role=='mapped') and a.warning and a.report


def test_r4_second_scope():
    for role in ['plan2','away2']:
        a = run(role+' writeB',[],[(0,'work:A'),(1,None)]).actors[0]
        assert a.read==('w1',) and a.started==('A','B')


def test_r4_unseen_and_seen_then_gone():
    for role in ['drain','plan','away','bare-away']:
        a = run(role+' write pickup',[],[(0,'work:A'),(1,None),(2,None)]).actors[0]
        assert not a.report
    a = run('drain pickup',[H],[(0,'start'),(1,None)]).actors[0]
    assert a.report and not a.read and a.report[0][-1]


def test_r4_parking_without_wait():
    for role, action in [('drain','Waiting on owner'),('mapped','issue comment'),('plan','file question')]:
        a = run(role,[H._replace(decision='conflicting')]).actors[0]
        assert action in a.decisions and not a.started and a.report


def test_r3_advanced_work_still_fresh_and_skew():
    s=run('drain pickup',[H],[(0,'work:A'),(1,None)])
    assert s.actors[1].brief==('h',)
    assert not run('old-drain',[H]).actors[0].listings
    assert run('old-pickup',[H._replace(loc='legacy')]).files[0].loc=='legacy-consumed'


def test_f3_last_listing_window():
    for role in ('drain','plan','away','bare-away'):
        pause='list:A' if role in ('drain','plan') else 'start'
        a=run(role+' write',[],[(0,pause),(1,None)]).actors[0]
        assert not a.read and bool(a.report)==(role!='bare-away')


def test_r1_r3_supersede_scope():
    unrelated=File('b','B')
    s=run('write',[H,unrelated])
    assert s.files[1]==unrelated and s.actors[0].report==( ('b',), )
    s=run('relay',[File('n','')])
    assert 'n' in s.files[-1].ledgers
    s=run('write',[H,File('k')])
    assert set(s.files[-1].ledgers)=={'h','k'}


def test_r3_lost_claim_and_gone_snapshot():
    s=run('drain drain',[H],[(0,'claim'),(1,None)])
    assert s.actors[0].read and not s.actors[1].read
    s=run('drain pickup',[H],[(0,'list:A'),(1,None)])
    assert not s.actors[0].read and s.actors[0].started


def test_snapshot_brief_and_stale_status():
    assert not run('bare',[H._replace(age='old')]).actors[0].brief
    a=run('bare pickup',[H],[(0,'read:h'),(1,None)]).actors[0]
    assert a.brief and a.notices
    s=run('pickup drain',[H],[(0,'refreshed-take:h'),(1,None)])
    assert s.actors[0].brief
    for role,pause in [('pickup','start'),('plan','list:A')]:
        a=run(role+' drain',[H._replace(decision='consistent')],[(0,pause),(1,None)]).actors[0]
        assert not a.read and not a.decisions


def test_placement_guards():
    for role in ('pickup','retire','write'):
        assert run(role,[H],ignored=False).ignored
        s=run(role,[H],ignored=False,negated=True)
        assert s.files==(H,) and s.actors[0].notices
    legacy=H._replace(loc='legacy')
    assert run('drain',[legacy],ignored=False,negated=True).files==(legacy,)
    files=(H,File('old',name='h',loc='consumed'))
    s=run('pickup',files)
    assert s.files==files and s.actors[0].notices and not s.actors[0].brief


def test_refresh_then_move():
    h=H._replace(age='old',mtime='91')
    assert not explore(initial(('choose','pickup'),[h])).bad
    s=run('choose pickup',[h],[(0,'refreshed-take:h'),(1,None)])
    assert s.files[0].loc=='consumed' and s.files[0].mtime=='recent'


def test_concurrent_publication_and_carry():
    for role in ('write','same-name'):
        s=run(role+' '+role+' pickup',[],[(0,'targets'),(1,None),(0,None)])
        assert len({f.path for f in s.files})==2 and all(row[2] for row in s.actors[2].listings[0])
    s=run('write pickup',[H],[(0,'targets'),(1,None)])
    assert 'h' in s.files[-1].ledgers


def test_all_gone_readers_name_and_skip():
    for role in ('bare','bare-away','plan','away','drain'):
        pause='list:A' if role in ('plan','drain') else 'start'
        a=run(role+' pickup',[H],[(0,pause),(1,None)]).actors[0]
        assert a.gone==('h',) and not a.read and a.notices


def test_named_limits_only():
    for pair,files,limit in [(('bare','pickup'),[H],'bare snapshot after consume'),
                             (('same-name','same-name'),[],'concurrent same-work writers'),
                             (('bare-away','pickup'),[H._replace(loc='legacy')],'arrival after listing')]:
        result=explore(initial(pair,files))
        assert not result.bad and result.accepted=={'accepted '+limit}


if __name__ == '__main__':
    for name, case in list(globals().items()):
        if name.startswith('test_'):
            case()
            print('PASS', name)
