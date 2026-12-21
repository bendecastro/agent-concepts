# Re-scan child runs of selected roles: model, system prompt, task, ordered skill reads.
import json,os,re,sys,hashlib
RUN='/home/ben/.local/state/bc-swarm/2026-12-21-skill-usage-blind-spots'
sys.argv=['x'];exec(open(RUN+'/evidence/an.py').read().split("skills=sorted")[0].replace('/tmp/su/scan.json',RUN+'/evidence/scan.json'))
ROLES={'reviewer','re-reviewer','worker','bc-drain-reviewer','bc-drain-worker'}
pat=re.compile(r'(?:/skills/|/concepts/)([A-Za-z0-9_.-]+)/(?:body/)?([A-Za-z0-9_./-]*\.md)')
res=[]
for x in o:
    if not x['child'] or x['role'] not in ROLES: continue
    r=dict(p=x['p'],role=x['role'],avail=x['avail'],models=[],sys='',task='',calls=[],ts=None)
    n=0
    for l in open(x['p'],errors='ignore'):
        try:d=json.loads(l)
        except:continue
        t=d.get('type')
        if t=='session': r['ts']=d.get('timestamp')
        if t=='model_change': r['models'].append(d.get('provider','')+'/'+d.get('modelId',''))
        if t!='message': continue
        m=d['message']
        if m.get('role')=='assistant' and m.get('model') and not r['models']: r['models'].append(m.get('provider','')+'/'+m['model'])
        if m.get('role')=='system' and not r['sys']:
            s=m.get('sections') or {}; r['sys']=json.dumps(s) if s else json.dumps(m.get('content'))
        if m.get('role')=='user' and not r['task']:
            c=m.get('content'); r['task']=c if isinstance(c,str) else ' '.join(i.get('text','') for i in c if isinstance(i,dict))
        if m.get('role')=='assistant':
            for c in m.get('content') or []:
                if isinstance(c,dict) and c.get('type')=='toolCall':
                    n+=1; a=c.get('arguments') or {}; nm=c.get('name','').lower()
                    s=str(a.get('path','')) if nm=='read' else (str(a.get('command','')) if nm=='bash' else '')
                    f=[(sk,fn) for sk,fn in pat.findall(s)] if (nm=='read' or re.search(r'\b(cat|sed|head|tail|less|bat)\b',s)) else []
                    r['calls'].append((n,nm,f))
    r['ncalls']=n
    res.append(r)
json.dump(res,open('/tmp/su2/scan2.json','w'))
print(len(res))
