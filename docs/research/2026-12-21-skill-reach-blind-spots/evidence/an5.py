import json,re,collections as C
R=json.load(open('/tmp/su2/scan2b.json'))
no=[x for x in R if x['role']=='reviewer' and not x['op_cr']]
hits=C.Counter()
for x in no:
    for l in open(x['p'],errors='ignore'):
        if '"toolCall"' in l and 'code-review' in l:
            for m in re.finditer(r'"name":"(\w+)","arguments":(\{[^}]{0,200})',l):
                if 'code-review' in m.group(2): hits[x['p']]+=1; print(m.group(1), m.group(2)[:160])
print('not-opened runs touching code-review in any tool arg:',len(hits))
ptr=re.compile(r'(task\S*\.md|packet\S*\.md)[^\n]{0,40}(follow|in full)|Read (and follow )?(your|the) (full )?task',re.I)
rv=[x for x in R if x['role']=='reviewer']
for g,ys in [('opened',[x for x in rv if x['op_cr']]),('not',[x for x in rv if not x['op_cr']])]:
    print(g,'pointer-to-task-file',sum(1 for x in ys if ptr.search(x['task'])),len(ys))
