import json,re,collections as C,random
R=json.load(open('/tmp/su2/scan2b.json'))
op=lambda xs:f"{sum(1 for x in xs if x['op_cr'])}/{len(xs)}"
rv=[r for r in R if r['role']=='reviewer' and r['model']=='anthropic/claude-opus-5-5']
N=lambda x:re.search(r'\b(bc-)?code-review\b',x['task'],re.I)
P=lambda x:re.search(r'code-review/(body/)?SKILL\.md',x['task'])
V=lambda x:re.search(r'(read|load|use|follow|apply)[^.\n]{0,40}(bc-)?code-review',x['task'],re.I)
print('opus reviewer: named',op([x for x in rv if N(x)]),'not named',op([x for x in rv if not N(x)]))
print(' path',op([x for x in rv if P(x)]),' named+verb no path',op([x for x in rv if V(x) and not P(x)]),' named no verb',op([x for x in rv if N(x) and not V(x) and not P(x)]))
print(' withlist',op([x for x in rv if x['avail']]),'nolist',op([x for x in rv if not x['avail']]))
# by date
for x in rv: x['d']=x['ts'][:10]
d=C.defaultdict(list)
for x in rv: d[x['d']].append(x)
print(' by day',{k:op(v) for k,v in sorted(d.items())})
# context of mention in named-not-opened vs opened
for lab,ys in [('NAMED-OPENED',[x for x in rv if N(x) and x['op_cr']]),('NAMED-NOT',[x for x in rv if N(x) and not x['op_cr']])]:
    c=C.Counter()
    for x in ys:
        for m in re.finditer(r'.{0,70}\b(bc-)?code-review\b.{0,50}',x['task'],re.I): c[re.sub(r'\s+',' ',m.group(0))]+=1
    print('\n--',lab)
    for k,v in c.most_common(12): print(v,'|',k)
# position of first read
print('\nposition first code-review SKILL read (opus+all reviewers opened):',C.Counter(min(x['op_cr'],6) for x in R if x['role']=='reviewer' and x['op_cr']))
print('re-reviewer:',C.Counter(min(x['op_cr'],6) for x in R if x['role']=='re-reviewer'))
print('drain-reviewer gpt:',C.Counter(min(x['op_cr'],6) for x in R if x['role']=='bc-drain-reviewer' and x['op_cr'] and 'gpt' in x['model']))
# companion reads in not opened reviewers
no=[x for x in R if x['role']=='reviewer' and not x['op_cr']]
c=C.Counter()
for x in no:
    s={(sk,fi) for n,nm,f in x['calls'] for sk,fi in f}
    for e in s: c[e]+=1
print('\nnot-opened reviewers n',len(no),'any skill-file read',sum(1 for x in no if x['op_any']),c.most_common(15))
print('ncalls median not-opened',sorted(x['ncalls'] for x in no)[len(no)//2],'opened',sorted(x['ncalls'] for x in R if x['role']=='reviewer' and x['op_cr'])[30])
