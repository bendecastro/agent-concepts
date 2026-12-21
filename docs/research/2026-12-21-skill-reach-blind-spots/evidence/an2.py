import json,re,collections as C
R=json.load(open('/tmp/su2/scan2.json'))
def opened(r,names,fn='SKILL.md'):
    for n,nm,f in r['calls']:
        for sk,file in f:
            if sk in names and file.endswith(fn): return n
    return None
CR={'bc-code-review','code-review'}
for r in R:
    r['model']=(r['models'] or ['?'])[0]
    r['op_cr']=opened(r,CR)
    r['op_cr_any']=next((n for n,nm,f in r['calls'] for sk,fi in f if sk in CR),None)
    r['op_lad']=opened(r,{'bc-minimal-solution-ladder','minimal-solution-ladder'})
    r['op_tdd']=opened(r,{'bc-tdd','tdd'})
    r['op_any']=next((n for n,nm,f in r['calls'] if f),None)
json.dump(R,open('/tmp/su2/scan2b.json','w'))
def rate(xs,k): a=sum(1 for x in xs if x[k]); return f"{a}/{len(xs)}"
print('== model x role')
for role,keys in [('reviewer',['op_cr']),('re-reviewer',['op_cr','op_lad']),('worker',['op_tdd','op_lad']),('bc-drain-reviewer',['op_cr','op_any']),('bc-drain-worker',['op_tdd','op_lad','op_any'])]:
    xs=[r for r in R if r['role']==role]
    hl=[r for r in xs if r['avail']]
    print(role,'all',len(xs),'withlist',len(hl),{k:rate(xs,k) for k in keys})
    for m in sorted({r['model'] for r in xs}):
        ys=[r for r in xs if r['model']==m]
        print('   ',m,{k:rate(ys,k) for k in keys})
