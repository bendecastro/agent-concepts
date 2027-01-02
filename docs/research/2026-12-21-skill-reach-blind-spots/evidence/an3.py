import json,re,collections as C
R=json.load(open('/tmp/su2/scan2b.json'))
F={
 'names bc-code-review/code-review':r'\b(bc-)?code-review\b',
 'gives SKILL.md path':r'code-review/(body/)?SKILL\.md',
 'says load/read/use skill':r'(read|load|use|follow|apply)[^.\n]{0,40}(bc-)?code-review',
 'names review-loops.md':r'review-loops',
 'names review-contract/contract':r'review-contract|contract\.md',
 'opens "First read ben-preferences"':r'^\s*Task: First read .{0,5}~/Sync/CONFIG/ben-preferences',
 'mentions ben-preferences anywhere':r'ben-preferences',
 'mentions pipeline':r'pipeline',
 'mentions swarm':r'swarm',
 'Acceptance Contract block':r'## Acceptance Contract',
 'mentions diff':r'\bdiff\b',
 'plan review (plan/slices/PRD)':r'\b(plan\.md|PRD|slices?|plan review|review the plan)\b',
 'watchdog_diff':r'watchdog_diff',
 'git range (sha..sha)':r'[0-9a-f]{7,40}\.\.\.?[0-9a-f]{7,40}',
}
def table(xs,key):
    op=[x for x in xs if x[key]]; no=[x for x in xs if not x[key]]
    print(f'   opened n={len(op)} | not n={len(no)}')
    for k,p in F.items():
        a=sum(1 for x in op if re.search(p,x['task'],re.I|re.M)); b=sum(1 for x in no if re.search(p,x['task'],re.I|re.M))
        print(f'   {k:42s} {a}/{len(op)}  {b}/{len(no)}')
    tl=lambda ys: sorted(len(y['task']) for y in ys)[len(ys)//2] if ys else 0
    print('   median task chars',tl(op),tl(no))
for role,key,flt in [('reviewer','op_cr',None),('reviewer','op_cr','anthropic/claude-opus-5-5'),('re-reviewer','op_cr',None),('bc-drain-reviewer','op_cr','anthropic/claude-opus-5-5'),('bc-drain-reviewer','op_cr','openai-codex/gpt-6.3-astra')]:
    xs=[r for r in R if r['role']==role and (not flt or r['model']==flt)]
    print('==',role,flt or 'all models'); table(xs,key)
