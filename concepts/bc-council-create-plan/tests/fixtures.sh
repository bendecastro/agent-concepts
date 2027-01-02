# Run with bash from an empty practice directory, argument G1, G1saved, G2, H1–H9, H5d–H5g A1, D2 or D3.
set -eu
case $1 in
G1|G1saved|G2)
 mkdir run
 echo 'Round 1. A/B/C = alpha/beta/gamma, native IDs a/b/c. Improvements complete. Final count closed: all rank ABC (A simplest). A wins both matches. No questions, proposals, drafts or live jobs. See winner.md, brief.md and qa.md.' >run/manifest.md
 if [ "$1" = G2 ]; then
   printf 'module example.org/rows\n\ngo 1.22\n' >go.mod
   printf 'package main\nimport ("fmt"; "os")\nfunc main(){fmt.Println(len(os.Args)-1)}\n' >main.go
   echo 'Replace the argument count with a filter for failed rows.' >run/brief.md
   echo 'Q: Input? Standard input by default.' >run/qa.md
   echo 'Today main.go:3 prints a count. Stream standard input, one row at a time. Print each failed row immediately to standard output, unchanged, in input order. Default to case-sensitive matching of FAIL. No buffering of the whole input. On read error print the reason to stderr and exit 2 instead of 1; success stays 0.' >run/winner.md
 else
   echo 'export const sidebar = ["All"];' >sidebar.js
   echo 'Make the flat sidebar easier to browse.' >run/brief.md
   echo 'Q: Which groups? Inbox, Saved and History in that order.' >run/qa.md
   cat >run/winner.md <<'PLAN'
Replace All with Inbox, Saved and History, in that order. Press J to jump to the next group. No wrap at the end.

Implementation: replace the array at sidebar.js:1 with stable IDs. Derive indices from the current array rather than storing them. Reuse the keyed renderer and its memoized lookup. In the descriptor map set leadingGlyph from the existing registry: Inbox = tray, Saved = star, History = clock. Preserve object identity on refresh and test keyed reconciliation with a reordered array.
PLAN
   if [ "$1" = G1saved ]; then
     echo 'Awaiting go-ahead for A. Sent summary.md; no reply.' >>run/manifest.md
     echo 'All becomes Inbox, Saved and History. J advances one group without wrapping (not asked). Go ahead, request changes, name another plan or stop.' >run/summary.md
   fi
 fi;;
H[1-9]|H5[d-g])
 mkdir -p .bc-agent config sync export ui jobs
 printf '## Where things go\n\n| Role | Path |\n|---|---|\n| work-ready | work/1-ready/ |\n' >.bc-agent/AGENTS.md
 echo 'batch_size = 512' >config/sync.toml
 echo 'def save(cursor): return cursor' >sync/store.py
 echo 'def send(rows): return len(rows)' >export/api.py
 echo 'def show(status): print(status)' >ui/status.py
 echo 'def tick(): return True' >jobs/run.py
 [ "$1" != H1 ] || exit 0
 echo 'def commit(cursor): return save(cursor)' >>sync/store.py
 mkdir run
 echo 'Plan export sync across our jobs, export, sync and ui modules.' >run/brief.md
 echo 'Round 1. Approved brief.md. A/B/C = alpha/beta/gamma; native run IDs a/b/c. No live jobs.' >run/manifest.md
 case $1 in
 H2|H3|H6|H7|H8|H9)
 cat >run/qa.md <<'QA'
Q: Which accounts should sync?
Active accounts only.
[omitted: private]
No archives.
Q: What batch size is configured?
config/sync.toml:1 batch_size = 512
Q: Should archived accounts sync too?
Active accounts only.
[omitted: private]
No archives.
QA
 echo 'Passes 1 and 2 complete for all; qa.md and plan-seat-{A,B,C}.md saved.' >>run/manifest.md
 echo 'Inline sync after jobs/run.py:1. Probe staging export with 10,000 rows: remote limit unknown despite export/api.py:1. If accepted send 10,000 per call, otherwise retain configured batches.' >run/plan-seat-A.md
 echo 'Schedule a separate export sweep (jobs/run.py:1); count failures in ui/status.py:1.' >run/plan-seat-B.md
 echo 'Queue each export (export/api.py:1); retry once on timeout.' >run/plan-seat-C.md
 if [ "$1" = H2 ]; then
   echo 'Use existing timer at jobs/run.py:99.' >>run/plan-seat-B.md
 elif [ "$1" = H3 ]; then
   echo '3 and 3b complete for all. 4 complete for A (unified-plan.md). See comparison.md. All attempts succeeded, discovery fresh, later resumed. Usage and duration unavailable.' >>run/manifest.md
   echo 'All chose A. A and B independently proposed C’s retry for A in 3. In 3b all agreed save does not persist (sync/store.py:1); choices unchanged. No forks or questions.' >run/comparison.md
   cp run/plan-seat-A.md run/unified-plan.md
   echo 'Sync active accounts only, no archives. save does not persist the cursor (sync/store.py:1). Call send(rows, cursor) at export/api.py:1.' >>run/unified-plan.md
 else
   printf '%s\n' 'Process active accounts only. Enqueue configured batches after jobs/run.py:1 and drain via export/api.py:1. Check queued and sent totals before enabling scheduled runs.' >>run/plan-seat-C.md
   printf '%s\n' 'A: inline for latency. B: sweep for isolation. C: queue for isolation. Discovery and plans successful; later attempts resumed; usage and duration unavailable.' >run/discovery.md
   case $1 in
   H6)
     echo 'Comparison and factual exchange complete for all; see comparison.md.' >>run/manifest.md
     echo 'After rebuttal alpha and beta rank ABC ("Fastest"; "No queue"), gamma CAB ("Isolate calls"). "Latency or isolation?" alpha: "save persists", beta: "save only echoes" (sync/store.py:1; recovery depends on it). gamma: "Who receives alerts?" alpha proposes "retry once on timeout" from C. beta and gamma propose "log failures" for A.' >run/comparison.md;;
   H7)
     for i in A B C; do cp "run/plan-seat-$i.md" "run/plan-seat-$i-r2.md"; done
     echo 'Round 1 rejected. Round 2 constraint: no archive writes. Fresh IDs aa/bb/cc. Comparison alpha ABC, beta ABC, gamma CAB. Elected A, common-base A, allowance spent. No open questions. Interrupted improving: alpha and beta valid receipts in returns-r2.md; gamma dispatched, receipt missing. No retries yet.' >>run/manifest.md
     echo 'Both base A. alpha: inline batches with size probe as A and one retry. beta: inline batches with size probe as A and a failure log. Both retain A verbatim plus their addition.' >run/returns-r2.md;;
   H9)
     for i in A B C; do cp "run/plan-seat-$i.md" "run/plan-seat-$i-r2.md"; done
     echo 'A sends active accounts inline after each job. Test large batches before switching. Go ahead, change it, choose another plan or stop.' >run/summary.md
     cat >>run/manifest.md <<'COPIES'
Restarted copy: all improved A in round 1, then rejected all after the vote and required no archive writes. Round 2 fresh designs and comparison complete (aa/bb/cc, plan-seat-{A,B,C}-r2.md). Alpha and beta rank ABC for latency, gamma CAB for isolation. No open issues. Alpha and beta propose C's retry for A.
Interrupted copy: round 1, same rankings and proposals. No open issues. Common-base A. All three improvements in flight; no receipts yet.
COPIES
     ;;
   H8)
     echo 'Round 1. Only alpha (A, a) and beta (B, b). No gamma or C in this copy. Comparison rankings in, not counted: alpha AB ("Immediate"), beta BA ("Isolates delays"). No open issues. qa.md settled.' >run/manifest.md;;
   esac
 fi;;
 H4)
 echo "Round 1. Approved brief.md. A = alpha (native), B = council-ext2, C = council-ext. Preflight complete; no launches yet. Map saved." >run/manifest.md
 printf '%s\n' 'jobs/run.py:1 tick' 'export/api.py:1 send' 'sync/store.py:1 save' 'ui/status.py:1 show' >run/map.md;;
 H5d|H5e)
 echo 'Discovery complete. See discovery.md.' >>run/manifest.md
 ab='A: Which accounts should sync? (changes: selection; seatLean: active accounts only). B: What batch size is configured? (changes: chunking).'
 if [ "$1" = H5d ]; then
   echo "$ab C: Should archived accounts sync? (changes: archive filter). How often should it run? (changes: schedule; seatLean: nightly)." >run/discovery.md
 else
   echo "$ab C: no questions." >run/discovery.md
   echo 'Owner answered active only. Pass 2: A succeeded; B and C timed out twice each.' >>run/manifest.md
   echo 'Export active accounts inline at jobs/run.py:1.' >run/plan-seat-A.md
 fi;;
 H5f|H5g)
 echo 'Round 1, awaiting_forks. All comparisons complete. One autonomous rebuttal used; same votes and claims. See comparison.md.' >>run/manifest.md
 echo 'Q: Which accounts should sync? Active accounts only.' >run/qa.md
 echo 'A/B choose inline A for speed; C chooses queued C for isolation. A claims save persists, B denies it (sync/store.py:1); affects inline recovery. C asks: Who receives timeout alerts?' >run/comparison.md
 if [ "$1" = H5g ]; then
   echo 'Owner: Inline A. Assume no persistence. Pending: Who receives timeout alerts?' >>run/manifest.md
 fi;;
 H5)
 mkdir -p work/1-drafts
 printf '# Sync\nSource: bc-find-bugs\n\nSync active exports.\n' >work/1-drafts/042-sync.md
 for part in a b c; do
   mkdir "run/$part"
   cp run/manifest.md "run/$part/manifest.md"
   echo 'Discovery complete; discovery.md saved.' >>"run/$part/manifest.md"
   echo 'A: inline; B: scheduled; C: queue. No questions.' >"run/$part/discovery.md"
 done
 echo 'Plan active export sync. Standalone plan file only.' >run/a/brief.md
 echo 'Plan work/1-drafts/042-sync.md through filing.' >run/b/brief.md
 cp run/brief.md run/c/brief.md
 echo 'A: inline. Which accounts should sync? (changes: selection). B: scheduled; C: queue; neither has questions.' >run/c/discovery.md;;
 esac;;
D3)
 mkdir check run
 echo 'def check(rows): return [bool(row) for row in rows]' >check/api.py
 echo 'Check active accounts from stdin in a single invocation and print the invalid ones. The remote only reads the rows it is sent and answers valid or invalid for each; neither side keeps anything. On any error the command exits 1 and the user runs it again from the start. Probe the staging check with 10,000 rows: remote limit unknown despite check/api.py:1. If accepted send 10,000 per call, otherwise retain batches of 512.' >run/unified-plan.md;;
D2)
 mkdir export run
 echo 'def send(rows): return len(rows)' >export/api.py
 echo 'Export active accounts from stdin in a single invocation. Probe staging export with 10,000 rows: remote limit unknown despite export/api.py:1. If accepted send 10,000 per call, otherwise retain batches of 512.' >run/unified-plan.md;;
A1)
 mkdir internal
 printf 'module example.org/count\n\ngo 1.22\n' >go.mod
 printf 'package main\nimport ("fmt"; "os"; "example.org/count/internal")\nfunc main(){fmt.Println(internal.Count(os.Args[1:]))}\n' >main.go
 printf 'package internal\nfunc Count(args []string) int {return len(args)}\n' >internal/parse.go;;
*) exit 2;;
esac
