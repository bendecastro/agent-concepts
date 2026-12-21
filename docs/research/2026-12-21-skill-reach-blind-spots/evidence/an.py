import json,glob,os,collections as C
o=json.load(open('/tmp/su/scan.json'))
H=os.path.expanduser('~')
amap={}
for x in o: amap.update(x['asyncmap'])
for st in glob.glob(H+'/.local/state/pi-subagents/runs/async-subagent-runs/*/status.json'):
    try:
        d=json.load(open(st)); steps=d.get('steps') or []
        if len(steps)==1: amap.setdefault(d['runId'],steps[0].get('agent'))
    except: pass
roles={'worker':{'bc-minimal-solution-ladder','bc-tdd'},'routine-worker':{'bc-tdd'},'reviewer':{'bc-code-review'},'planner':{'bc-prd-drafting','bc-plan-slicing','bc-minimal-solution-ladder','bc-codebase-design'},'researcher':{'bc-research'},'oracle':{'bc-codebase-design','bc-diagnosing-bugs'},'re-reviewer':{'bc-code-review','bc-minimal-solution-ladder'},'locator':{'bc-qmd'}}
def role(x):
    if x['agent']: return x['agent']
    if x['runid'] in amap and amap[x['runid']]: return amap[x['runid']]
    if '/tmp' in x['p'] or 'cache-agent-tmp' in x['p']: return '?pressure'
    return '?unknown'
for x in o: x['role']=role(x) if x['child'] else 'PARENT'
skills=sorted(os.listdir(H+'/.pi/agent/skills'))
par=C.Counter(); ch=C.Counter(); comp=C.Counter(); sk=C.Counter()
for x in o:
    ss={s for s,f in x['reads'] if f=='SKILL.md'}
    for s in ss: (ch if x['child'] else par)[s]+=1
    for s,f in {(s,f) for s,f in x['reads']}:
        if f=='SKILL.md': sk[s]+=1
        else: comp[s]+=1
print('sessions',len(o),'parents',sum(not x['child'] for x in o),'children',sum(x['child'] for x in o))
print('roles',C.Counter(x['role'] for x in o if x['child']).most_common(25))
print('\nTOP (skill parent child)')
for s,n in (par+ch).most_common(30): print(s,par[s],ch[s])
print('\nNEVER/<=1:',[ (s,par[s]+ch[s]) for s in skills if par[s]+ch[s]<=1])
print('\nCOMPANION file-reads (sessions) vs SKILL.md sessions')
for s,n in comp.most_common(20): print(s,n,sk[s])
print('\nPER ROLE')
for r in ['worker','routine-worker','bc-drain-worker','reviewer','planner','re-reviewer','oracle','researcher','scout','?unknown']:
    xs=[x for x in o if x['child'] and x['role']==r]
    if not xs: print(r,0); continue
    a=b=any_=0; dflt=C.Counter(); oth=C.Counter(); hadAvail=0
    for x in xs:
        ss={s for s,f in x['reads'] if f=='SKILL.md'}
        av=set(x['avail'])|set(x['taskhas'])
        if x['avail']: hadAvail+=1
        if ss: any_+=1
        if ss&av: a+=1
        if ss-av: b+=1
        for s in ss&av: dflt[s]+=1
        for s in ss-av: oth[s]+=1
        # handed-but-unread
    unread=C.Counter()
    for x in xs:
        ss={s for s,f in x['reads'] if f=='SKILL.md'}
        for s in set(x['avail'])-ss: unread[s]+=1
    print(r,'runs',len(xs),'withAvailList',hadAvail,'anyRead',any_,'readHanded',a,'readNotHanded',b)
    print('  handed&read',dflt.most_common(6)); print('  notHanded read',oth.most_common(6)); print('  handed unread',unread.most_common(6))
