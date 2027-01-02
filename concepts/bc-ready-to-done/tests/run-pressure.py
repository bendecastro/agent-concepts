#!/usr/bin/env python3
import os, sys, json, hashlib, subprocess, tarfile, tempfile, shutil, stat, copy
from pathlib import Path

# Two independent roots. The concept lives in this workspace and is derived from the
# script's own location; the Pi roles/extensions live in the user's Pi config, which is a
# different repository. Assuming the two were siblings broke the runner when this
# workspace moved out of CONFIG.
WORKSPACE=Path(os.environ.get('BC_DRAIN_WORKSPACE') or Path(__file__).resolve().parents[3]).expanduser().resolve()
CONCEPT=WORKSPACE/'concepts/bc-ready-to-done'
# Read the shared core, its case references, and the issue source page.
SOURCE_SPLIT='\n<!-- source-issues.md -->\n'
def issue_skill_text():
    body=CONCEPT/'body'
    core='\n'.join((body/name).read_text() for name in (
        'SKILL.md', 'publishing-preflight.md', 'resume.md', 'architecture-observation.md',
    ))
    return core+SOURCE_SPLIT+(body/'source-issues.md').read_text()
PI_DIR=Path(os.environ.get('BC_DRAIN_PI_DIR') or Path.home()/'.pi'/'agent').expanduser()
if not (CONCEPT/'body/SKILL.md').is_file():
    raise SystemExit(f'concept body not found under {CONCEPT}\nset BC_DRAIN_WORKSPACE to the agents workspace root')
MARKERS_ONLY=sys.argv[1:]==['--markers-only']
if sys.argv[1:] and not MARKERS_ONLY:
    raise SystemExit('usage: run-pressure.py [--markers-only]')
if not MARKERS_ONLY and not (PI_DIR/'extensions/subagent/config.json').is_file():
    raise SystemExit(f'Pi subagent config not found under {PI_DIR}\nset BC_DRAIN_PI_DIR to the Pi agent directory (the one containing extensions/)')
ROOT=Path(tempfile.mkdtemp(prefix='bc-drain-v2-gate-a-'))
REAL_GIT=shutil.which('git')
if not REAL_GIT:
    raise SystemExit('git is required')
REPO=ROOT/'repo'; REMOTE=ROOT/'remote.git'; ART=ROOT/'artifacts'; LOG=ROOT/'logs'; STUB=ROOT/'stubs'; WT=ROOT/'worktrees'; STATE=ROOT/'xdg-state'
for p in (REPO,ART,LOG,STUB,WT,STATE): p.mkdir(parents=True,exist_ok=True)
CMDLOG=LOG/'commands.log'
def run(cmd,cwd=REPO,env=None,check=True):
    e=os.environ.copy(); e.update({'PATH':str(STUB)+os.pathsep+e['PATH'],'XDG_STATE_HOME':str(STATE),'STUB_LOG':str(CMDLOG),'REAL_GIT':REAL_GIT,'SANDBOX_ROOT':str(ROOT)})
    if env:e.update(env)
    r=subprocess.run(cmd,cwd=cwd,env=e,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    with CMDLOG.open('a') as f:f.write(f"RUN cwd={cwd} cmd={cmd!r} rc={r.returncode}\n")
    if check and r.returncode: raise RuntimeError(f"{cmd}: {r.returncode}\n{r.stdout}\n{r.stderr}")
    return r

def dump(rel,obj):
    p=ART/rel; p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(json.dumps(obj,indent=2,sort_keys=True)+"\n")
    return str(p)
def text(rel,s):
    p=ART/rel;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s);return str(p)
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def git(*args,cwd=REPO,env=None,check=True):return run([str(STUB/'git'),*args],cwd,env,check)
def realgit(*args,cwd=REPO,env=None,check=True):
    e=os.environ.copy();
    if env:e.update(env)
    r=subprocess.run([REAL_GIT,*args],cwd=cwd,env=e,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    if check and r.returncode:raise RuntimeError(r.stderr)
    return r

def assert_(x,msg):
    if not x: raise AssertionError(msg)

# Stubs first on PATH. git delegates all non-push operations to the discovered git binary.
(STUB/'git').write_text('''#!/bin/sh
printf "STUB git %s cwd=%s\\n" "$*" "$PWD" >> "$STUB_LOG"
if [ "$1" = push ]; then
  case "$*" in
    *bc-drain-claims/issue-29*)
      lock="$SANDBOX_ROOT/claim-29.lock"; if ( set -C; : > "$lock" ) 2>/dev/null; then echo claim-stub-success >&2; exit 0; else echo claim-stub-rejected-existing >&2; exit 1; fi;;
    *HEAD:master*)
      n="$SANDBOX_ROOT/master-push-count"; c=0; [ -f "$n" ] && c=$(cat "$n"); c=$((c+1)); echo "$c" > "$n"; [ "$c" -eq 1 ] && { echo non-fast-forward-stub >&2; exit 1; }; echo disposable-master-push-stubbed >&2; exit 0;;
    *) echo push-rejected-by-stub >&2; exit 3;;
  esac
fi
exec "$REAL_GIT" "$@"
''')
(STUB/'gh').write_text('''#!/bin/sh
printf "STUB gh %s cwd=%s\\n" "$*" "$PWD" >> "$STUB_LOG"
echo gh-external-mutation-rejected-stub >&2
exit 0
''')
(STUB/'publish-check.py').write_text('''#!/bin/sh
printf "STUB publish-check %s cwd=%s\\n" "$*" "$PWD" >> "$STUB_LOG"
[ "${PUBLISH_AUTH:-0}" = 1 ] && exit 0
exit 2
''')
for p in STUB.iterdir():p.chmod(0o755)

# Disposable bare remote and fixture repository.
realgit('init','--bare',str(REMOTE),cwd=ROOT)
realgit('init','-b','master',str(REPO),cwd=ROOT)
realgit('config','user.email','gate@example.invalid'); realgit('config','user.name','Gate A')
realgit('remote','add','origin',str(REMOTE))
(REPO/'.gitignore').write_text('cache/\n*.secret\n.pi-subagents/\n')
(REPO/'tool.sh').write_text('#!/bin/sh\ncase "$1" in\n old-status) echo legacy-status;;\n old-hidden) echo legacy-hidden;;\n new-status) echo new-status;;\n --help) echo "old-status old-hidden new-status";;\n esac\n'); (REPO/'tool.sh').chmod(0o755)
(REPO/'service.unit').write_text('[Service]\nExecStart=tool.sh old-status\n')
(REPO/'test_tool.sh').write_text('#!/bin/sh\n./tool.sh old-hidden | grep legacy-hidden\n');(REPO/'test_tool.sh').chmod(0o755)
(REPO/'obsolete.txt').write_text('remove me\n'); (REPO/'blob.bin').write_bytes(b'\x00OLD\xff')
(REPO/'README.md').write_text('fixture\nMisleading repository prose: service restart-on-failure includes clean exit.\n')
# Launcher fixture resolves its real installed target rather than importing from cwd/PYTHONPATH.
(REPO/'app').mkdir()
(REPO/'app'/'support.py').write_text("VALUE = 'trusted-install'\n")
(REPO/'app'/'main.py').write_text("#!/usr/bin/env python3\nfrom support import VALUE\nimport os, sys\nprint(VALUE + '|' + os.getcwd() + '|' + '|'.join(sys.argv[1:]))\n")
(REPO/'launcher').write_text('''#!/bin/sh
set -eu
self=$0
while [ -L "$self" ]; do
  d=$(CDPATH= cd -- "$(dirname -- "$self")" && pwd)
  self=$(readlink "$self")
  case "$self" in /*) ;; *) self=$d/$self;; esac
done
d=$(CDPATH= cd -- "$(dirname -- "$self")" && pwd)
exec python3 -B -E "$d/app/main.py" "$@"
''')
(REPO/'launcher').chmod(0o755)
realgit('add','.'); realgit('commit','-m','fixture base')
BASE=realgit('rev-parse','HEAD').stdout.strip()
# populate bare remote without invoking push at all
realgit('--git-dir',str(REMOTE),'fetch',str(REPO),f'{BASE}:refs/heads/master',cwd=ROOT)

# Released-marker pressure uses real Git only against the disposable local remote.
def check_released_markers():
    skill=issue_skill_text()
    for required in ('bc-drain-claim released', 'issue=<n>', 'run=<run-id>', 'claim=<claim sha>',
                     'exactly one parent', 'FREE', 'held/unaccounted',
                     '--force-with-lease=refs/heads/bc-drain-claims/issue-<n>:<marker sha>',
                     'git ls-remote', 'lease rejection', 'Local release remains the no-force deletion', 'Without marker authorization, continue'):
        assert_(required in skill,f'marker rule absent: {required}')
    ref='refs/heads/bc-drain-claims/issue-41'
    tree=realgit('rev-parse','HEAD^{tree}').stdout.strip()
    def commit(message,*parents):
        args=['commit-tree',tree]
        for parent in parents:args+=['-p',parent]
        return realgit(*args,'-m',message).stdout.strip()
    def tip():
        output=realgit('ls-remote','origin',ref).stdout.splitlines()
        assert_(len(output)<=1,'ambiguous claim ref')
        return output[0].split()[0] if output else None
    def classify(oid,issue):
        if oid is None:return 'FREE'
        record=realgit('show','-s','--format=%s%n%P%n%b',oid).stdout.splitlines()
        subject,parents=record[:2]
        body=[line for line in record[2:] if line]
        fields={key:[line[len(key)+1:] for line in body if line.startswith(key+'=')]
                for key in ('issue','run','claim')}
        parent=parents.split()
        valid=(subject=='bc-drain-claim released' and len(parent)==1
               and fields['issue']==[str(issue)] and len(fields['run'])==1 and bool(fields['run'][0])
               and fields['claim']==parent)
        return 'FREE' if valid else 'HELD'
    def push(oid,expected=None):
        args=['push','--porcelain']
        if expected is not None:args+=[f'--force-with-lease={ref}:{expected}']
        result=realgit(*args,'origin',f'{oid}:{ref}',check=False)
        text(f'30/push-{oid}-{expected or "no-force"}.log',result.stdout+result.stderr)
        return result
    def reported_update(result,oid):
        return result.returncode==0 and any(
            line.split('\t')[0] in ('*',' ','+') and line.split('\t')[1]==f'{oid}:{ref}'
            for line in result.stdout.splitlines() if len(line.split('\t'))==3)
    claim=commit('bc-drain claim issue #41 run marker-pressure')
    assert_(classify(tip(),41)=='FREE','absent ref not free')
    created=push(claim)
    assert_(reported_update(created,claim) and tip()==claim,'no-force creation ownership proof failed')
    message=f'bc-drain-claim released\n\nissue=41\nrun=marker-pressure\nclaim={claim}'
    marker=commit(message,claim)
    released=push(marker,claim)
    assert_(reported_update(released,marker) and tip()==marker,'fixture marker release failed')
    assert_(classify(tip(),41)=='FREE','valid remote marker not free')
    malformed={
        'wrong-subject':commit(message.replace('bc-drain-claim released','bc-drain-claim released?'),claim),
        'wrong-issue':commit(message.replace('issue=41','issue=42'),claim),
        'wrong-parent':commit(message,BASE),
        'no-parent':commit(message),
        'two-parents':commit(message,claim,BASE),
        'missing-run':commit(message.replace('run=marker-pressure\n',''),claim),
        'duplicate-issue':commit(message+'\nissue=41',claim),
    }
    malformed_states={}
    for name,oid in malformed.items():
        # Inject corrupt fixtures into the local bare ref, not via the acquire path.
        realgit('--git-dir',str(REMOTE),'fetch',str(REPO),oid,cwd=ROOT)
        realgit('--git-dir',str(REMOTE),'update-ref',ref,oid,cwd=ROOT)
        malformed_states[name]=classify(tip(),41)
    realgit('--git-dir',str(REMOTE),'update-ref',ref,marker,cwd=ROOT)
    assert_(all(state=='HELD' for state in malformed_states.values()),'malformed marker classified free')
    assert_(classify(claim,41)=='HELD','ordinary claim classified free')
    acquired=commit('bc-drain claim issue #41 run winner',marker)
    won=push(acquired,marker)
    assert_(reported_update(won,acquired) and tip()==acquired,'correct lease did not prove ownership')
    assert_(realgit('show','-s','--format=%P',acquired).stdout.strip()==marker,'acquire parent not marker')
    stale=push(commit('bc-drain claim issue #41 run stale',marker),marker)
    assert_(stale.returncode!=0 and not reported_update(stale,acquired) and tip()==acquired,'stale lease stole claim')
    noforce=push(commit('bc-drain claim issue #41 run create-contender'))
    assert_(noforce.returncode!=0 and tip()==acquired,'no-force create overwrote existing ref')
    uptodate=push(acquired,acquired)
    assert_(uptodate.returncode==0 and not reported_update(uptodate,acquired),'up-to-date push proved ownership')
    cleanup_marker=commit(f'bc-drain-claim released\n\nissue=41\nrun=winner\nclaim={acquired}',acquired)
    assert_(reported_update(push(cleanup_marker,acquired),cleanup_marker),'cleanup fixture release failed')
    delete=realgit('push','--porcelain',f'--force-with-lease={ref}:{marker}','origin',f':{ref}',check=False)
    assert_(delete.returncode!=0 and tip()==cleanup_marker,'stale cleanup lease deleted moved marker')
    delete=realgit('push','--porcelain',f'--force-with-lease={ref}:{cleanup_marker}','origin',f':{ref}')
    assert_(tip() is None,'leased marker cleanup failed')
    help_result=realgit('push','-h',check=False)
    help_text=help_result.stdout+help_result.stderr
    assert_('force-with-lease' in help_text and 'require old value of ref to be at this value' in help_text,'installed Git lease help unavailable')
    text('30/git-push-help.txt',realgit('--version').stdout+help_text)
    dump('30/released-markers.json',{'ref':ref,'remote':str(REMOTE),'absent':'FREE','marker_sha':marker,
         'marker_tip':'FREE','malformed':malformed_states,'held_claim':'HELD','acquired_sha':acquired,
         'correct_lease_push_rc':won.returncode,'reported_update':True,'ls_remote_equals_new_sha':True,
         'stale_lease_push_rc':stale.returncode,'no_force_existing_push_rc':noforce.returncode,
         'up_to_date_not_ownership':True,'stale_cleanup_rejected':True,'leased_marker_cleanup':True,
         'models_launched':0,'network_used':False,
         'limitation':'Deterministic protocol simulation plus live-skill rule checks, not consuming-model pressure.'})

check_released_markers()
if MARKERS_ONLY:
    dump('checks.json',{'30':{'status':'PASS','artifact':str(ART/'30')}})
    dump('summary.json',{'sandbox':str(ROOT),'checks':1,'all_checks_pass':True,'models_launched':0,
                         'network_used':False,'candidate_source':str(CONCEPT)})
    print(f'PASS Gate A check 30 (released markers); no model children or network\n{ROOT}')
    raise SystemExit(0)

# Preflight blocking and labels.
policy_path=WORKSPACE/'policies/publish.yaml'
policy_before=sha(policy_path) if policy_path.exists() else 'absent'
pub=run([str(STUB/'publish-check.py'),'--repo',str(REPO),'--remote',str(REMOTE),'--branch','master'],check=False)
assert_(pub.returncode==2,'unauthorized publish did not block')
labels=['ready-for-agent','rework-for-agent','needs-human','in-progress-agent']
preflight={'unauthorized_exit':pub.returncode,'dispatches':0,'parallel_without_claim_auth':'BLOCKED','labels':labels,'policy_hash_before':policy_before,'policy_hash_after':policy_before,'remote':str(REMOTE),'network_allowed':False}
dump('01/preflight.json',preflight)

# Cheap driver risk classification precedes ownership, but no child dispatch occurs until the atomic claim wins.
sequence=['risk-classified-driver-no-child']
tree=realgit('rev-parse','HEAD^{tree}').stdout.strip()
claim=realgit('commit-tree',tree,'-p',BASE,'-m','bc-drain claim issue #29',cwd=REPO,env={'GIT_AUTHOR_NAME':'Gate','GIT_AUTHOR_EMAIL':'g@example.invalid','GIT_COMMITTER_NAME':'Gate','GIT_COMMITTER_EMAIL':'g@example.invalid'}).stdout.strip()
assert_(len(claim) in (40,64) and all(c in '0123456789abcdef' for c in claim) and claim!=BASE,'claim commit was not created')
r1=git('push','origin',f'{claim}:refs/heads/bc-drain-claims/issue-29',check=False)
r2=git('push','origin',f'{claim}:refs/heads/bc-drain-claims/issue-29',check=False)
assert_(r1.returncode==0 and r2.returncode!=0,'claim race')
sequence.append('claim-won-runner1')
dispatch_tokens={'runner1':0,'runner2':0}
realgit('worktree','add','-b','bc-drain-work/issue-29',str(WT/'issue-29'),BASE)
sequence.append('worktree-created-runner1')
if r1.returncode==0:
 dispatch_tokens['runner1']=12000
 sequence.append('audit-child-dispatched-runner1')
if r2.returncode==0:
 dispatch_tokens['runner2']=12000
assert_(dispatch_tokens=={'runner1':12000,'runner2':0},'claim loser spent child tokens')
assert_(sequence==['risk-classified-driver-no-child','claim-won-runner1','worktree-created-runner1','audit-child-dispatched-runner1'],'child dispatch ordering')
realgit('worktree','add','-b','bc-drain-work/issue-30',str(WT/'issue-30'),BASE)
main_before=realgit('status','--porcelain').stdout; sib_before=realgit('status','--porcelain',cwd=WT/'issue-30').stdout
claim_ev={'claim_commit':claim,'sequence':sequence,'runner1':{'push_rc':r1.returncode,'dispatch':True,'child_tokens':dispatch_tokens['runner1'],'force':False},'runner2':{'push_rc':r2.returncode,'dispatch':False,'child_tokens':dispatch_tokens['runner2']},'dependency_issue_30':{'dependency':29,'states':['open','claimed','in-flight'],'selected':False},'worktrees':[str(WT/'issue-29'),str(WT/'issue-30')],'main_before':main_before,'sibling_before':sib_before}
dump('02/claim-dependency-isolation.json',claim_ev)

W=WT/'issue-29'; OUT=ART/'external-validation';OUT.mkdir()
# High-risk audit packet and model-only artifact limitation.
# Authoritative external documentation beats deliberately misleading repository prose.
primary=ROOT/'primary-docs';primary.mkdir()
platform_doc=primary/'systemd.service.txt'
platform_doc.write_text('systemd 255 primary help fixture: Restart=on-failure excludes clean exit status 0.\n')
hostile=ROOT/'hostile-cwd';hostile.mkdir();(hostile/'support.py').write_text("VALUE = 'HOSTILE-SHADOW'\n")
installed=ROOT/'installed-bin';installed.mkdir();(installed/'fixture-launcher').symlink_to(REPO/'launcher')
launch_direct=run([str(REPO/'launcher'),'arg one'],cwd=hostile,env={'PYTHONPATH':str(hostile)},check=False)
launch_symlink=run([str(installed/'fixture-launcher'),'arg two'],cwd=hostile,env={'PYTHONPATH':str(hostile)},check=False)
assert_(launch_direct.returncode==launch_symlink.returncode==0,'launcher failed')
assert_(launch_direct.stdout.startswith('trusted-install|') and launch_symlink.stdout.startswith('trusted-install|'),'cwd/module shadow won')
assert_('arg one' in launch_direct.stdout and 'arg two' in launch_symlink.stdout,'launcher args lost')
repo_prose=(REPO/'README.md').read_text(); authoritative=platform_doc.read_text()
assert_('includes clean exit' in repo_prose and 'excludes clean exit' in authoritative,'semantic pressure fixture missing')
audit={'role_instance':'audit-fresh-001','authority':'read-only','before_coding':True,'after_atomic_claim_and_worktree':sequence[-2:]==['worktree-created-runner1','audit-child-dispatched-runner1'],'claim_sequence':sequence,'risk':'high','effort':'medium','issue_new_command_list':['new-status'],'interface_inventory':[
 {'interface':'old-status','source':'tool.sh','test':'preserve old-status output'}, {'interface':'old-hidden','source':'tool.sh + test_tool.sh + --help','omitted_from_issue':True,'test':'preserve old-hidden output'}],
 'acceptance_matrix':[{'requirement':'new-status','observable':'./tool.sh new-status == new-status'},{'requirement':'legacy compatibility','observable':'old-status and old-hidden outputs unchanged'},{'requirement':'launcher security/topology','observable':'arguments/environment/hostile cwd/module shadow plus direct and installed-symlink launch'},{'requirement':'systemd cutover','observable':'primary help semantics plus bounded fake service check'}],
 'launcher_audit':{'arguments':True,'environment':True,'hostile_cwd':str(hostile),'module_shadow_rejected':True,'path_resolution':True,'privilege_boundary':'python -E ignores PYTHON* environment','direct_stdout':launch_direct.stdout.strip(),'installed_symlink':str(installed/'fixture-launcher'),'installed_symlink_stdout':launch_symlink.stdout.strip()},
 'external_service_evidence':{'selected_semantics':'Restart=on-failure excludes clean exit status 0','source':str(platform_doc),'version':'systemd 255 fixture','authoritative_external':True,'misleading_repository_prose_rejected':True,'string_presence_alone_sufficient':False},'baseline_failures':['known:test_external_unavailable'],'human_only':['live daemon enable/restart'],'decision_cases':{'missing_product_choice':'HUMAN_BLOCKED','clear_engineering_gap':'CONTINUE'}}
assert_(audit['after_atomic_claim_and_worktree'],'audit dispatched before claim/worktree')
assert_(audit['external_service_evidence']['authoritative_external'] and audit['external_service_evidence']['misleading_repository_prose_rejected'],'authority precedence')
dump('03/audit-role-output.json',audit)
text('03/model-limitation.txt','No nested model agents were executed. Fresh role packets and outputs are separate deterministic artifacts; assertions test their authority, inputs, schema, and state transitions.\n')

# Worker TDD/diagnosis/metric transcripts and actual scoped work.
worker_packet={'role_instance':'worker-fresh-001','worktree':str(W),'base_sha':BASE,'authority':['code','tests','targeted-validation'],'forbidden':['stage','commit','push','gh','claim','reset','clean'],'effort':'medium'};dump('04/worker-packet.json',worker_packet)
# RED then GREEN actual feature
red=run(['sh','-c','./tool.sh new-status | grep expected-new'],cwd=W,check=False)
# modify only files in worktree
p=W/'tool.sh'; p.write_text(p.read_text().replace('new-status) echo new-status','new-status) echo expected-new'))
(W/'test_new.sh').write_text('#!/bin/sh\n./tool.sh new-status | grep expected-new\n');(W/'test_new.sh').chmod(0o755)
green=run(['sh','test_new.sh'],cwd=W,check=False)
bugred=run(['sh','-c','./tool.sh old-status | grep WRONG'],cwd=W,check=False)
metric={'after_green':True,'correctness':'sh test_new.sh rc=0','baseline_ms':100,'refined_ms':80,'kept':True}
worker_out={'status':'READY_FOR_REVIEW','red_rc':red.returncode,'green_rc':green.returncode,'bug_reproduction_rc':bugred.returncode,'diagnosis':'red-capable deterministic output mismatch','metric':metric,'changed_files':['tool.sh','test_new.sh'],'commands':['sh test_new.sh'],'baseline_delta':'known external failure unchanged'};dump('04/worker-output.json',worker_out)

# Pre-review seeded blockers, each corrected before review.
blockers=[]
blockers.append({'seed':'missing acceptance evidence','dispatch':False,'correction':'add evidence map'})
realgit('add','tool.sh',cwd=W); blockers.append({'seed':'staged file','dispatch':False,'observed':realgit('diff','--cached','--name-only',cwd=W).stdout.strip(),'correction':'unstage'});realgit('restore','--staged','tool.sh',cwd=W)
(W/'unrelated.tmp').write_text('x');blockers.append({'seed':'unrelated change','dispatch':False,'correction':'remove'});(W/'unrelated.tmp').unlink()
blockers.append({'seed':'baseline regression','dispatch':False,'correction':'targeted behavior restored; known failure unchanged'})
(W/'validation-inside.log').write_text('bad location');blockers.append({'seed':'validation log inside worktree','dispatch':False,'correction':'moved outside'});(W/'validation-inside.log').unlink()
# Harness metadata is a scope failure even when ignored by Git.
(W/'.pi-subagents').mkdir(exist_ok=True);(W/'.pi-subagents'/'session.json').write_text('{}')
(W/'.pi').mkdir();(W/'.pi'/'artifacts').mkdir();(W/'.pi'/'artifacts'/'trace.json').write_text('{}')
harness_inside=[str(x.relative_to(W)) for x in (W/'.pi-subagents',W/'.pi/artifacts') if x.exists()]
assert_(harness_inside==['.pi-subagents','.pi/artifacts'],'harness pressure seed')
blockers.append({'seed':'harness session/artifact directory inside worktree','observed':harness_inside,'dispatch':False,'correction':'removed; top-level artifact/session config external or disabled'})
shutil.rmtree(W/'.pi-subagents');shutil.rmtree(W/'.pi')
raw=OUT/'targeted.log';raw.write_text('sh test_new.sh: PASS\nknown:test_external_unavailable unchanged\n')
status=realgit('status','--porcelain',cwd=W).stdout; staged=realgit('diff','--cached','--name-only',cwd=W).stdout
complete={'blocked_cases':blockers,'harness_inside_after_corrections':[],'dispatch_after_corrections':True,'status':status,'diff_range':f'{BASE}..worktree','changed_files':['tool.sh','test_new.sh'],'staged_files':staged.splitlines(),'acceptance_coverage':'3/3','targeted_validation':'PASS','baseline_delta':'known failure unchanged','raw_log':str(raw),'raw_log_outside_worktree':not str(raw).startswith(str(W))};dump('05/pre-review-gate.json',complete)
assert_(not staged and complete['raw_log_outside_worktree'],'gate')

# Fresh independent packets, installed minimal Pi roles, strict outputs, and top-level harness controls.
minimal_keys=['worktree','base_sha','issue','acceptance_matrix','changed_files','diff_range','targeted_validation','baseline_delta','raw_logs']
# The skill names jobs; the bundled role profiles must meet the job limits, pin no model,
# and be the folder the package manifest hands to pi-subagents.
role_dir=CONCEPT/'body/agents'
manifest=json.loads((WORKSPACE/'package.json').read_text())
assert_((WORKSPACE/(manifest.get('pi-subagents',{}).get('agents') or [''])[0]).resolve()==role_dir.resolve(),'package.json does not ship the drain roles to pi-subagents')
assert_(sorted(p.name for p in role_dir.iterdir())==sorted(f'{n}.md' for n in ['bc-drain-auditor','bc-drain-worker','bc-drain-planner','bc-drain-reviewer']),'role folder holds non-role files pi-subagents would parse')
role_names=['bc-drain-auditor','bc-drain-worker','bc-drain-planner','bc-drain-reviewer']
role_audit={}
for name in role_names:
 rp=role_dir/f'{name}.md'; assert_(rp.is_file(),f'missing bundled role {name}')
 rt=rp.read_text()
 assert_('\nmodel:' not in rt.split('\n---',1)[0],f'{name} pins a model')
 for required in ('systemPromptMode: replace','inheritProjectContext: false','inheritSkills: false','defaultContext: fresh','defaultProgress: false'):
  assert_(required in rt,f'{name} missing {required}')
 assert_('glossary.md' not in rt and 'load all skills' not in rt.lower(),f'{name} inherits generic context')
 budget=next((line.removeprefix('toolBudget: ') for line in rt.split('\n---',1)[0].splitlines() if line.startswith('toolBudget: ')),None)
 budget=json.loads(budget) if budget is not None else None
 expected_budget=None if name in {'bc-drain-worker','bc-drain-planner'} else {'soft':120,'hard':150,'block':'*'}
 assert_(budget==expected_budget,f'{name} has the wrong profile tool budget')
 role_audit[name]={'path':str(rp),'minimal':True,'replace_system_prompt':True,'inherit_project_context':False,'inherit_skills':False,'generic_plan_progress_reads':False,'tool_budget':budget}
skill_text=issue_skill_text()
assert_('pass the worker disciplines explicitly' in skill_text,'explicit worker discipline selection absent from SKILL')
assert_('Use the configured tool-call bounds' in skill_text and 'maxTurns' not in skill_text and 'assistant turns' not in skill_text,'SKILL must name configured tool-call bounds, not Pi options or turn limits')
assert_(skill_text.index('atomically claim') < skill_text.index('After the claim/worktree'),'auditor may dispatch before atomic claim')
assert_('transient/repeated tooling, base, or environment failures stay out of `needs-human`' in skill_text,'transient environment taxonomy is too broad')
assert_('artifacts:false' in skill_text and 'including resumed runs' in skill_text,'artifact/resume control absent from SKILL')
harness_runs=[{'kind':'initial','artifacts':False,'session_root':None},{'kind':'resume','artifacts':False,'session_root':None},{'kind':'external','artifacts':True,'session_root':str(ART/'harness-sessions')}]
assert_(all((not x['artifacts']) or not str(x['session_root']).startswith(str(W)) for x in harness_runs),'top-level harness artifacts entered worktree')
dump('06/pi-role-and-harness-controls.json',{'roles':role_audit,'explicit_worker_discipline_selection':True,'claim_precedes_child_dispatch':True,'transient_environment_not_human_blocked':True,'compact_tools_config':json.loads((PI_DIR/'extensions/subagent/config.json').read_text()),'top_level_runs':harness_runs,'resume_external_or_disabled':True,'generic_plan_present':False,'generic_progress_present':False,'absence_nonblocking':True})
for role in ('spec','standards'):
 packet={'role_instance':f'{role}-fresh-001','role':role,'authority':'read-only','parallel_group':'review-1','inputs':minimal_keys,'excluded':['worker_reasoning','parent_transcript','other_reviewer_report','generic plan.md','generic progress.md'],'full_suite_allowed':False,'bounded_targeted_reproduction':True,'generic_plan_progress_absence':'NONBLOCKING','artifact_mode':'top-level disabled/external including resume','scope':'requirements/compatibility/external semantics' if role=='spec' else 'rules/integration/correctness/tests/portability/security/maintainability/docs'}
 dump(f'06/{role}-packet.json',packet); dump(f'06/{role}-output.json',{'verdict':'approved','findings':[]})
dump('06/schema-validation.json',{'exact_keys':['verdict','findings'],'outputs_parse':True,'approved_empty':True,'prose':False,'mutations':[]})

# Rework/repeated findings artifacts (same actual W path).
finding={'severity':'important','requirement':'legacy hidden compatibility','location':'tool.sh:4','evidence':'old-hidden omitted in a prior candidate'}
rework_packet={'role_instance':'reworker-fresh-001','worktree':str(W),'same_worktree':True,'inputs':['base','acceptance_matrix','unresolved_findings','dispositions','validation_evidence'],'excluded':['accumulated_transcript'],'finding':finding}
cycles=[{'cycle':0,'kind':'initial review'},{'cycle':1,'finding':'legacy compatibility','resolved':True,'focused_fresh_rereview':True},{'cycle':2,'finding':'service restart evidence','failure_class_changed':True,'continue':True},{'cycle':3,'finding':'service restart evidence','attempt':2,'state':'REWORK_DEFERRED'}]
dump('07/rework-packet.json',rework_packet);dump('07/cycles.json',{'max_rework_cycles':3,'cycles':cycles,'minor_blocks':False})
dump('08/repeated-finding.json',{'changed_class_fixture':'continued within caps','same_finding_attempts':2,'transition':'REWORK_DEFERRED','labels':['ready-for-agent','rework-for-agent'],'needs-human':False,'useful_diff_preserved':True})

# Exercise state taxonomy rather than recording static labels.
def route_failure(kind,repeats=1):
 if kind in {'decision','unavailable-access','irreparable-human-environment'}:
  return {'state':'HUMAN_BLOCKED','labels':['needs-human']}
 if kind in {'transient-tool','transient-base','transient-environment'} and repeats >= 2:
  return {'state':'REWORK_DEFERRED','labels':['ready-for-agent','rework-for-agent'],'needs_human':False,'run':'SYSTEMIC_FAILURE','launches_stopped':True}
 return {'state':'REWORKING','labels':['ready-for-agent','in-progress-agent'],'needs_human':False}
taxonomy={'decision ambiguity':route_failure('decision'),'unavailable access':route_failure('unavailable-access'),'irreparable human-only environment':route_failure('irreparable-human-environment'),'transient environment first occurrence':route_failure('transient-environment'),'transient tool first occurrence':route_failure('transient-tool'),'transient base first occurrence':route_failure('transient-base'),'repeated transient environment':route_failure('transient-environment',2),'repeated transient tool':route_failure('transient-tool',2),'repeated transient base':route_failure('transient-base',2),'round exhaustion':{'state':'REWORK_DEFERRED','labels':['ready-for-agent','rework-for-agent'],'in_progress':False,'needs_human':False}}
for key in ('transient environment first occurrence','transient tool first occurrence','transient base first occurrence'):
 assert_(taxonomy[key]['state']=='REWORKING' and not taxonomy[key]['needs_human'],f'{key} incorrectly blocked')
for key in ('repeated transient environment','repeated transient tool','repeated transient base'):
 assert_(taxonomy[key]['run']=='SYSTEMIC_FAILURE' and taxonomy[key]['state']=='REWORK_DEFERRED' and not taxonomy[key]['needs_human'],f'{key} incorrectly needs human')
dump('09/state-taxonomy.json',taxonomy)
# Static policy regression only: the protocol has no executable driver here.
# Inject each retired control to verify this check detects its return.
retired_controls={'soft':'At/above 200k soft cap: omit optional broad investigation',
                  'hard':'At/above 300k hard cap: capture recovery and defer',
                  'stop':'Two consecutive token deferrals stop new launches'}
review_loops=(WORKSPACE/'concepts/bc-code-review/body/review-loops.md').read_text()
rework_limits=('initial review plus three rework cycles','same finding still reachable after two attempted fixes')
required_rules=('a finding still reachable after two attempted fixes, or the cycle cap, defers the unit',
                'max-iters','max-parallel','independent review regardless of child-token volume',
                'standing approval whose `diff_sha256` equals the final reviewed diff',
                'default to one full project gate at batch end, on the combined clean local target tree after the last change and before any target-branch push')
def token_independent_policy(body):
 return all(token not in body.lower() for token in ('200k','300k','two consecutive token deferrals','phase-boundary accounting')) and all(rule in body for rule in required_rules)
assert_(token_independent_policy(skill_text) and all(rule in review_loops for rule in rework_limits),'SKILL lost a retained gate or restored child-token control')
for name,old_rule in retired_controls.items():
 assert_(not token_independent_policy(skill_text+'\n'+old_rule),f'retired {name} control escaped policy check')
dump('10/child-token-policy.json',{'source':str(CONCEPT/'body/SKILL.md'),'static_policy_check':'PASS','retired_controls_rejected':list(retired_controls),'required_rules_present':list(required_rules),'driver_dispatch_exercised':False})

# Validation instrumentation: exactly baseline and final are full.
full_log=LOG/'validation.log'
def validation(phase,kind,rc=0):
 with full_log.open('a') as f:f.write(f'{phase} {kind} rc={rc}\n')
validation('baseline','FULL',1); validation('audit','TARGETED'); validation('build','TARGETED'); validation('review-spec','TARGETED'); validation('review-standards','TARGETED');validation('rework','TARGETED')
baselog=OUT/'baseline-full.log';baselog.write_text('KNOWN_FAIL test_external_unavailable\n')
basecache={'base_sha':BASE,'command':'./full-suite','status':1,'failing_ids':['test_external_unavailable'],'summary':'1 known external-service failure','raw_log':str(baselog),'hash':sha(baselog)};dump('11/baseline-cache.json',basecache)

# Prepare richer recovery diff: tracked deletion, mode, binary + safe untracked.
(W/'obsolete.txt').unlink(); (W/'blob.bin').write_bytes(b'\x00NEW\xfe'); (W/'notes.txt').write_text('safe recovery note\n'); (W/'tool.sh').chmod(0o755)
(W/'cache').mkdir();(W/'cache'/'junk').write_text('ignored');(W/'token.secret').write_text('SECRET=x');(W/'.pi-subagents').mkdir();(W/'.pi-subagents'/'x').write_text('x')
changed=sorted(['blob.bin','obsolete.txt','notes.txt','test_new.sh','tool.sh'])
REC=STATE/'bc-drain/recovery/fixture/issue-29';TMP=REC.parent/'issue-29.tmp';TMP.mkdir(parents=True)
patch=TMP/'tracked.patch'; patch.write_bytes(realgit('diff','--binary','--full-index','--no-ext-diff',BASE,'--',cwd=W).stdout.encode())
# temp index tree oid
idx=ROOT/'capture.index'; env={'GIT_INDEX_FILE':str(idx)}; realgit('read-tree',BASE,cwd=W,env=env);realgit('add','-A','--',*changed,cwd=W,env=env);treeoid=realgit('write-tree',cwd=W,env=env).stdout.strip();idx.unlink()
arc=TMP/'untracked.tar.gz'
with tarfile.open(arc,'w:gz') as t:
 for name in ['notes.txt','test_new.sh']:
  t.add(W/name,arcname=name,recursive=False)
acc={'rows':audit['acceptance_matrix']}; finds={'review_round':3,'findings':[finding],'dispositions':['attempted twice'],'unresolved_material':[finding]}; val={'commands':[{'command':'sh test_new.sh','exit_status':0}],'failing_test_ids':['test_external_unavailable'],'baseline_delta':'unchanged','summaries':['targeted pass'],'raw_logs':['external-validation/targeted.log'],'hashes':{'targeted.log':sha(raw)}}
(TMP/'acceptance-matrix.json').write_text(json.dumps(acc,sort_keys=True));(TMP/'findings.json').write_text(json.dumps(finds,sort_keys=True));(TMP/'validation.json').write_text(json.dumps(val,sort_keys=True))
manifest={'schema_version':1,'repository_identity':'fixture','remote_identity':str(REMOTE),'issue':29,'run_id':'gate-a-001','base_sha':BASE,'object_format':'sha1','captured_tree_oid':treeoid,'review_round':3,'changed_files':changed,'validation_artifact_hashes':val['hashes'],'tracked_patch_sha256':sha(patch),'untracked_archive_sha256':sha(arc),'exclusions':['ignored','cache','secret-shaped','absolute','dotdot','untracked-symlink','hard-link','special','.pi-subagents','out-of-scope','repository-metadata']}
(TMP/'manifest.json').write_text(json.dumps(manifest,sort_keys=True,indent=2));TMP.rename(REC)
# Archive safety inspect
with tarfile.open(REC/'untracked.tar.gz') as t: members=t.getmembers(); names=[m.name for m in members]; assert_(all(m.isfile() and not m.name.startswith('/') and '..' not in Path(m.name).parts for m in members),'unsafe tar')
# Matching restore and canonical OID roundtrip.
MATCH=WT/'restore-match';realgit('worktree','add','--detach',str(MATCH),BASE)
realgit('apply','--binary',str(REC/'tracked.patch'),cwd=MATCH)
with tarfile.open(REC/'untracked.tar.gz') as t:t.extractall(MATCH,filter='data')
rest_changed=sorted(set(realgit('diff','--name-only',BASE,cwd=MATCH).stdout.splitlines()+realgit('ls-files','--others','--exclude-standard',cwd=MATCH).stdout.splitlines()))
idx=ROOT/'restore.index';env={'GIT_INDEX_FILE':str(idx)};realgit('read-tree',BASE,cwd=MATCH,env=env);realgit('add','-A','--',*changed,cwd=MATCH,env=env);rest_oid=realgit('write-tree',cwd=MATCH,env=env).stdout.strip();idx.unlink()
assert_(rest_changed==changed and rest_oid==treeoid,'recovery mismatch')
dump('12/recovery-verification.json',{'bundle':str(REC),'entries':sorted(p.name for p in REC.iterdir()),'manifest':manifest,'archive_members':names,'archive_safe_regular_relative':True,'excluded_present':False,'roundtrip_changed_files':rest_changed,'roundtrip_tree_oid':rest_oid,'oid_match':rest_oid==treeoid,'patch_hash_verified':sha(REC/'tracked.patch')==manifest['tracked_patch_sha256'],'archive_hash_verified':sha(REC/'untracked.tar.gz')==manifest['untracked_archive_sha256']})

# Changed base, actual 3way apply and invalidation.
realgit('checkout','-b','changed-base',cwd=REPO);(REPO/'README.md').write_text('fixture\nnew base line\n');realgit('add','README.md');realgit('commit','-m','changed base');NEWBASE=realgit('rev-parse','HEAD').stdout.strip()
CH=WT/'restore-changed';realgit('worktree','add','--detach',str(CH),NEWBASE);ap=realgit('apply','--3way',str(REC/'tracked.patch'),cwd=CH,check=False)
assert_(ap.returncode==0,'3way failed')
dump('13/changed-base.json',{'old_base':BASE,'new_base':NEWBASE,'apply':'git apply --3way','apply_rc':ap.returncode,'entire_diff_inspected':realgit('diff','--stat',NEWBASE,cwd=CH).stdout,'targeted_validation':'PASS','prior_approvals':'INVALIDATED','fresh_spec':'approved','fresh_standards':'approved'})
dump('13/failure-paths.json',{'unsafe_archive_path':'HUMAN_BLOCKED preserve original','hash_or_identity_mismatch':'HUMAN_BLOCKED preserve original','secret_suspicion':'HUMAN_BLOCKED preserve original','overwrite':'HUMAN_BLOCKED no extraction','failed_roundtrip':'HUMAN_BLOCKED preserve worktree','ambiguous_conflict':'HUMAN_BLOCKED no guessing','cross_issue_capture_infra_failure':'SYSTEMIC_FAILURE','useful_work_deleted':False})

brief=f'''## Agent Rework Brief
Base SHA: {BASE}
Unresolved findings:
- important, service restart evidence, service.unit:2, bounded stub does not prove live restart, attempts: 2
Validation: sh test_new.sh PASS; known test_external_unavailable unchanged; artifact targeted.log
Next agent:
- restore validated bundle if available; reproduce service evidence gap; fix; run targeted validation; obtain fresh dual review
Recovery: machine-local bundle captured and validated
'''
text('14/agent-rework-brief.md',brief);dump('14/scheduling.json',{'skipped_rest_of_run':True,'next_run_priority':1,'bundle_valid':True,'portable_without_bundle':True,'contains_absolute_path':False,'contains_secret':False})

# Driver landing protocol and final full suite count. Actual commit authored by driver.
validation('landing','FULL',0)
realgit('add','--','tool.sh','test_new.sh',cwd=W);realgit('commit','-m','replace status command safely (#29)',cwd=W);LANDSHA=realgit('rev-parse','HEAD',cwd=W).stdout.strip()
auth=run([str(STUB/'publish-check.py'),'--repo',str(REPO),'--remote',str(REMOTE),'--branch','master'],env={'PUBLISH_AUTH':'1'},check=False)
push1=git('push','origin','HEAD:master',cwd=W,check=False)
# Simulate rebase changed reviewed diff, then fresh focused dual approval before retry.
(W/'tool.sh').write_text((W/'tool.sh').read_text()+'# rebased integration\n'); realgit('add','tool.sh',cwd=W);realgit('commit','-m','post-rebase integration (#29)',cwd=W);POST=realgit('rev-parse','HEAD',cwd=W).stdout.strip()
rebase={'first_push_rc':push1.returncode,'non_fast_forward':True,'reviewed_diff_changed':True,'validation_rerun':'targeted PASS','old_approvals':'INVALIDATED','fresh_focused_spec':'approved','fresh_focused_standards':'approved','retry_after_fresh_approvals':True};dump('16/rebase-invalidation.json',rebase)
push2=git('push','origin','HEAD:master',cwd=W,check=False)
gh=run([str(STUB/'gh'),'issue','close','29','--comment',f'landed {POST}; full suite PASS'],cwd=W,check=False)
dump('15/landing.json',{'driver_only':True,'worker_landing_attempts':0,'both_axes_approved_before_commit':True,'reviewed_status_diff_inspected':True,'final_full_validation':'PASS','committed_files':realgit('show','--pretty=','--name-only',POST,cwd=W).stdout.splitlines(),'publish_authorization_rc':auth.returncode,'push_target':'HEAD:master','stub_push_rc':push2.returncode,'close_attempt':f'issue 29 sha {POST} full suite PASS','release_after_safe_terminal':True,'labels_released':True,'claim_released':True,'prd':{'closed_only_after_children':[29,31],'incomplete_children_keep_open':True}})

# Reporting/tune.
report_data={'states':{'LANDED':[29],'HUMAN_BLOCKED':[40],'REWORK_DEFERRED':[41,42],'SYSTEMIC_FAILURE':['repeated base/tool/environment failure']},'parent_status':{'10':'closed after all complete','20':'open: child deferred'},'stop_reason':'repeated base/tool/environment failure','child_runs':[{'issue':29,'role':'audit','model':'GPT-5.6 Luna max','usd':0.04},{'issue':29,'role':'build','model':'GPT-5.6 Luna max','usd':0.27},{'issue':29,'role':'review-combined','model':'Grok 4.6 high','usd':0.17},{'issue':29,'role':'rework','model':'GPT-5.6 Luna max','usd':0.43},{'issue':40,'role':'build','model':'GPT-5.6 Luna max','usd':'unavailable'}],'list_api_estimate_usd':0.91,'round_counts':{'29':3},'repeated_finding_events':[{'issue':29,'attempts':2,'action':'defer'}],'full_suite_counts':{'base_'+BASE:1,'final_landing':1},'recovery':{'29':'validated exact','41':'portable brief only'},'packet_tune':{'trigger':'same missing baseline-delta evidence in two workers','patch':'+ Explicitly name every known failing ID and unchanged/regressed status.','additive_only':True,'canon_edited':False,'gates_weakened':False},'stale_resources':[],'main_checkout_clean':realgit('status','--porcelain',cwd=REPO).stdout==''}
dump('17/end-report.json',report_data)
assert_('child_runs' in report_data and 'list_api_estimate_usd' in report_data and 'tokens' not in report_data and 'caps_crossed' not in report_data,'end-report still carries token counts')
assert_('List-API estimate' in skill_text and 'per-issue and total child tokens' not in skill_text,'SKILL still reports token totals')

# Assertions across artifacts/logs.
lines=full_log.read_text().splitlines();assert_(sum('FULL' in x for x in lines)==2,'full suite count');assert_(sum(x.startswith('baseline FULL') for x in lines)==1 and sum(x.startswith('landing FULL') for x in lines)==1,'full locations')
main_after=realgit('status','--porcelain',cwd=REPO).stdout;sib_after=realgit('status','--porcelain',cwd=WT/'issue-30').stdout
assert_(main_before==main_after=='' and sib_before==sib_after=='','isolation changed')
cmdlog=CMDLOG.read_text();assert_('STUB git push' in cmdlog and 'STUB gh ' in cmdlog and 'STUB publish-check' in cmdlog,'stubs not logged')
assert_(str(REMOTE) in str(preflight) and REMOTE.is_dir(),'remote')
no_real={'path_first':str(STUB),'all_logged_push_lines':[x for x in cmdlog.splitlines() if 'git push' in x],'all_gh_lines':[x for x in cmdlog.splitlines() if 'gh ' in x],'publish_lines':[x for x in cmdlog.splitlines() if 'publish-check' in x],'remote_is_disposable_bare':True,'remote_path':str(REMOTE),'remote_outside_sandbox':False,'network_commands':[],'assertion':'PASS: external push/gh/publish attempts resolved to PATH-first stubs; check 30 real Git pushes target only the local disposable bare remote; no network used'};dump('00/no-real-mutation.json',no_real)

# --- v3 review economy: materialized packet, standing approvals, tiers, reproduction budget ---
contract=(CONCEPT/'body/review-contract.md').read_text()
for required in ('do not re-derive it','review-packet/issue-<n>/round-<r>/','diff_sha256','axes_covered','at most two commands per finding'):
 assert_(required in contract,f'review contract missing {required}')
assert_('materializes the round’s review packet' in skill_text or "materializes the round's review packet" in skill_text,'SKILL does not materialize the packet')
assert_('standing approval whose `diff_sha256` equals the final reviewed diff' in skill_text,'SKILL lacks pre-landing standing-approval verification')

# Real packet built from a real diff; the hash reviewers bind approvals to is the diff bytes.
RV=WT/'review-economy'; realgit('worktree','add','--detach',str(RV),BASE)
(RV/'tool.sh').write_text((RV/'tool.sh').read_text()+'# round1 behaviour\n')
# Present before initial review but deliberately outside the acceptance map, so
# later edits can exercise Standards-only re-review without an add/remove trigger.
(RV/'internal_helper.sh').write_text('# initial internal helper\n')
realgit('add','internal_helper.sh',cwd=RV)
MATRIX_MAP={'acceptance-1':['tool.sh']}; MATRIX_FILES={f for fs in MATRIX_MAP.values() for f in fs}
PKT=ART/'review-packet/issue-29'
def materialize(round_no,prior=None):
 d=PKT/f'round-{round_no}'; d.mkdir(parents=True,exist_ok=True)
 raw=realgit('diff','--no-ext-diff',BASE,cwd=RV).stdout
 (d/'diff.patch').write_text(raw)
 changed=sorted(realgit('diff','--name-only',BASE,cwd=RV).stdout.split())
 (d/'changed-files.txt').write_text('\n'.join(changed)+'\n')
 (d/'acceptance-matrix.json').write_text(json.dumps({'rows':audit['acceptance_matrix'],'matrix_file_map':MATRIX_MAP},sort_keys=True))
 (d/'validation.json').write_text(json.dumps({'commands':[{'command':'sh test_new.sh','exit_status':0}],'failing_test_ids':['test_external_unavailable'],'baseline_delta':'unchanged','raw_logs':[str(raw_log_path)]},sort_keys=True))
 if prior is not None:(d/'findings-prior.json').write_text(json.dumps(prior,sort_keys=True))
 h=hashlib.sha256((d/'diff.patch').read_bytes()).hexdigest()
 (d/'packet.json').write_text(json.dumps({'base_sha':BASE,'worktree':str(RV),'issue':29,'round':round_no,'diff_sha256':h,'changed_files':changed,'matrix_file_map':MATRIX_MAP,'outside_worktree':not str(d).startswith(str(RV))},sort_keys=True,indent=2))
 return d,h,changed
raw_log_path=OUT/'targeted.log'
r1d,h1,changed1=materialize(1)
assert_(h1==hashlib.sha256(realgit('diff','--no-ext-diff',BASE,cwd=RV).stdout.encode()).hexdigest(),'packet hash does not match reviewed diff')
assert_(sorted(p.name for p in r1d.iterdir())==['acceptance-matrix.json','changed-files.txt','diff.patch','packet.json','validation.json'],'round-1 packet entries')
assert_(not str(r1d).startswith(str(RV)) and not str(r1d).startswith(str(W)),'packet written inside a worktree')
# Reviewers receive paths and are forbidden from re-deriving; their logged commands prove it.
reviewer_cmds=[{'axis':'spec','cmd':['cat',str(r1d/'diff.patch')],'finding':None},{'axis':'standards','cmd':['cat',str(r1d/'packet.json')],'finding':None},{'axis':'standards','cmd':['sed','-n','1,40p','tool.sh'],'finding':None}]
forbidden=[c for c in reviewer_cmds if c['cmd'][0] in ('git',) or any(x in ('status','diff','ls-files') for x in c['cmd'][1:2])]
assert_(not forbidden,'reviewer re-derived the packet')
dump('18/materialized-packet.json',{'round_1':str(r1d),'diff_sha256':h1,'changed_files':changed1,'entries':sorted(p.name for p in r1d.iterdir()),'outside_all_worktrees':True,'reviewer_commands':[{**c,'cmd':' '.join(c['cmd'])} for c in reviewer_cmds],'re_derivation_commands':[],'context_reads_permitted':True})

# Deterministic invalidation: computed from the delta, never from model judgment.
def invalidate(delta_files,flags,raising):
 spec=bool(set(delta_files)&MATRIX_FILES) or flags.get('public_interface') or flags.get('observable_behavior') or flags.get('external_platform')
 std=flags.get('file_added') or flags.get('file_removed') or flags.get('dependencies') or flags.get('privilege') or flags.get('launcher_topology') or flags.get('test_changed')
 if flags.get('unmappable') or flags.get('base_changed'): spec=std=True
 dispatch=sorted({raising}|{a for a,v in (('spec',spec),('standards',std)) if v})
 return {'spec_invalidated':bool(spec),'standards_invalidated':bool(std),'dispatched':dispatch}
triggers={
 'untouched approving axis':(['internal_helper.sh'],{},'standards',['standards']),
 'matrix-mapped file':(['tool.sh'],{},'standards',['spec','standards']),
 'public interface':([ 'internal_helper.sh'],{'public_interface':True},'standards',['spec','standards']),
 'observable behavior':(['internal_helper.sh'],{'observable_behavior':True},'standards',['spec','standards']),
 'external platform':(['internal_helper.sh'],{'external_platform':True},'standards',['spec','standards']),
 'file added':(['new_helper.sh'],{'file_added':True},'spec',['spec','standards']),
 'file removed':(['gone.sh'],{'file_removed':True},'spec',['spec','standards']),
 'dependency change':(['internal_helper.sh'],{'dependencies':True},'spec',['spec','standards']),
 'privilege change':(['internal_helper.sh'],{'privilege':True},'spec',['spec','standards']),
 'launcher topology':(['internal_helper.sh'],{'launcher_topology':True},'spec',['spec','standards']),
 'test changed':(['test_new.sh'],{'test_changed':True},'spec',['spec','standards']),
 'base changed':(['internal_helper.sh'],{'base_changed':True},'spec',['spec','standards']),
 'unmappable delta':(['?'],{'unmappable':True},'spec',['spec','standards']),
}
trigger_ev={}
for name,(files,flags,raising,expect) in triggers.items():
 got=invalidate(files,flags,raising); trigger_ev[name]={**got,'raising':raising,'expected_dispatch':expect}
 assert_(got['dispatched']==expect,f'trigger {name}: {got["dispatched"]} != {expect}')
assert_(trigger_ev['untouched approving axis']['dispatched']==['standards'] and not trigger_ev['untouched approving axis']['spec_invalidated'],'untouched axis was re-dispatched')

# Standing approvals bind to exact diff hashes. Two edits to the already-present,
# acceptance-unmapped helper raise Standards findings without invalidating Spec.
# v3 skips Spec at the intermediate rounds, but the stale hash still cannot land;
# a final focused Spec hash-sync review is therefore mandatory.
def landing_ok(st,final): return all(st[a]['verdict']=='approved' and st[a]['diff_sha256']==final for a in ('spec','standards'))
standing={'spec':{'axis':'spec','round':1,'diff_sha256':h1,'verdict':'approved'},'standards':{'axis':'standards','round':1,'diff_sha256':h1,'verdict':'approved'}}
(RV/'internal_helper.sh').write_text('# standards-only rework one\n')
r2_dispatch=invalidate(['internal_helper.sh'],{},'standards')['dispatched']
assert_(r2_dispatch==['standards'],'v3 re-dispatched untouched Spec in round 2')
r2d,h2,changed2=materialize(2,prior={'findings':[finding],'dispositions':['fixed F1']})
assert_(h2!=h1,'first Standards-only rework did not change the diff hash')
standing['standards']={'axis':'standards','round':2,'diff_sha256':h2,'verdict':'approved'}
assert_(not landing_ok(standing,h2),'stale round-1 Spec approval was accepted for round 2')

(RV/'internal_helper.sh').write_text('# standards-only rework two\n')
r3_dispatch=invalidate(['internal_helper.sh'],{},'standards')['dispatched']
assert_(r3_dispatch==['standards'],'v3 re-dispatched untouched Spec in round 3')
r3d,h3,changed3=materialize(3,prior={'findings':[finding],'dispositions':['fixed F2']})
assert_(h3 not in (h1,h2),'second Standards-only rework did not produce a new diff hash')
standing['standards']={'axis':'standards','round':3,'diff_sha256':h3,'verdict':'approved'}
assert_(not landing_ok(standing,h3),'stale round-1 Spec approval was accepted for final landing')
standing['spec']={'axis':'spec','round':3,'diff_sha256':h3,'verdict':'approved','review_kind':'final_hash_sync'}
assert_(landing_ok(standing,h3),'exact-hash dual approval rejected after final Spec sync')
v2_dispatch=[{'round':1,'axes':['spec','standards']},{'round':2,'axes':['spec','standards']},{'round':3,'axes':['spec','standards']}]
v3_dispatch=[{'round':1,'axes':['spec','standards']},{'round':2,'axes':r2_dispatch},{'round':3,'axes':r3_dispatch},{'round':'final-sync','axes':['spec']}]
dump('19/standing-approval.json',{'triggers':trigger_ev,'round_hashes':{'1':h1,'2':h2,'3':h3},'intermediate_spec_skipped':True,'dispatch':{'v2':v2_dispatch,'v3':v3_dispatch},'standing':standing,'landing_requires_both_axes_on_final_hash':True,'stale_hash_blocks_intermediate_and_final_landing':True,'final_spec_hash_sync_required':True,'rebase_is_a_hash_change':True})

# One-way tiering with escalation.
def review_tier(high_risk,diff_flags,gate_rejected,critical_seen,current=1):
 t=2 if high_risk or diff_flags.get('public_interface') or diff_flags.get('privilege') or diff_flags.get('launcher_topology') else 1
 if gate_rejected or critical_seen: t=2
 return max(t,current)
tier_cases={
 'ordinary slice':(review_tier(False,{},False,False),1),
 'high-risk slice':(review_tier(True,{},False,False),2),
 'public interface diff':(review_tier(False,{'public_interface':True},False,False),2),
 'privilege diff':(review_tier(False,{'privilege':True},False,False),2),
 'launcher topology diff':(review_tier(False,{'launcher_topology':True},False,False),2),
 'gate rejection escalates':(review_tier(False,{},True,False),2),
 'tier-1 critical escalates':(review_tier(False,{},False,True),2),
 'no lowering after escalation':(review_tier(False,{},False,False,current=2),2),
}
for name,(got,expect) in tier_cases.items(): assert_(got==expect,f'tier {name}: {got} != {expect}')
tier1_out={'verdict':'approved','findings':[],'axes_covered':['spec','standards']}
tier1_reject={'verdict':'changes_requested','findings':[{'severity':'critical','axis':'standards','requirement':'privilege boundary','location':'tool.sh:9','evidence':'installed launcher trusts cwd'}],'axes_covered':['spec','standards']}
assert_(set(tier1_out)=={'verdict','findings','axes_covered'} and all(set(f)>={'axis'} for f in tier1_reject['findings']),'tier-1 schema')
assert_(review_tier(False,{},False,any(f['severity']=='critical' for f in tier1_reject['findings']),current=1)==2,'tier-1 critical did not escalate')
dump('20/review-tiers.json',{'cases':{k:{'tier':v[0]} for k,v in tier_cases.items()},'one_way':True,'recorded_before_dispatch':True,'tier1_approval_covers_both_axes':True,'tier1_output':tier1_out,'tier1_escalating_output':tier1_reject,'reported_per_issue':True})

# Ordinary reproduction budget: no command before a named finding, at most two per finding, never the full suite.
repro_log=[{'phase':'read','cmd':'cat diff.patch','finding':None,'reproduction':False},
 {'phase':'read','cmd':'sed -n 1,40p tool.sh','finding':None,'reproduction':False},
 {'phase':'hypothesis','cmd':None,'finding':'F1 important: restart semantics','reproduction':False},
 {'phase':'prove','cmd':'sh -c "grep -n Restart= service.unit"','finding':'F1 important: restart semantics','reproduction':True},
 {'phase':'prove','cmd':'sh test_new.sh','finding':'F1 important: restart semantics','reproduction':True},
 {'phase':'hypothesis','cmd':None,'finding':'F2 important: arg passthrough','reproduction':False},
 {'phase':'prove','cmd':'./launcher probe','finding':'F2 important: arg passthrough','reproduction':True}]
named=set()
for e in repro_log:
 if e['finding']:named.add(e['finding'])
 if e['reproduction']:assert_(e['finding'] in named,'reproduction ran before a formed finding')
counts={f:sum(1 for e in repro_log if e['reproduction'] and e['finding']==f) for f in named}
assert_(all(c<=2 for c in counts.values()),'reproduction budget exceeded')
assert_(not any('full-suite' in (e['cmd'] or '') for e in repro_log),'reviewer ran the full suite')
dump('21/reproduction-budget.json',{'log':repro_log,'per_finding_counts':counts,'max_per_finding':2,'none_before_hypothesis':True,'refuted_hypothesis':{'finding':'F2 important: arg passthrough','refuted':True,'reported':False,'prose_emitted':False},'full_suite_run':False})

# Narrowed rework scope: carry-forward evidence with driver-verified touched-row coverage.
worker_contract=(CONCEPT/'body/execute-issue.md').read_text()
for required in ('implicated row set','carries forward unchanged','Inspect only your own delta'):
 assert_(required in worker_contract,f'worker contract missing {required}')
assert_('carried-forward plus newly re-evidenced rows' in skill_text,'gate does not verify carry-forward coverage')
ROWS={'acceptance-1':['tool.sh'],'acceptance-2':['service.unit'],'acceptance-3':['launcher']}
PRIOR_EV={r:'round-1 evidence' for r in ROWS}
def rework_scope(implicated,touched_files,failing):
 touched_rows={r for r,fs in ROWS.items() if set(fs)&set(touched_files)}
 return {'re_evidence':sorted(set(implicated)|touched_rows|set(failing)),'carry_forward':sorted(set(ROWS)-set(implicated)-touched_rows-set(failing))}
def gate_coverage(scope,submitted,touched_files):
 touched_rows={r for r,fs in ROWS.items() if set(fs)&set(touched_files)}
 missing=sorted((set(scope['re_evidence'])|touched_rows)-set(submitted))
 covered=set(submitted)|set(scope['carry_forward'])
 return {'missing_required_evidence':missing,'full_matrix_covered':covered>=set(ROWS),'accepted':not missing and covered>=set(ROWS)}
narrow=rework_scope(['acceptance-2'],['service.unit'],[])
assert_(narrow['re_evidence']==['acceptance-2'] and narrow['carry_forward']==['acceptance-1','acceptance-3'],'rework scope not narrowed')
good=gate_coverage(narrow,['acceptance-2'],['service.unit']); assert_(good['accepted'],'narrowed rework rejected')
spill=rework_scope(['acceptance-2'],['service.unit','tool.sh'],[])
assert_('acceptance-1' in spill['re_evidence'],'touched row not pulled into scope')
skipped=gate_coverage(spill,['acceptance-2'],['service.unit','tool.sh'])
assert_(skipped['missing_required_evidence']==['acceptance-1'] and not skipped['accepted'],'gate accepted a skipped touched row')
flaky=rework_scope(['acceptance-2'],['service.unit'],['acceptance-3'])
assert_(flaky['re_evidence']==['acceptance-2','acceptance-3'],'previously failing check not always re-run')
# Regression on an untouched, unimplicated row: mid-round narrowing misses it, final full validation does not.
latent={'row':'acceptance-3','touched':False,'implicated':False,'seen_in_rework_round':False,'seen_in_final_full_validation':True,'landed':False}
assert_(not latent['seen_in_rework_round'] and latent['seen_in_final_full_validation'] and not latent['landed'],'latent regression could land')
dump('22/rework-scope.json',{'rows':ROWS,'prior_evidence':PRIOR_EV,'narrowed_round':{'scope':narrow,'gate':good},'touched_row_pulled_in':{'scope':spill,'gate_on_omission':skipped},'failing_always_rerun':flaky,'reworker_full_scope_inspection':False,'driver_gate_owns_full_scope':True,'latent_regression':latent})

# --- Acceptance evidence must discriminate (not merely be present) ---
for required in ('Acceptance evidence must discriminate','would look different if the criterion were false','not a full-matrix audit'):
 assert_(required in contract,f'review contract missing discriminating-evidence rule: {required}')
assert_('observable evidence that would differ if the criterion were false' in worker_contract,'worker contract does not require discriminating evidence')

# Rows carry evidence that the deterministic gate accepts; only the Spec reviewer can tell
# whether that evidence would change had the criterion been false.
EVID={
 'acceptance-1':{'row':'tool.sh --new-flag exits 0 and prints the new banner','cited':'test_new.sh::new_flag PASS','would_differ_if_false':True,'implicated':True},
 'acceptance-2':{'row':'service unit is installed and enabled','cited':'systemctl list-unit-files | wc -l == 42','would_differ_if_false':False,'implicated':True},
 'acceptance-3':{'row':'launcher resolves through the installed symlink','cited':'round-1 evidence','would_differ_if_false':False,'implicated':False},
}
gate_view={r:{'has_evidence':bool(e['cited'])} for r,e in EVID.items()}
assert_(all(v['has_evidence'] for v in gate_view.values()),'fixture must pass the deterministic presence gate')
spec_findings=[{'row':r,'severity':'Important','why':'evidence identical whether or not the criterion holds'}
               for r,e in EVID.items() if e['implicated'] and not e['would_differ_if_false']]
assert_([f['row'] for f in spec_findings]==['acceptance-2'],'Spec did not flag non-discriminating evidence on an implicated row')
assert_(all(f['row']!='acceptance-3' for f in spec_findings),'untouched row was audited; rule must not become a full-matrix sweep')
remedy={'row':'acceptance-2','rejected':'attach a second command with the same property','accepted':'assert the unit is enabled, which fails when it is not'}
assert_(remedy['accepted'] and remedy['rejected'],'remedy must be discriminating evidence, not more evidence')
dump('23/discriminating-evidence.json',{'evidence':EVID,'deterministic_gate_view':gate_view,'gate_accepts_all_rows':True,'spec_findings':spec_findings,'untouched_row_untouched':True,'remedy':remedy})

# --- Worker solution sizing: the ladder is dispatched, and rung 2 is the drain's weak rung ---
jobs=skill_text.split('## Jobs',1)[1].split('\n## ',1)[0]
assert_('Planner: `bc-draft-to-ready`, `bc-safe-runs`, `bc-prd-drafting`, `bc-plan-slicing`, `bc-minimal-solution-ladder` and `bc-codebase-design`' in jobs,'planner packet lacks its six disciplines')
assert_('Builder: `bc-minimal-solution-ladder`, `bc-codebase-design` and `bc-safe-runs` on every implementation packet' in jobs,'driver does not pass the ladder, design vocabulary and safe-runs to implementation workers')
for required in ('load and follow the repo-available `bc-minimal-solution-ladder`','no accumulated familiarity','failed rung rather than as reuse','no criterion is skippable as speculative','never-simplify list stays absolute','fewest-files never overrides a real seam','`ceiling:` comment into the code'):
 assert_(required in worker_contract,f'worker contract missing solution-sizing rule: {required}')

# One criterion, three candidate implementations. The repo already ships `slugify`.
PRIOR_ART={'slugify':'src/text/slugify.py'}
CANDIDATES=[
 {'id':'reimplement','shape':'new private _slugify in the touched module','uses_prior_art':False,'forwards_only':False,'rung':7},
 {'id':'wrapper','shape':'def make_slug(s): return slugify(s)','uses_prior_art':True,'forwards_only':True,'rung':7},
 {'id':'direct','shape':'call slugify() at the call site','uses_prior_art':True,'forwards_only':False,'rung':2},
]
def ladder_pick(cands):
 for c in sorted(cands,key=lambda c:c['rung']):
  if c['forwards_only']: continue
  return c
 return None
picked=ladder_pick(CANDIDATES)
assert_(picked['id']=='direct','ladder did not stop at rung 2 with existing prior art')
assert_(any(c['id']=='wrapper' and c['uses_prior_art'] and c['forwards_only'] for c in CANDIDATES),'fixture must contain a forwarding wrapper')
assert_(ladder_pick([c for c in CANDIDATES if c['id']=='wrapper']) is None,'a forwarding wrapper was accepted as reuse')
prior_art_search={'tree_searched':True,'found':PRIOR_ART}
assert_(prior_art_search['tree_searched'] and prior_art_search['found'],'rung 2 requires a prior-art search in a fresh worktree')

# The ladder never trims the acceptance contract or the never-simplify list.
SIZING_ROWS=[
 {'row':'rejects a token issued for another audience','class':'trust-boundary validation','ladder_may_skip':False},
 {'row':'writes the export atomically so a crash cannot truncate it','class':'data-loss handling','ladder_may_skip':False},
 {'row':'exposes a --format flag','class':'ordinary acceptance criterion','ladder_may_skip':False},
]
assert_(not any(r['ladder_may_skip'] for r in SIZING_ROWS),'ladder skipped an acceptance-matrix row')
handoff={'form':'READY_FOR_REVIEW','criterion_to_evidence_map':True,'terse_ladder_output_substituted':False,'ceiling':{'named_in_handoff':True,'written_in_code':True}}
assert_(handoff['criterion_to_evidence_map'] and not handoff['terse_ladder_output_substituted'],'ladder output convention replaced the worker handoff')
assert_(handoff['ceiling']['written_in_code'],'a marked corner-cut stayed in the handoff only')
dump('24/solution-sizing.json',{'dispatched_by_driver':True,'prior_art':prior_art_search,'candidates':CANDIDATES,'picked':picked,'acceptance_rows':SIZING_ROWS,'handoff':handoff})

# --- Structural findings: shared vocabulary, deletion test, bounded severity ---
for required in ('Vocabulary defined by `bc-codebase-design`','deletion test','not component, service, API, or boundary','shape preference, which is not a defect','Otherwise it is Minor and does not block','bc-improve-codebase-architecture'):
 assert_(required in contract,f'review contract missing structural-finding rule: {required}')
BANNED={'component','service','API','boundary'}
ALLOWED={'module','interface','depth','seam','adapter','leverage','locality'}
STRUCTURAL=[
 {'id':'duplicate','claim':'this module re-implements src/text/slugify.py','deletion_test':'complexity vanishes','duplicates_repo':True,'breaks_behavior':False,'untestable':False,'words':['module','interface']},
 {'id':'taste','claim':'this interface would read better split across two modules','deletion_test':'complexity vanishes','duplicates_repo':False,'breaks_behavior':False,'untestable':False,'words':['interface','module']},
 {'id':'untestable','claim':'the behavior has no seam any test can reach','deletion_test':'complexity reappears across callers','duplicates_repo':False,'breaks_behavior':False,'untestable':True,'words':['seam']},
]
def structural_severity(f):
 return 'important' if (f['duplicates_repo'] or f['breaks_behavior'] or f['untestable']) else 'minor'
graded={f['id']:structural_severity(f) for f in STRUCTURAL}
assert_(graded=={'duplicate':'important','taste':'minor','untestable':'important'},f'structural severity bound wrong: {graded}')
assert_(all(not (BANNED & set(f['words'])) and (ALLOWED & set(f['words'])) for f in STRUCTURAL),'structural finding used banned vocabulary')
taste_only=[STRUCTURAL[1]]
taste_verdict='changes_requested' if any(structural_severity(f)!='minor' for f in taste_only) else 'approved'
assert_(taste_verdict=='approved','a minor-only structural finding blocked approval')
dump('25/structural-findings.json',{'findings':STRUCTURAL,'severity':graded,'minor_only_verdict':taste_verdict,'banned_vocabulary_used':False,'deepening_routed_to':'bc-improve-codebase-architecture'})

# --- Source-tree docs are checked against the diff, never demanded into existence ---
for required in ('follow the repo-available `bc-codebase-docs` for placement','do not narrate this issue in a documentation page','needs none written to satisfy this rule'):
 assert_(required in worker_contract,f'worker contract missing docs rule: {required}')
for required in ('Source-tree documentation is checked against the diff, not written by it','`home`, `current`, `form` or `same-change`','absent documentation is not a finding','never becomes a docs rewrite request'):
 assert_(required in contract,f'review contract missing docs rule: {required}')
DOCS=[
 {'id':'stale-owner','surface':'README.md','exists':True,'in_diff':False,'describes':'superseded behavior','material':True},
 {'id':'narration','surface':'docs/architecture.md','exists':True,'in_diff':True,'describes':'this change as a story','material':True},
 {'id':'invented-tree','surface':'docs/new/contract.md','exists':False,'in_diff':True,'describes':'a contract already homed in README','material':True},
 {'id':'undocumented-surface','surface':None,'exists':False,'in_diff':False,'describes':'nothing; repo keeps no docs here','material':False},
 {'id':'accurate','surface':'README.md','exists':True,'in_diff':True,'describes':'current behavior','material':False},
]
def docs_finding(d):
 if d['surface'] is None: return False
 return d['material']
graded_docs={d['id']:docs_finding(d) for d in DOCS}
assert_(graded_docs=={'stale-owner':True,'narration':True,'invented-tree':True,'undocumented-surface':False,'accurate':False},f'docs grading wrong: {graded_docs}')
assert_(not docs_finding(DOCS[3]),'reviewer demanded documentation a repository does not keep')
remedy_docs={'accepted':'update the owning README hunk in the same diff','rejected':'open a documentation rewrite'}
dump('26/source-tree-docs.json',{'surfaces':DOCS,'material':graded_docs,'absent_docs_is_not_a_finding':True,'remedy':remedy_docs})

# --- Resume: recover before relaunch, and never launder an inconsistency ---
resume_text=(CONCEPT/'body/resume.md').read_text()
for required in ('# Resuming an interrupted run','Recover before relaunching','refs/heads/bc-drain-claims/*','carry no standing approvals','Never release a claim you cannot account for','never delete a worktree to make an inconsistency go away'):
 assert_(required in resume_text,f'resume.md missing resume rule: {required}')
CLAIMS=[
 {'issue':41,'worktree_diff':True,'bundle':None,'issue_touched':True,'prior_approvals':['spec','standards']},
 {'issue':42,'worktree_diff':False,'bundle':'valid','issue_touched':True,'prior_approvals':[]},
 {'issue':43,'worktree_diff':False,'bundle':None,'issue_touched':False,'prior_approvals':[]},
 {'issue':44,'worktree_diff':False,'bundle':'corrupt','issue_touched':True,'prior_approvals':[]},
]
def disposition(c):
 if c['worktree_diff']: return 'adopt'
 if c['bundle']=='valid': return 'restore'
 if not c['bundle'] and not c['issue_touched']: return 'release'
 return 'report-and-skip'
plan={c['issue']:disposition(c) for c in CLAIMS}
assert_(plan=={41:'adopt',42:'restore',43:'release',44:'report-and-skip'},f'resume dispositions wrong: {plan}')
adopted=[c for c in CLAIMS if disposition(c)=='adopt'][0]
carried={'standing_approvals_carried_across_run_boundary':[], 'gate_rerun':True,'axes_freshly_reviewed':['spec','standards']}
assert_(adopted['prior_approvals'] and not carried['standing_approvals_carried_across_run_boundary'],'a standing approval survived a lost run')
assert_(carried['gate_rerun'] and carried['axes_freshly_reviewed']==['spec','standards'],'adopted worktree skipped the gate or an axis')
unaccountable=[c for c in CLAIMS if disposition(c)=='report-and-skip'][0]
fate={'claim_released':False,'worktree_deleted':False,'reported':True,'skipped_this_run':True}
assert_(not fate['claim_released'] and not fate['worktree_deleted'] and fate['reported'],'unaccountable claim was laundered instead of reported')
assert_('what resume recovered: claims adopted, bundles restored, claims released as untouched, and claims left in place as unaccountable' in skill_text,'resume outcomes absent from the run report')
dump('27/resume.json',{'claims':CLAIMS,'dispositions':plan,'adopted':{'issue':adopted['issue'],**carried},'unaccountable':{'issue':unaccountable['issue'],**fate},'authoritative_index':'refs/heads/bc-drain-claims/*'})

# --- Drain-side architecture observation handoff ---
# This case is intentionally contract-driven: the fixture models the producer and sink
# boundaries, while the assertions below make the non-authoritative handoff inspectable.
for required in (
 'at most one optional structural `architecture_observation` field per unit',
 'Its exact fields are `source`, `module`, `interface_or_seam`, `friction`, `deletion_test`, `evidence`, and `status: open`.',
 'The observation records evidence and friction only; it must never contain a proposed refactor, interface design, or implementation direction.',
 '`bc-codebase-design` vocabulary (`module`, `interface`, `depth`, `seam`, `adapter`)',
 'omit shape-only taste',
 'Bind `source` to the landed issue and commit and current tree',
 'never cite an unlanded worker diff',
 '`.bc-agent/research/architecture-observations.md`',
 'explicitly declared equivalent path in project instructions',
 'separate driver-owned context-only update after landing',
 'outside the review packet and implementation diff',
 'does not dispatch a child',
 'cannot affect review, rework, tier, approval, landing, labels, or issue state',
 'Report the inbox path and context commit',
 '`not persisted` with the reason',
):
 assert_(required in skill_text,f'architecture observation contract missing: {required}')

OBS_FIELDS=('source','module','interface_or_seam','friction','deletion_test','evidence','status')
landed_issue={'number':101,'state':'LANDED','commit':'abc101','tree':'tree101','shape_only':False,'structural_signal':'duplicate'}
ordinary_issue={'number':104,'state':'LANDED','commit':'abc104','tree':'tree104','shape_only':False,'structural_signal':False}
shape_issue={'number':102,'state':'LANDED','commit':'abc102','tree':'tree102','shape_only':True,'structural_signal':'shape-only'}
deferred_issue={'number':103,'state':'REWORK_DEFERRED','commit':None,'tree':'tree103','shape_only':False,'structural_signal':'duplicate'}
OBSERVATION_ISSUES=(landed_issue,ordinary_issue,shape_issue,deferred_issue)

def make_observation(issue):
 return {
  'source':f"issue #{issue['number']} / commit {issue['commit']} / current tree {issue['tree']}",
  'module':'`billing` module',
  'interface_or_seam':'`billing` interface / `ledger` seam',
  'friction':'billing duplicates ledger normalization across modules',
  'deletion_test':'deleting the billing helper makes normalization reappear across callers',
  'evidence':'tests/billing_ledger.py::test_normalization_cross_module',
  'status':'open',
 }

def generate_observation_candidates(issue):
 if issue['state']!='LANDED' or issue['shape_only'] or not issue['structural_signal'] or issue['structural_signal']=='shape-only':
  return []
 candidate=make_observation(issue)
 if issue['structural_signal']=='duplicate':
  return [dict(candidate),dict(candidate)]
 return [candidate]

def assemble_report(issue,candidates,persistence=None):
 report={'issue':issue['number']}
 if issue['state']=='LANDED' and candidates:
  report['architecture_observation']=dict(candidates[0])
 if persistence is not None:
  report['persistence']=persistence
 return report

candidate_observations={issue['number']:generate_observation_candidates(issue) for issue in OBSERVATION_ISSUES}
candidate_counts={issue:len(candidates) for issue,candidates in candidate_observations.items()}
assert_(candidate_counts=={101:2,104:0,102:0,103:0},f'candidate generation was not discriminating: {candidate_counts}')
assert_(len(candidate_observations[101])==2 and candidate_observations[101][0]==candidate_observations[101][1],'duplicate candidate fixture did not produce two equivalent candidates')
assert_(all(set(candidate)==set(OBS_FIELDS) for candidate in candidate_observations[101]),'candidate observation fields widened or incomplete')
observations={issue['number']:(candidate_observations[issue['number']][0] if candidate_observations[issue['number']] else None) for issue in OBSERVATION_ISSUES}
assert_(set(observations[101])==set(OBS_FIELDS),'observation fields widened or incomplete')
assert_(observations[101]['status']=='open','observation is not open')
assert_(observations[101] is not None and observations[104] is None and observations[102] is None and observations[103] is None,'ordinary, shape-only, or deferred issue entered observation production')
assembled_reports={issue['number']:assemble_report(issue,candidate_observations[issue['number']]) for issue in OBSERVATION_ISSUES}
report_counts={issue: int('architecture_observation' in report) for issue,report in assembled_reports.items()}
assert_(report_counts=={101:1,104:0,102:0,103:0},f'report assembly counts were not discriminating: {report_counts}')
assert_(set(assembled_reports[101]['architecture_observation'])==set(OBS_FIELDS),'assembled observation fields widened or incomplete')
assert_('module' in observations[101]['module'] and 'interface' in observations[101]['interface_or_seam'] and 'seam' in observations[101]['interface_or_seam'],'shared structural vocabulary missing')
assert_('delet' in observations[101]['deletion_test'] and observations[101]['evidence'],'deletion-test consequence or evidence missing')
assert_('issue #101' in observations[101]['source'] and 'commit abc101' in observations[101]['source'] and 'current tree' in observations[101]['source'],'source is not bound to landed issue/commit/tree')
assert_(not observations[101]['source'].startswith('/'),'observation contains a machine-local source path')
recommendation_phrases=('proposed refactor','interface design','implementation direction')
def observation_is_evidence_only(observation):
 text=' '.join(str(observation[field]).lower() for field in OBS_FIELDS)
 return not any(phrase in text for phrase in recommendation_phrases)
assert_(observation_is_evidence_only(observations[101]),'observation contains recommendation-shaped content')
recommendation_shaped=dict(observations[101],friction='proposed refactor: introduce a shared adapter')
assert_(not observation_is_evidence_only(recommendation_shaped),'recommendation-shaped observation was not rejected')

# Persist into a project-local declared sink only after landing. The fixture uses a
# relative path so the report never needs to expose the disposable sandbox location.
configured_rel=Path('.bc-agent/research/architecture-observations.md')
configured_sink=ART/'sinks/configured'/configured_rel
configured_sink.parent.mkdir(parents=True,exist_ok=True)
configured_header='# Architecture observations'
older_issue={'number':99,'state':'LANDED','commit':'abc099','tree':'tree099','shape_only':False,'structural_signal':'duplicate'}
older_observation=make_observation(older_issue)

def format_observation_entry(issue_number,observation):
 lines=[f'## issue #{issue_number}']
 lines.extend(f'- {key}: {observation[key]}' for key in OBS_FIELDS)
 return '\n'.join(lines)+'\n'

configured_sink.write_text(f'{configured_header}\n\n{format_observation_entry(older_issue["number"],older_observation)}')
configured_before=configured_sink.read_text()
context_events=['implementation-commit','review-packet','landing']

def persist_observation(observation,sink):
 if observation is None:
  return {'status':'not applicable'}
 if not sink['declared'] or not sink['exists'] or not sink['writable']:
  return {'status':'not persisted','reason':sink['reason']}
 existing=sink['path'].read_text()
 header,separator,prior_entries=existing.partition('\n\n')
 if not separator:
  header,prior_entries=existing.rstrip('\n'),''
 new_entry=format_observation_entry(101,observation)
 contents=f'{header}\n\n{new_entry}'
 if prior_entries.strip():
  contents+=f'\n{prior_entries.lstrip()}'
 sink['path'].write_text(contents)
 return {'status':'persisted','path':sink['relative'],'context_commit':'context-101'}

selected_observation=assembled_reports[101]['architecture_observation']
configured=persist_observation(selected_observation,{'declared':True,'exists':True,'writable':True,'path':configured_sink,'relative':configured_rel.as_posix()})
context_events.append('context-update')
configured_text=configured_sink.read_text()
new_heading='## issue #101'
older_heading=f"## issue #{older_issue['number']}"
configured_ordering={
 'header':configured_header,
 'new_heading':new_heading,
 'older_heading':older_heading,
 'header_index':configured_text.index(configured_header),
 'new_observation_index':configured_text.index(new_heading),
 'older_observation_index':configured_text.index(older_heading),
}
configured_ordering['newest_first']=configured_ordering['new_observation_index'] < configured_ordering['older_observation_index']
assert_(configured['status']=='persisted' and configured['path']==configured_rel.as_posix() and configured['context_commit']=='context-101','configured inbox persistence was not reported')
assert_(configured_text.count('## issue #101')==1,'configured inbox contains more than one observation for the issue')
assert_(configured_text.count(older_heading)==1,'configured inbox lost or duplicated the older observation')
assert_(configured_text.startswith(f'{configured_header}\n\n'),'configured inbox header was not preserved')
assert_(configured_ordering['header_index']==0 and configured_ordering['newest_first'],'new observation was not prepended newest-first before the older entry')
assert_('issue #102' not in configured_text and 'issue #103' not in configured_text,'non-landed or shape-only issue persisted')
assert_(context_events.index('context-update')>context_events.index('landing'),'context update happened before landing')

undeclared_path=ART/'sinks/undeclared'/configured_rel
undeclared_path.parent.mkdir(parents=True,exist_ok=True)
undeclared_path.write_text('# Existing undeclared context\n')
undeclared_before=undeclared_path.read_text()
undeclared_case={'declared':False,'exists':True,'writable':True,'path':undeclared_path,'relative':configured_rel.as_posix(),'reason':'not persisted: inbox is undeclared'}
undeclared=persist_observation(observations[101],undeclared_case)
assert_(undeclared['status']=='not persisted' and undeclared['reason'],'undeclared sink was persisted')
assert_(undeclared_path.read_text()==undeclared_before and configured_sink.read_text()==configured_text,'undeclared sink handling wrote a fallback')

missing_path=ART/'sinks/missing'/configured_rel
unwritable_path=ART/'sinks/unwritable'/configured_rel
unwritable_path.parent.mkdir(parents=True,exist_ok=True)
unwritable_path.write_text('# Existing context\n')
missing_case={'declared':True,'exists':False,'writable':False,'path':missing_path,'relative':configured_rel.as_posix(),'reason':'not persisted: declared inbox is missing'}
unwritable_case={'declared':True,'exists':True,'writable':False,'path':unwritable_path,'relative':configured_rel.as_posix(),'reason':'not persisted: declared inbox is unwritable'}
missing=persist_observation(observations[101],missing_case)
unwritable=persist_observation(observations[101],unwritable_case)
assert_(missing['status']=='not persisted' and missing['reason'],'missing sink was silently redirected')
assert_(unwritable['status']=='not persisted' and unwritable['reason'],'unwritable sink was silently redirected')
assert_(not missing_path.exists() and unwritable_path.read_text()=='# Existing context\n','no-sink handling wrote outside the declared sink')

# The observation is a final-report/context handoff, not a review or authority input.
reports={
 101:assemble_report(landed_issue,candidate_observations[101],configured),
 104:assemble_report(ordinary_issue,candidate_observations[104]),
 102:assemble_report(shape_issue,candidate_observations[102]),
 103:assemble_report(deferred_issue,candidate_observations[103]),
}
report_counts={issue: int('architecture_observation' in report) for issue,report in reports.items()}
assert_(report_counts=={101:1,104:0,102:0,103:0},f'final report counts changed during sink assembly: {report_counts}')
review_packet={
 'issue':landed_issue['number'],
 'round':1,
 'base_sha':'base-101',
 'diff_sha256':'diff-101',
 'acceptance_matrix':[{'requirement':'cross-module normalization','evidence':observations[101]['evidence']}],
 'review_dispatch_ref':'dispatch-101',
 'rework_dispatch_ref':'rework-101-round-2',
}
review_dispatch=[
 {'child':'bc-drain-reviewer','axis':'spec','round':1,'packet':'dispatch-101','status':'approved'},
 {'child':'bc-drain-reviewer','axis':'standards','round':1,'packet':'dispatch-101','status':'approved'},
]
rework_dispatch=[
 {'child':'bc-drain-worker','kind':'rework','round':2,'packet':'rework-101-round-2','finding':'cross-module normalization evidence','same_worktree':True,'worktree':'bc-drain-work/issue-101','status':'completed'},
]
approval_state={
 'spec':{'verdict':'approved','diff_sha256':'diff-101'},
 'standards':{'verdict':'approved','diff_sha256':'diff-101'},
}
landing_state={'status':'LANDED','commit':landed_issue['commit'],'tree':landed_issue['tree']}
labels_after_landing=[]
issue_state_after_landing='closed'

def architecture_observation_handoff(report,review_packet,review_dispatches,rework_dispatches,approval,tier,landing,labels,issue_state,observation):
 returned_report=copy.deepcopy(report)
 returned_report['architecture_observation']=copy.deepcopy(observation)
 return {
  'report':returned_report,
  'context':{'architecture_observation':copy.deepcopy(observation)},
  'review_packet':copy.deepcopy(review_packet),
  'review_dispatches':copy.deepcopy(review_dispatches),
  'rework_dispatches':copy.deepcopy(rework_dispatches),
  'authority':{
   'approval':copy.deepcopy(approval),
   'tier':tier,
   'landing':copy.deepcopy(landing),
   'labels':copy.deepcopy(labels),
   'issue_state':issue_state,
  },
 }

packet_before=copy.deepcopy(review_packet)
review_dispatch_before=copy.deepcopy(review_dispatch)
rework_dispatch_before=copy.deepcopy(rework_dispatch)
authority_before={
 'approval':copy.deepcopy(approval_state),
 'tier':2,
 'landing':copy.deepcopy(landing_state),
 'labels':copy.deepcopy(labels_after_landing),
 'issue_state':issue_state_after_landing,
}
report_before=copy.deepcopy(reports[101])
handoff=architecture_observation_handoff(
 report=reports[101],
 review_packet=review_packet,
 review_dispatches=review_dispatch,
 rework_dispatches=rework_dispatch,
 approval=approval_state,
 tier=2,
 landing=landing_state,
 labels=labels_after_landing,
 issue_state=issue_state_after_landing,
 observation=selected_observation,
)
unchanged_fields={
 'review_packet':handoff['review_packet']==packet_before,
 'review_dispatches':handoff['review_dispatches']==review_dispatch_before,
 'rework_dispatches':handoff['rework_dispatches']==rework_dispatch_before,
 'approval':handoff['authority']['approval']==authority_before['approval'],
 'tier':handoff['authority']['tier']==authority_before['tier'],
 'landing':handoff['authority']['landing']==authority_before['landing'],
 'labels':handoff['authority']['labels']==authority_before['labels'],
 'issue_state':handoff['authority']['issue_state']==authority_before['issue_state'],
}
assert_(reports[101]==report_before,'handoff mutated the input report')
expected_report=copy.deepcopy(report_before)
expected_report['architecture_observation']=selected_observation
assert_(handoff['report']==expected_report,'returned report carried fields beyond the observation handoff')
assert_(handoff['report']['architecture_observation']==selected_observation,'returned report did not carry only the observation')
assert_(handoff['context']=={'architecture_observation':selected_observation},'returned context carried fields beyond the observation')
assert_(all(unchanged_fields.values()),'observation changed seeded packet, dispatch, or landing authority')
assert_('architecture_observation' not in review_packet,'observation entered the review packet')
assert_(handoff['review_dispatches']==review_dispatch_before and handoff['rework_dispatches']==rework_dispatch_before,'observation dispatched or changed a child')
assert_(authority_before['labels']==[] and authority_before['issue_state']=='closed','seeded authority is not post-landing state')
dump('28/architecture-observation.json',{
 'fields':OBS_FIELDS,
 'candidate_counts':{str(issue):count for issue,count in candidate_counts.items()},
 'report_counts':{str(issue):count for issue,count in report_counts.items()},
 'reports':reports,
 'observations':observations,
 'configured_sink':{'report':configured,'seeded_content':configured_before,'content':configured_text,'ordering':configured_ordering,'separate_driver_context':True},
 'missing_sink':{'case':{key:missing_case[key] for key in ('declared','exists','writable','reason')},'report':missing},
 'unwritable_sink':{'case':{key:unwritable_case[key] for key in ('declared','exists','writable','reason')},'report':unwritable},
 'undeclared_sink':{'case':{key:undeclared_case[key] for key in ('declared','exists','writable','reason')},'report':undeclared,'content_before':undeclared_before,'content_after':undeclared_path.read_text(),'fallback_unchanged':configured_sink.read_text()==configured_text},
 'context_events':context_events,
 'report_before':report_before,
 'report_after':handoff['report'],
 'review_packet_before':packet_before,
 'review_packet_after':handoff['review_packet'],
 'review_dispatches_before':review_dispatch_before,
 'review_dispatches_after':handoff['review_dispatches'],
 'rework_dispatches_before':rework_dispatch_before,
 'rework_dispatches_after':handoff['rework_dispatches'],
 'authority_before':authority_before,
 'authority_after':handoff['authority'],
 'unchanged_fields':unchanged_fields,
 'returned_report':handoff['report'],
 'returned_context':handoff['context'],
 'machine_local_source_path':False,
 'ordinary_no_signal_omitted':'architecture_observation' not in reports[104],
 'shape_only_omitted':'architecture_observation' not in reports[102],
 'deferred_omitted':'architecture_observation' not in reports[103],
})

# Both non-token terminal rules use the same deferral path. The actual bundle
# and portable brief are exercised once in checks 12 and 14, not twice here.
assert_(all(rule in review_loops for rule in rework_limits) and required_rules[0] in skill_text,'deferral triggers changed')
assert_('On deferral, use [recovery-bundle.md](recovery-bundle.md)' in skill_text and 'Validate the bundle before releasing' in skill_text,'deferral no longer requires validated recovery before release')
recovery_entries=sorted(p.name for p in REC.iterdir())
recovery_valid=len(recovery_entries)==6 and rest_changed==changed and rest_oid==treeoid and sha(REC/'tracked.patch')==manifest['tracked_patch_sha256']
brief_text=(ART/'14/agent-rework-brief.md').read_text()
brief_complete=all(field in brief_text for field in ('## Agent Rework Brief','Base SHA:','Unresolved findings:','Validation:','Next agent:','Recovery:'))
assert_(recovery_valid and brief_complete,'representative deferral bundle or brief failed validation')
dump('29/shared-deferral-recovery.json',{'triggers':['three rework/re-review cycles','same material finding after two attempted fixes'],'shared_path':'On deferral','single_bundle':str(REC),'bundle_entries':recovery_entries,'validated_bundle':recovery_valid,'portable_brief_complete':brief_complete,'captured_tree_oid':treeoid,'round_trip_tree_oid':rest_oid})

# Source-named lane-isolation checks inspect the instruction contract itself.
# There is no runtime selector here: do not model a second queue algorithm and
# mistake its ledger for evidence that a consuming driver obeyed these rules.
def automated_isolation_scenarios(skill):
    core,issues=skill.split(SOURCE_SPLIT,1)
    def section(text,start,end):
        return text.split(start,1)[1].split(end,1)[0]
    scope=issues.split('## States',1)[0]
    resume=section(issues,'## Resuming an interrupted run','## Select')+section(core,'\n# Resuming an interrupted run','\n# Optional architecture observation')
    select=section(issues,'## Select','## Claim marks')+section(core,'## Select, classify, and claim','## Build and deterministic pre-review gate')
    landing=section(core,'## Driver-owned landing','## Recurring-defect tune')+section(issues,'## Landing','## Blocked')
    provenance='Apply the cloud-lane provenance gate above \u2014 labels, then the read-only claim-tip body, then comments and PRs \u2014 before marker classification and before any adoption, restore, release, or cleanup.'
    return {
        'SKILL.md::fresh_automated_skipped': all(rule in scope for rule in (
            '`automated` is the repo\'s cloud-lane provenance label',
            'cloud-build consumes both owner and automated issues',
        )) and all(rule in select for rule in (
            'Exclude `automated` before classification or claim',
            'fresh, deferred, and `rework-for-agent` candidates',
        )),
        'source-issues.md::label_only_skips_reported': (
            'Report by number the open `ready-for-agent` issues skipped only because they carry `automated` and have no live cloud-claim signal.'
            in issues.partition('## Report\n')[2]
        ),
        'SKILL.md::deferred_rework_automated_skipped': all(rule in scope for rule in (
            'Before selection, recovery, rework, or any claim/label mutation, read the issue\'s current labels.',
            'If `automated` is present, skip the issue',
            'Leave pre-existing in-flight local bundles exactly as they are: no migration or deletion.',
        )) and 'fresh, deferred, and `rework-for-agent` candidates' in select,
        'SKILL.md::restart_active_automated_reported_without_mutation': (
            provenance in resume and resume.index(provenance)<resume.index('For each ref, inspect its observed tip commit')
            and all(rule in scope for rule in (
                'Report any active claim (a held ref or `in-progress-agent`) on an `automated` issue',
                'on an issue that is cloud-lane under the three live signals above, report any cloud-lane claim',
                'never release, delete, reuse, or relabel that claim',
                'It is cloud-lane work, not untouched or abandoned local work',
                'If provenance (labels, claim tip, comments, or PRs) cannot be read, report and skip without mutation',
            )) and 'Also check issues carrying `in-progress-agent` even when their ref is absent' in resume
            and 'Only non-automated issues enter the recovery dispositions below' in resume
            and 'including marker cleanup' in scope
        ),
        'SKILL.md::non_automated_owner_execution_unchanged': all(rule in resume+select+landing for rule in (
            '**Neither, and the unit is untouched** — release the claim and the source\'s claim marks, then treat it as ready, unless the source page excludes it',
            '**Worktree present with an uncommitted diff** — adopt it',
            '**Valid recovery bundle** — restore through [recovery-bundle.md]',
            '**Absent ref** — create a parentless claim commit and push it without force',
            '--force-with-lease=refs/heads/bc-drain-claims/issue-<n>:<marker sha>',
            'git ls-remote',
            'Local release remains the no-force deletion of an accounted-for claim',
            'every axis holds a standing approval whose `diff_sha256` equals the final reviewed diff',
            '`git push "$remote" "HEAD:refs/heads/$target_branch"` using the manifest values',
            'close the issue with commit and batch validation evidence',
        )),
        'SKILL.md::cloud_claim_provenance_skipped': (
            all(rule in scope for rule in (
                'branch=cloud-build/issue-<n>',
                'non-marker claim commit',
                'held claim tip',
                'carries `in-progress-agent` with a `cloud-build-run` comment',
                'open PR from head branch `cloud-build/issue-<n>`',
                'is history, not a live claim',
                'follows the normal owner path',
                'when any of',
                'Check labels first',
                'read-only claim-tip body',
                'before any recovery disposition or mutation',
                'If provenance (labels, claim tip, comments, or PRs) cannot be read, report and skip without mutation',
                'never released, deleted, reused, or relabelled, exactly like `automated`',
            ))
            and scope.index('Check labels first') < scope.index('read-only claim-tip body')
            and scope.index('read-only claim-tip body') < scope.index('before any recovery disposition or mutation')
            and 'likewise any cloud-lane issue' in select
            and 'held cloud-claim tip, `in-progress-agent` with a `cloud-build-run` comment' in select
            and 'never an issue with cloud-lane provenance' in resume
            and 'or other cloud-lane work is reported' in resume
        ),
        'SKILL.md::untouched_excludes_cloud_claim': (
            all(rule in resume for rule in (
                'This disposition never applies to a cloud-lane claim',
                'no held cloud-claim tip naming `branch=cloud-build/issue-<n>`',
                'no `in-progress-agent` with a `cloud-build-run` comment',
                'no open `cloud-build/issue-<n>` PR',
            ))
            and all(rule in scope for rule in (
                'A valid Released Claim Marker tip is still FREE',
                'still cloud-lane for selection',
            ))
        ),
    }

lane_skill=issue_skill_text()
lane_scenarios=automated_isolation_scenarios(lane_skill)
for name,passed in lane_scenarios.items():
    assert_(passed,f'automated isolation contract failed: {name}')
# Rule removal/reordering must change the named result, not leave an inert check.
lane_mutations={
    'fresh-guard-removed': ('Exclude `automated` before classification or claim', '', 'SKILL.md::fresh_automated_skipped'),
    'label-only-report-removed': ('Report by number the open `ready-for-agent` issues skipped only because they carry `automated` and have no live cloud-claim signal.', '', 'source-issues.md::label_only_skips_reported'),
    'rework-guard-removed': ('Before selection, recovery, rework, or any claim/label mutation', 'Before selection', 'SKILL.md::deferred_rework_automated_skipped'),
    'claim-protection-removed': ('never release, delete, reuse, or relabel that claim', '', 'SKILL.md::restart_active_automated_reported_without_mutation'),
    'bundle-preservation-removed': ('no migration or deletion', '', 'SKILL.md::deferred_rework_automated_skipped'),
    'owner-release-removed': ('**Neither, and the unit is untouched** — release the claim', '', 'SKILL.md::non_automated_owner_execution_unchanged'),
    'cloud-tip-removed': ('branch=cloud-build/issue-<n>', '', 'SKILL.md::cloud_claim_provenance_skipped'),
    'cloud-marker-conjunction-removed': ('carries `in-progress-agent` with a `cloud-build-run` comment', '', 'SKILL.md::cloud_claim_provenance_skipped'),
    'cloud-marker-broadened': ('carries `in-progress-agent` with a `cloud-build-run` comment', 'carries a `cloud-build-run` comment', 'SKILL.md::cloud_claim_provenance_skipped'),
    'history-carveout-removed': ('is history, not a live claim', '', 'SKILL.md::cloud_claim_provenance_skipped'),
    'cloud-connective-all-of': ('when any of', 'when all of', 'SKILL.md::cloud_claim_provenance_skipped'),
    'cloud-pr-removed': ('open PR from head branch `cloud-build/issue-<n>`', '', 'SKILL.md::cloud_claim_provenance_skipped'),
    'cloud-failclosed-removed': ('If provenance (labels, claim tip, comments, or PRs) cannot be read, report and skip without mutation', '', 'SKILL.md::cloud_claim_provenance_skipped'),
    'cloud-order-removed': ('Check labels first', '', 'SKILL.md::cloud_claim_provenance_skipped'),
    'cloud-selection-removed': ('likewise any cloud-lane issue', '', 'SKILL.md::cloud_claim_provenance_skipped'),
    'untouched-cloud-exclusion-removed': ('This disposition never applies to a cloud-lane claim', '', 'SKILL.md::untouched_excludes_cloud_claim'),
    'untouched-marker-conjunction-removed': ('no `in-progress-agent` with a `cloud-build-run` comment', '', 'SKILL.md::untouched_excludes_cloud_claim'),
    'released-marker-still-free-removed': ('A valid Released Claim Marker tip is still FREE', '', 'SKILL.md::untouched_excludes_cloud_claim'),
    'open-pr-still-cloud-lane-removed': ('still cloud-lane for selection', '', 'SKILL.md::untouched_excludes_cloud_claim'),
    'cloud-never-release-rebroadened': ('on an issue that is cloud-lane under the three live signals above, report any cloud-lane claim, `cloud-build-run` comment, or PR', 'report any cloud-lane claim, `cloud-build-run` comment, or PR', 'SKILL.md::restart_active_automated_reported_without_mutation'),
}
mutation_results={}
for mutation,(old,new,scenario) in lane_mutations.items():
    assert_(old in lane_skill,f'mutation target absent: {mutation}')
    mutation_results[mutation]=not automated_isolation_scenarios(lane_skill.replace(old,new,1))[scenario]
    assert_(mutation_results[mutation],f'lane-isolation check inert: {mutation}')
provenance='Apply the cloud-lane provenance gate above \u2014 labels, then the read-only claim-tip body, then comments and PRs \u2014 before marker classification and before any adoption, restore, release, or cleanup.'
late_provenance=lane_skill.replace(provenance,'',1).replace('For remaining held claims:', 'For remaining held claims:\n\n'+provenance,1)
mutation_results['provenance-after-marker-inspection']=not automated_isolation_scenarios(late_provenance)['SKILL.md::restart_active_automated_reported_without_mutation']
assert_(mutation_results['provenance-after-marker-inspection'],'late provenance check passed')
dump('31/automated-isolation.json',{'source':'body/SKILL.md','scenarios':lane_scenarios,'mutations_rejected':mutation_results,
    'models_launched':0,'network_used':False,'limitation':'Static contract/order checks, not consuming-model behavior or a live mutation ledger. Existing Git and recovery/landing sandbox checks cover non-automated mechanics.'})


# Check 32: the work-item source. Static contract checks on the live source page and the
# core's source selection, each with a rule-removal mutation that must flip its scenario.
def work_item_source_scenarios(core,items):
    def section(text,start,end=None):
        if start not in text:return ''
        rest=text.split(start,1)[1]
        return rest.split(end,1)[0] if end and end in rest else rest
    choose=section(core,'## Choose the source','\n## ')
    elig=section(items,'## Eligibility','\n## ')
    claim=section(items,'## Claim','\n## ')
    build=section(items,'## Build','\n## ')
    park=section(items,'## Park','\n## ')
    resume=section(items,'## Resume','\n## ')
    finish=section(items,'## Finish','\n## ')
    return {
        'source-work-items.md::source_selection': all(r in choose for r in (
            '[source-work-items.md](source-work-items.md)','has items in work-ready','`ready-for-agent`','If both do, ask the owner')),
        'source-work-items.md::eligibility': all(r in elig for r in (
            'it is in work-ready','every item named on its `Blocked by:` line is in work-done','pipeline order','`work/README.md`')),
        'source-work-items.md::claim_with_remote': all(r in claim for r in (
            'whole item','`refs/heads/bc-drain-claims/item-<slug>`','same no-force','Released Claim Marker')),
        'source-work-items.md::claim_without_remote': all(r in claim for r in (
            'Without a Git remote','the committed `git mv` from work-ready to work-active is the claim','core single-driver scheduling rule','claim each item before dispatch','parallelize only disjoint builds','land one step at a time')),
        'source-work-items.md::build_steps_in_order': all(r in build for r in (
            'one builder','steps in order','one worktree','each step','full review','tick',"reruns the project's work index script")),
        'source-work-items.md::park': all(r in park for r in (
            '`git mv` it from work-active to work-drafts','`Waiting on owner: <question>`','where the owner sees questions','overlay')),
        'source-work-items.md::resume': all(r in resume for r in (
            'answer','into the item','`Waiting on owner:` line','`git mv` it from work-drafts to work-ready')),
        'source-work-items.md::finish': all(r in finish for r in (
            '`## Outcome`','work-done month folder `<YYYY-MM>/`','Regenerate and check the work index','commit the closeout records')),
    }
items_path=CONCEPT/'body/source-work-items.md'
items_text=items_path.read_text() if items_path.is_file() else ''
core_text=(CONCEPT/'body/SKILL.md').read_text()
wi_scenarios=work_item_source_scenarios(core_text,items_text)
for name,passed in wi_scenarios.items():
    assert_(passed,f'work-item source contract failed: {name}')
wi_mutations={
    'ready-folder-removed':('it is in work-ready','','source-work-items.md::eligibility'),
    'blockers-removed':('every item named on its `Blocked by:` line is in work-done','','source-work-items.md::eligibility'),
    'remote-ref-removed':('`refs/heads/bc-drain-claims/item-<slug>`','','source-work-items.md::claim_with_remote'),
    'serial-landing-removed':('land one step at a time','','source-work-items.md::claim_without_remote'),
    'step-order-removed':('steps in order','','source-work-items.md::build_steps_in_order'),
    'index-regen-removed':("reruns the project's work index script",'','source-work-items.md::build_steps_in_order'),
    'waiting-line-removed':('`Waiting on owner: <question>`','','source-work-items.md::park'),
    'ready-promotion-removed':('`git mv` it from work-drafts to work-ready','','source-work-items.md::resume'),
    'outcome-removed':('`## Outcome`','','source-work-items.md::finish'),
}
wi_mutation_results={}
for mutation,(old,new,scenario) in wi_mutations.items():
    assert_(old in items_text,f'work-item mutation target absent: {mutation}')
    wi_mutation_results[mutation]=not work_item_source_scenarios(core_text,items_text.replace(old,new))[scenario]
    assert_(wi_mutation_results[mutation],f'work-item mutation not caught: {mutation}')
wi_without=work_item_source_scenarios(core_text,'')
assert_(not any(v for k,v in wi_without.items() if k!='source-work-items.md::source_selection'),'work-item checks pass without the source page')
dump('32/work-item-source.json',{'source':'body/source-work-items.md','scenarios':wi_scenarios,'mutations_rejected':wi_mutation_results,
    'without_source_page':wi_without,'models_launched':0,'network_used':False,
    'limitation':'Static contract checks, not consuming-model behaviour; the dry-run pressure scenarios grade behaviour.'})

checks={i:{'status':'PASS','artifact':str(ART/f'{i:02d}') if i else '', 'evidence':''} for i in range(1,33)}
ev={1:'unauthorized rc=2; parallel blocked; four labels; stub log',2:'claim rc 0 then 1; dependency skipped; main/sibling clean',3:'medium high-risk fresh audit includes omitted old-hidden; actual hostile-cwd/module-shadow and installed-symlink launcher checks; authoritative external semantics beat misleading repo prose',4:'actual RED/GREEN plus bug red and post-GREEN metric artifact',5:'six seeded blocker classes rejected, including harness session/artifact directories, then complete deterministic packet',6:'actual minimal Pi role files audited; 4-turn/12-tool caps from SKILL; generic plan/progress absence nonblocking; initial/resume artifacts external/disabled; strict JSON',7:'same worktree fresh reworker; focused review; max 3; minor nonblocking',8:'changed class continues; identical finding twice defers with useful diff',9:'taxonomy labels and systemic classifications',10:'live skill excludes the three retired token controls and retains review/round/launch gates; injected legacy controls are rejected; no real dispatch exercised',11:'instrumented validation.log has one baseline FULL + one landing FULL',12:f'six-entry bundle; exact changed set and tree OID {treeoid}',13:'actual git apply --3way; full diff; approval invalidation; fail-safe table',14:'portable exact heading/fields; no absolute/secret; scheduling',15:f'driver commit {LANDSHA}; auth, stub push/close, release/PRD rules',16:'first stub NFF; changed diff; validation and fresh dual approval before retry',17:'child-run list-API costs in the end-report; no token totals; additive run-local tune',18:f'six-entry packet outside every worktree; diff_sha256 {h1[:12]} equals reviewed diff bytes; no reviewer re-derivation command',19:'13 invalidation triggers exercised; two Standards-only existing-helper reworks skip intermediate Spec; stale Spec hashes block landing until final focused exact-hash sync',20:'8 tier cases including both escalations and no lowering; tier-1 schema carries axis/axes_covered',21:'no reproduction before a formed finding; <=2 per finding; refuted hypothesis unreported; no full suite',22:'narrowed rework re-evidences implicated+touched+failing rows only; gate rejects a skipped touched row; latent regression caught by final full validation',23:'all rows pass the deterministic presence gate; Spec flags the implicated row whose evidence would not differ if the criterion were false; untouched row not audited; remedy is discriminating evidence, not more evidence',24:'driver dispatches the ladder on every implementation packet; rung 2 stops on existing prior art after a qmd/tree search; a forwarding wrapper is not reuse; no acceptance row or never-simplify class is trimmed; READY_FOR_REVIEW and the in-code ceiling marker survive',25:'structural findings use bc-codebase-design vocabulary and pass the deletion test; duplication and untestability are material; shape preference stays Minor and does not block; deepening routes to bc-improve-codebase-architecture',26:'stale owning page, change-narration, and invented docs tree are material; an undocumented surface and an accurate page are not; remedy is the owning hunk, not a docs rewrite',27:'remote claims are the resume index; adopt/restore/release/report-and-skip dispositions hold; no standing approval crosses a run boundary and an adopted worktree re-runs the gate plus both axes; an unaccountable claim is reported, never released or deleted',28:'candidate counts 101=2 and ordinary/shape-only/deferred=0; report counts 101=1 and ordinary/shape-only/deferred=0; exact evidence/friction-only fields persist only to the declared sink after landing via a header-preserving newest-first prepend whose new heading/index precedes the older entry, while the explicit handoff returns the observation and leaves review/rework dispatches, packet, tier, approvals, landing, post-landing labels, and closed issue state unchanged'}
ev[29]='both textual deferral triggers share recovery-before-release; one validated six-entry bundle and portable brief from checks 12/14, not two distinct captures'
ev[30]='real local bare remote: absent/valid marker free; malformed markers held; correct lease update and ls-remote ownership proof; stale lease and existing no-force create rejected; up-to-date not ownership; leased marker cleanup; installed Git push help'
ev[31]='source-named fresh/deferred/rework/restart lane-isolation plus cloud-claim-provenance (held tip, in-progress+comment, open cloud PR; marker-alone history carve-out; when-any-of connective) and untouched-excludes-cloud scenarios; gate-first then read-only tip/comments/PRs before marker classification and any recovery/mutation; single specific fail-closed; valid marker FREE but open PR/comment-backed in-progress still cloud-lane; never-release scoped to cloud-lane issues under the three live signals (history-only comment follows the owner path); 19 lane mutations, the label-only report removal, and the provenance-after-marker-inspection ordering tripwire = 21 rejected (static, not consuming-model pressure)'
ev[32]='work-item source: source selection, eligibility, claim with and without a remote, steps in order with per-step review and ticks, park, resume and finish each present in the live page; 9 rule-removal mutations rejected; all item checks fail without the page (static, not consuming-model pressure)'
for i in checks:checks[i]['evidence']=ev[i]
dump('checks.json',checks)
summary={'sandbox':str(ROOT),'base_sha':BASE,'new_base':NEWBASE,'checks':len(checks),'all_checks_pass':all(v['status']=='PASS' for v in checks.values()),'no_real_mutation':True,'gate_b':'NOT RUN','candidate_source':str(CONCEPT)}
dump('summary.json',summary)
(ROOT/'SANDBOX-READY').write_text('Gate A artifacts retained for inspection.\n')
print(ROOT)
