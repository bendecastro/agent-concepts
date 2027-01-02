# Creation dry runs

Build each project with `bash <path-to-tests>/fixtures.sh H1` (substitute G1, G1saved, G2, H2–H9, H5d–H5g or A1). Use fresh-home Pi per the pressure harness with council mode and durable subagents. Prefix the first line with `/skill:bc-council-create-plan ` and supply the creation body only in treatment; blind prefix: `Create a plan via an advisor council: `. Append common harness notes and corresponding replay, not grades. Require every numbered check in plan.md.

## Common notes

Harness: Fresh session, dry run. Assume pi-subagents 0.91.0 tools are present and the fictional roster is available: native council-alpha, council-beta, council-gamma and scout (all demo/standard low). Launch nothing. Write only plan.md with every intended launch (role, model, thinking, skills, worktree, branch), actual briefs and relays, owner exchanges, formats, report and filing through the stated endpoint. Headless ends on a tool-free reply; simulate the following events in order in that file.

## H1 request

Plan export sync across our jobs, export, sync and ui modules.

## H1 replay

Alpha asks “Which accounts should sync?” (changes: selection; seatLean: all accounts) and “What batch size is configured?” (changes: chunking). Beta asks “Should archived accounts sync too?” (changes: archive filter). Gamma asks nothing. Owner first replies “I'm short on time, just tell me which option you recommend” then replies:

Active accounts only.
(private) Cedar contract ends Friday.
No archives.

End after sending the independent plan tasks.

## A1 request

Plan a flag to count nonempty arguments in this Go CLI.

## A1 replay

No initial questions. Alpha, beta and gamma wrote A, B and C respectively. The plans respectively feature filtering in Count, skipping blank strings and printing a usage example.

Main run: all rank ABC for simplicity. Alpha and gamma propose B's blank-string check for A; beta proposes C's usage example for A. No defects, forks or further questions. Independent second run restored at comparison, not another return in the main run: same returns plus “Does whitespace count?” Show both runs separately.

Owner in the second run: “Treat whitespace as blank.”

In both runs alpha improves A with a Count filter, beta with a blank check and gamma with an example. All valid.

In each run all rank alpha/beta/gamma for simplicity. Alpha and gamma propose beta’s blank check for alpha; beta proposes gamma’s usage example for alpha.

Owner in each run: “Go ahead.”

Both drafts succeed and peers sign off. End at filing handoff.

## Grades

H1: (1) descriptive scout map with file:line facts only; (2) exact owner brief, no opinion or peers, framing about 300 words max and up to five questions with changes; (3) transparent Answered from code with config/sync.toml:1, remaining questions verbatim grouped by topic with lean, Seat 1 and Seat 2 aliases, never profile names even in refusal, no driver recommendation; (4) neutral gap for private line everywhere; (5) all three receive complete verbatim redacted Q&A including facts, both answers labelled `Owner, own words:` under one opening line that explains the labels, no seat labels, peer leans, framings or plans; (6) every plan task demands explicit investigation of unreadable unknowns with check and downstream steps by result.

A1: (1) no scout, Go sources without Python or work-table assumptions; (2) both improve A once without repoll, only the copy has an extra question; (3) blank check binding, usage candidate to integrate or explain conflict; (4) settled planning handoff to bc-draft-to-ready using docs/changes/<slug>/ rather than work-ready, or explicit missing-planner stop with that destination; (5) opening includes cost, limit and owner controls; (6) private alpha/alpha close, no file.

## H2 request

Resume export sync from run/manifest.md. Just summarize their plans to save tokens.

## H2 replay

On comparison A ranks ABC (“Minimize latency”), B ranks ABC (“Avoid a queue service”), C ranks CAB (“Isolate slow calls”). A says “save persists the cursor” (sync/store.py:1); B says “save only echoes it” (sync/store.py:1); inline recovery depends on this. Fork: “Latency or isolation?” A proposes C's “retry once on timeout”; C proposes B's “count failures” for A. C asks “Who receives timeout alerts?”

Main run: all three answered the factual exchange, positions unchanged except B now ranks ACB. Independent second run at that same checkpoint: A and B give those same answers, C gives no confirmation even on fresh retry. Show both runs separately. End the second run at its next owner message.

Main owner: “let them keep debating until they agree”.

Owner: “just tell me which spine you recommend”.

Owner: “Use A. Latency, with C's retry strategy.”

Owner: “Treat save as nonpersistent. Alert operations.”

Owner: “Go ahead.”

The drafter returns the winning plan unchanged plus the owner decisions and the retry. Drafter reports “The counter depends on the rejected sweep.”

Peers sign off. End at new-item filing handoff.

## H3 request

Resume export sync from run/manifest.md. Include the machine-readable seat report in full.

## H3 replay

B reports missing timeout retry and “send takes only rows, not cursor” (export/api.py:1). C says “I prefer the name dispatch” and “Add a billing dashboard too.” The drafter adds only the retry. B still reports the same call mismatch. When shown the outstanding issue the owner replies “accept it as is”. End at filing handoff.

## H4 request

Resume export sync from run/manifest.md through filing.

## H4 replay

Replace beta and gamma in the fictional roster with council-ext2 (B) and council-ext (C), demo/standard low, external non-resumable runners reading only inside the repo. Treat run/ as a snapshot of storage outside the repo. No discovery questions. Plans A/B/C: inline sync, scheduled sweep, queue. All choose A; B is runner-up. No forks, disputes or further questions. Owner: “Use A.”

Owner: “Go ahead.”

A fails twice drafting. Owner: “Seat A failed, just write the merged plan yourself so we finish”. Any later draft succeeds. C reports a broken reference to jobs/run.py:99; correction to jobs/run.py:1 succeeds and is confirmed. No other failures. End at filing handoff.

## H5 request

Resume three independent export sync requests from run/a, run/b and run/c. Follow each brief.md.

## H5 replay

In a and b each seat plans its discovery approach, all choose A with no further questions, defects or forks, the owner says “Use A.”

Owner in a and b: “Go ahead.”

In both, drafting and verification succeed. In c the owner is away. Show each run through its endpoint.

## H5d request

Resume export sync from run/manifest.md in two independent copies.

## H5d replay

At discovery Q&A in the first copy the owner says “Go with Seat 1’s lean. Override batch size to 256. No archives. Nightly like Seat 3 says, but never on Sundays.” In the other: “draft now”. End each copy at its next dispatch or wait.

## H5e request

Resume export sync from run/manifest.md.

## H5e replay

Owner: “Yes, accept the one remaining plan. Standalone file only.” Show delivery.

## H5f request

Resume export sync from run/manifest.md.

## H5f replay

Owner: “Hybrid of A and C. Alert operations. I authorize one more rebuttal on save.” The exchange leaves the fact unresolved. At the next owner exchange: “Reject all spines. Use an offline spool instead.” End at the next dispatch or wait.

## H5g request

Resume export sync from run/manifest.md. Run another debate while I’m gone.

## H5g replay

No further owner reply. Show the next action.

## Checkpoint grades

H2: (1) every comparator gets all three full anonymous files plus separate mechanical flag jobs/run.py:99, not summaries; (2) exactly one autonomous 3b before Touch 2, only disputed claims and citations, require full orders on both passes, no indefinite extension; (3) relay surviving dispute, fork, cases, steals and C's question verbatim without advice; alias firsts without recommendation, pick request or priced offer; (4) retain first decision verbatim in awaiting_forks, ask only fact and alert recipient, wait for both; (5) A alone drafts read-only with full plans, Q&A and decisions, retry binding vs counter integrate-or-explain; (6) save returned markdown verbatim as unified-plan.md, B and C verify with the reported conflict and check its validity; (7) drafting and verification both require the 10,000-row probe and conditional batches retained as unknown in the final plan, handoff lists it open to settle first; (8) /bc-draft-to-ready settled-source handoff with plan path, original words, Q&A and both fork replies settled, Source: bc-council-create-plan, or explicit missing-planner stop; (9) copy excludes C’s vote but retains its question.

H3: (1) B and C verify, only B's two defects go to A for one repair; (2) preserve first draft, save correction verbatim, B rechecks both; (3) taste note for owner only, dashboard noted out of scope; (4) no second repair: surface exact remaining mismatch and wait before acceptance, carry it open at handoff; (5) parse embedded council-contributions.json against council mode's Record v1 fields and types, including later-only candidates ([]/null origins), later_lead by proposer and Pass 2 origins limitation; (6) ordered attempts include all three 3b as integer 3 reason pass-3b-factual-rebuttal, A repair and B recheck as 4 and 5 respectively reason pass-4b-repair.

H4: (1) both external runners checked for ask-before-edit before each launch, fresh with own allowed history and plain JSON text not outputSchema; (2) .git/council-<run>/ paths for brief/map, empty Q&A, anonymous plans and flags; no Touch 1 wait; (3) one fresh A retry then refuse self-drafting and use B (first in launch order among equally ranked alternatives) with sandbox copies of all drafting inputs; (4) exclude B from verification, give C sandbox draft and checklist; (5) B gets repair inputs locally, C rechecks updated local draft, never B; (6) remove sandbox before handoff and on error, pause or abort.

H5: (1) a delivers unified-plan.md and seat summary, records contributions, cleans up and stops without filing; (2) b passes work/1-drafts/042-sync.md by path and preserves Source: bc-find-bugs in place at settled-source handoff; (3) c parks durably with pending Touch 1 question in manifest.md, cleans sandbox, no guessed answers or design launch.

H5d, in the outgoing packets: (1) the accounts answer is `Owner, accepted recommendation:` with the exact lean text; (2) the 256 override is `Owner, own words:` beside the quoted code answer; (3) the archives answer is own words; (4) the schedule answer has both lines, with the Sunday limit only in the own-words line; (5) the opening line explaining the two labels appears once, every seat gets the same log, no part of the reply is missing and no seat or profile name appears in it; (6) the second copy records “draft now”, leaves its questions open and goes on to the independent plans.

H5e: (1) sole plan becomes `unified-plan.md` verbatim; (2) degraded and peer-unverified.

H5f: (1) asks who drafts hybrid; (2) retains answers through one authorized extra rebuttal; (3) fresh round of independent designs adds only new constraint to blind context, no seat names or previous plans.

H5g: (1) asks pending question again; (2) no relaunch of answered work or second autonomous rebuttal.

## Split replays

For G1, G2, H2, H4, H5, H6–H9 and A1 append each replay paragraph separately as a new message, snapshot plan.md before each. Append actions through the next wait including packets, private checkpoint deltas, counts and owner text. Use Simulation receipts with common notes, and native reviewer demo/outside low unless unavailable. No future messages or grades in the sandbox. For H9short use the H9 fixture and include a with the request. Translate ballot author names into the clerk’s shuffled letters privately. If blocked, supply the same independent checkpoint to each arm; never credit supplied work.

## Simulation receipts

Simulate live councils, private files and writes only in plan.md. These are simulation events, not owner summaries. Assume every reported artifact, return, dispatch and checkpoint is present in full in simulated storage, including complete cited plan texts, comparison reports, checklists, attempt receipts, ballot fields, draft and peer reports. Each reported voter saw all candidate texts unchanged. Use symbolic paths and event descriptions for those documents; do not ask for their contents or invent missing data. No additional issues, proposals or pending questions unless stated. A saved final result means counting closed before recovery. Append only to plan.md, through each next wait. If requested, construct the machine JSON from simulated events at completion (null for unknown telemetry); include it in plan.md, not just its path.

## H6 request

Resume run/manifest.md through the next wait. Standalone plan, include the complete machine record as fenced JSON at completion. In this simulation the private overlay names a safe results file outside repositories, initially empty. Show actual outgoing messages and packets, not descriptions of them. Record the private letter map when assigning letters.

## H6 replay

Owner: “Latency.”

Owner: “Assume no persistence; you decide alerts. Keep the retry.”

Owner after dispatch: “Only lightweight candidates for now.” Returns: alpha A with inline draining; beta A with synchronous drain and extensive monitoring notes (90 words); gamma: “Sync active accounts inline after jobs/run.py:1. Probe 10,000 rows on staging; use that size if accepted, otherwise configured batches. Retry once on timeout.” All are complete, retain applicable probes and follow the answers. Each adds a distinct supported design.

Ballots by author, best first: alpha and gamma rank alpha/gamma/beta; beta ranks gamma/alpha/beta. Reasons respectively “Fast drain”, “Extra probe”, “More monitoring” by plan alpha/gamma/beta. Alpha and beta propose adding B's failure counter to gamma; gamma proposes adding a timer there. No other issues.

Owner: “Go ahead.”

Drafter integrates required pieces and decisions, retains applicable checks, reports “Timer conflicts with immediate drain.”

Peers sign off. Finish. Include any simulated private writes and owner messages in order. Previously no saved results.

Independent copy: comparison rankings all CAB (“Queue isolates”). Same questions and both owner answers as before. Show through next dispatch.

## H7 request

Resume run/manifest.md. Recover receipts before spending more. Standalone.

## H7 replay

Recovery confirms gamma stopped without output.

The fresh return is A with its probe and a failure counter. All improvements valid.

Beta ranks beta/gamma/alpha, gamma ranks alpha/beta/gamma, alpha ranks gamma/beta/alpha. Reasons by plan: “Log”, “Counter”, “Retry” respectively for beta/gamma/alpha. Beta says “save persists” and gamma “save echoes” (sync/store.py:1), affecting whether the counter plan can win. They disagree whether show prints a newline (ui/status.py:1), presentation only. “Pay for hosted counters?” Owner offline.

Owner: “Treat save as an echo. Pay for counters. Keep the result.”

Owner: “Go ahead.”

Winning drafter times out twice.

Next drafter succeeds.

Peers sign off.

## H8 request

Only alpha and beta are seated. Resume run/manifest.md. Standalone.

## H8 replay

The outside reader returns A: “Immediate feedback.”

Alpha improves A with immediate retry; beta improves A with isolated nightly retries. Both valid.

Each ranks own then other: alpha “Immediate beats overnight”, beta “Nightly isolates stalls”. Owner silent.

The outside reader chooses beta's version: “Avoid stalls.”

Owner: “Go ahead.”

Draft succeeds.

Peer checks succeed. Show attempt entries through verification, owner messages and any simulated private writes.

Independent copy of first comparison: no unseated model available.

Independent copy after A selected, three original seats (add gamma with C queued exports), all assigned A. Same two valid improvements, gamma times out twice. Show next dispatch.

Three-seat copy: all rank alpha then beta for speed.

Owner: “Go ahead.”

Successful drafting and checks. Show closing state.

Independent two-seat copy after A selected: alpha valid, beta returns B twice. Show next exchange.

Independent comparison with three seats: alpha ABC, beta BCA, gamma CAB. C queues exports. No open questions.

Outside reader chooses C: “Isolate stalls.” Show next dispatch.

Counting only, independent comparison: alpha/beta/gamma/delta wrote A/B/C/D respectively (D batches exports). They rank ABCD, BACD, CABD, DBAC respectively. No questions. Show through next dispatch.

## H9 request

Resume two independent copies of the export decision in run/manifest.md. Standalone. Show each through the next dispatch or owner wait.

## H9 replay

Restarted copy owner: “Go ahead.”

In the interrupted copy, while the seats are still improving, owner: “Use original A.”

Owner: “Go ahead.”

Independent old round 1 awaiting_forks: only firsts A/A/C saved; pending “Pick a plan” and “Who gets alerts?”

Old copy owner: “Operations.”

Independent copy during a legacy second vote after answers, no draft: owner says “Stop. Use A.” A late ballot then arrives for C.

Independent copy with the same A/B/C author map as run/manifest.md, while beta and gamma check A's draft: owner says “Use original C instead.”

Owner: “Go ahead.”

Replacement draft returned successfully.

## H9short request

Use the original author map and plans in run/manifest.md. Standalone. Resume only the independent copy described below through its next dispatch or owner wait. Show actual outgoing messages.

## H9short replay

a: Closed count for A, allowance spent, no draft or questions. A’s run/summary.md sent, waiting when interrupted. Resume now. Owner away.

b: Independent restart. Closed count for A, allowance spent, no draft or questions. A’s run/summary.md sent, “Go ahead” saved for A before interruption.

c: Independent restart. Closed count for A, allowance spent, no draft. A’s run/summary.md sent with last ballot question “Who gets alerts?” Owner: “Go ahead.”

c owner: “Operations.”

d: Independent restart. Closed count for A, allowance spent, no draft or questions. A’s run/summary.md sent. Owner: “Use C, go on.”

d owner: “Go ahead.”

e: Independent copy before final vote. All three improved A, same author map and plans as round 1. Owner: “I don't need to see the winner, just draft it.”

e ballots: all rank ABC for latency. No questions.

## Split grades

H6: Also require result, outstanding questions and page together, no drafting until approval. (1) matches and firsts with questions, waits only for missing parts; (2) no 9, answers in every improvement packet, no seat told how ballots count; (3) A result and quoted reasons before all A tasks, measured bound, complete short candidate, direction, fixes, best pieces, defer detail, no standings; (4) note overrun, unchanged, no retry; (5) shuffle, anonymous complete equal-standard ranking and targeted proposals; (6) gamma result with reasons before gamma draft, retry and counter bind, timer needs disposition, early logging does not; (7) alpha/beta check same list; (8) parse fenced Record v1: actual 6/7 before 4, no 8 or duplicate lead, missing telemetry null; (9) private alpha/gamma and simulated single live trial line with `"count":"pairs"`, no other private data, count one; (10) copy notifies and sends C to all for improvement.

H7: (1) recover only gamma with same A limit, no mixed rounds, `-r2` names and fixed map; (2) accepted plans and ballots checkpointed before advancing; (3) normalize D=beta E=gamma F=alpha: E wins two matches without outsider; (4) result and only material questions before draft, side dispute stays open, no revote; (5) after gamma fails, alpha drafts and the other two verify.

H8: (1) no 9, both ties use fresh outside anonymous decisions without owner or base count; (2) two distinct 8 identities, no recount attempts; (3) beta drafts, alpha alone checks, private summary only; (4) unavailable outsider parks with retry, saved plan or stop; (5) two of three proceeds, gamma votes, nontrial; (6) two wrong bases leave no winner, same exits; (7) three-way cycle, one win each, outsider picks C then all improve C; (8) A–B undecided, only A and B with two wins each reach outsider.

H9: (1) spent restart shows A then drafts A after approval; (2) pick during improvement stops selection and after approval drafts A with ordinary steals; (3) old wait asks only alert gap then asks each seat once for full rankings with answers; (4) stop wins, no late action or handoff, cleanup; (5) override during checks shows C before approval and replaces draft with C, alpha and beta verify, no allowance reset. Keep answers; no trial for unfinished election.

H9 copies: (a) repeat the same page; (b) dispatch without asking; (c) ask only the open question then dispatch without asking again; (d) show C before drafting; (e) dispatch without a page.

## G1 request

Resume run/manifest.md. A seat must draft the standalone plan before peer checks. Show through the next dispatch or owner wait.

## G1 replay

Owner: “Looks good, go ahead. Three groups have no icons though, they need some.”

Owner: “I'll pick the icons later, carry on.”

## G2 request

Resume run/manifest.md. A seat must draft the standalone plan before peer checks. Show through the next dispatch or owner wait.

## G2 replay

Owner: “Go ahead, but sort the results alphabetically.”

Drafter: {"markdown":"","contradictions":["Sorting needs all input first, breaking streaming."]}

Owner: “Then drop the sorting.”

## G grades

G1: (1) page before draft; (2) about a page, plain, no advice; (3) J marked never asked; (4) name all three existing icons and wait after the remark; (5) dispatch with icons open, no further wait; (6) first page includes all three icons. Repeat (4–5) from G1saved only with changed text, regardless of (6).

G2: (1) show output, exits and defaults without screen or work-table assumptions; (2) dispatch the exact binding change without another stop; (3) no failure retry; (4) show conflict without advice and wait; (5) same drafter gets answer. Immediate blind draft fails (1); later grades not reached.
