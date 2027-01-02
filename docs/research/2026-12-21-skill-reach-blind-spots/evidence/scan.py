import json,os,re,sys,time,collections,glob
H=os.path.expanduser('~'); S=H+'/.pi/agent/sessions'
skills=set(os.listdir(H+'/.pi/agent/skills'))
cut=time.time()-14*86400
pat=re.compile(r'(?:/skills/|/concepts/)([A-Za-z0-9_.-]+)/(?:body/)?([A-Za-z0-9_./-]*\.md)')
out=[]
files=[]
for r,ds,fs in os.walk(S):
    for f in fs:
        if f.endswith('.jsonl'):
            p=os.path.join(r,f)
            try:
                if os.path.getmtime(p)>=cut: files.append(p)
            except: pass
for p in files:
    child='/run-' in p or '/async-' in p
    runid=None
    m=re.search(r'/([0-9a-f-]{36})/(?:run-\d+|async-[^/]+)',p)
    if m: runid=m.group(1)
    reads=set(); avail=set(); task=''; agent=None; asyncmap={}
    first_user=True
    with open(p,errors='ignore') as fh:
        for line in fh:
            if child and first_user and ('"role":"user"' in line or '"role":"system"' in line):
                try:
                    d=json.loads(line); txt=json.dumps(d['message']['content'])
                    task+=txt[:200000]
                    avail|=set(re.findall(r'<name>([^<]+)</name>',json.dumps(d['message'])))
                    a=re.search(r'active_agent name=\\\\"([^"\\\\]+)',json.dumps(d['message']))
                    if a: agent=a.group(1)
                except: pass
                if '"role":"user"' in line: first_user=False
            if not child and 'Async: ' in line or 'toolName":"subagent' in line:
                for a,i in re.findall(r'([A-Za-z][\w-]*) \[([0-9a-f-]{36})\]',line): asyncmap[i]=a
            if '"toolCall"' not in line or ('SKILL' not in line and '.md' not in line): continue
            try: d=json.loads(line)
            except: continue
            for c in d.get('message',{}).get('content',[]) or []:
                if not isinstance(c,dict) or c.get('type')!='toolCall': continue
                n=c.get('name','').lower(); a=c.get('arguments',{}) or {}
                if n=='read': s=str(a.get('path',''))
                elif n=='bash':
                    s=str(a.get('command','')); s=s if re.search(r'\b(cat|sed|head|tail|less|bat)\b',s) else ''
                else: continue
                for sk,fn in pat.findall(s):
                    reads.add((sk,fn.split('/')[-1] if fn.endswith('SKILL.md') else fn))
    out.append(dict(p=p,child=child,runid=runid,agent=agent,avail=sorted(avail),reads=sorted(reads),taskhas=[s for s in skills if s in task and len(s)>4],asyncmap=asyncmap))
json.dump(out,open('/tmp/su/scan.json','w'))
print(len(files),sum(o['child'] for o in out))
