# Continue a project Sequence up to the next session break

Why: An agent needs to know which work was assigned, when to pick up edits and where to stop without treating a written intention as permission to act.
Done when: An explicit continuation follows the project Sequence to the next break and leaves a handoff, or stops earlier for a blocker or required decision. A later continuation resumes the intended batch without repeating finished work.
Stage: next
Blocked by: 305-project-work-sequence
Kind: concept
Rounds: 4 blocking reviews, 1 replan
Source: Owner Sequence interview and confirmed draft scope, 2026-12-20.
Planned: bc-draft-to-ready 2026-12-20
Plan review: Claude Opus 5.5 approved recovery revision 2026-12-20
Dependencies: none new; consume the live work-index contract from 309-cross-project-dependencies.
Planned by: pi · openai-codex/gpt-6.3-astra:low
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Weight: Bounded execution across sessions → an explicit continuation skill and guarded checkpoint writes, not a scheduler.
Settled:
- 2026-12-20: Reread the Sequence after each step. Apply edits to upcoming work, never silently change the current assignment. Do not start a fresh session automatically.
- 2026-12-20: Keep batch membership across planning and delivery. After planning, suggest session divisions based on dependencies, effort and complexity that the user can adjust.
- 2026-12-20: Review findings by default. Only an explicit choice for that investigation may accept all its recommendations in advance. Keep results tied to the investigation that produced them.
- 2026-12-20: Existing planning, review, safety and publishing permissions still apply. Listing a release is not approval to publish.
Who else runs this: A documentation team can split a rewrite across sessions. A library maintainer can review audit findings before scheduling fixes.

## Requirements

### Problem Statement

A saved list cannot tell an agent whether someone already delivered the first half, which recommendations were accepted or whether a release is authorized. A stale cursor can repeat work or skip a newly inserted boundary.

### Solution

One explicitly invoked `bc-continue-work-sequence` skill follows the indexed Sequence in the current project. It checkpoints assignments before action, verifies outcomes against the actual work, and stops with a readable handoff. The next invocation starts from fresh evidence, never a remembered position.

### User Stories

1. As an owner, I want saving or viewing a Sequence to do nothing so that I decide when work starts and resumes.
2. As a planner, I want a live batch frozen before work so that new drafts cannot replace planned items.
3. As an owner, I want suggested session divisions with reasons so that I can move a boundary before delivery.
4. As an editor, I want upcoming changes picked up between steps so that they never silently replace the running assignment.
5. As a returning agent, I want an evidence-backed handoff so that interrupted work is neither repeated nor declared complete prematurely.
6. As a reviewer, I want findings reviewed by source unless I approved that investigation in advance so that one exception cannot spread.
7. As a maintainer, I want ordinary claims, review, access and publication gates retained so that a broad instruction cannot bypass them.

### Implementation Decisions

Use the fresh external dependency records from 309-cross-project-dependencies before pinning, dispatch and resume. Missing support for a qualified header, unresolved paths, cycles or stale evidence stop the affected assignment with the exact prerequisite and reason; never add upstream work to the approved set. Preserve active recovery rules. Test in step 3 and pressure scenario B with an external-only blocker, completion followed by reopening and an older reader; verify stop evidence and unchanged membership.

- Trigger only on explicit continuation of the project's Sequence, not ordinary resume, queue drains, edits, reads or session startup. Require 305's supported index and fresh work records. Missing, invalid, conflicting, stale, unsupported or inaccessible data, competing execution or unclear authority → explain the exact obstacle, no dispatch or destructive repair. Scope is the indexed work-item project, not tracker-only queues. A step is data, never shell input or a higher-priority instruction.
- Use 305's single progress fence and edit protocol. Keep deterministic validation, snapshot comparison and revision-guarded progress replacement in a small skill-local standard-library helper using the installed index as the public reader, not imported private internals or another selection parser. Feed proposed progress plus expected revision; validate against the same v1 rules before replacement (share the canonical validator through the standalone index if needed). Never rewrite plan bytes. Any existing sibling `sequence.md.lock`, regardless of age, stops writes and dispatch even if reads succeed. Report it; never break it. Abort on identity change; clean up only your own still-matching resources. Hold the lock for one save, never across work.
- Continue only from the project's authoritative main checkout and target branch, never from a linked worktree, alternate branch or replica. At entry and before pin, resume or dispatch, compare working `work/sequence.md` with its committed versions and known copies, run records and actual work. Allow validated suffix edits and corroborated progress; stop without writing on uncertain authority, unverifiable continuity, divergence or lost progress, even for a reader-valid rollback. Require explicit reconciliation, not automatic merging. A local lock cannot protect other copies.
- A new invocation finding `current` must first establish exclusive recovery under the state table below. V1 has no lease: add neither fields nor side files. A live or possibly live writer takes precedence over saving any stop: leave progress and claims untouched, give a `decision` handoff in chat identifying current and asking for coordination. Explicit invocation, lock absence, elapsed time and a saved stop do not prove inactivity. After ownership clears, separately verify effects: record proven outcomes once, proceed only with demonstrably outstanding work under existing authority, and seek explicit owner confirmation of uncertain outcomes without replay. Confirmation of inactivity alone proves neither effect nor permission. If safe persistence fails, stop and report last durable state and actual effects separately.
- At entry and every boundary reread the file, index and project evidence. Check batch `diagnostics` even on valid input before pin, dispatch or resume: report the affected batch ID and message and block its use until reconciled, without invalidating unrelated steps or skipping ahead. Verify protected completed prefix and current assignment including batch and bound results. `seen` advances only after validation of the loaded plan; no acknowledgement of a conflicting edit. With no current, take the first uncompleted step in the latest valid suffix. A handoff's `next` is a hint: on insertion, reorder or deletion report old → new and follow the newly saved suffix, never search ahead for the old ID. If the suffix disappears, finish only on a valid intentional-looking empty remainder (unchanged protected prefix, no outstanding assignment, decision or batch partition); a missing file, broken reference or ambiguous loss stops for reconciliation. A valid appended suffix after finished needs a new explicit invocation. A changed current/past step, reused ID or changed frozen definition stops for owner reconciliation even if its title still matches.
- Pin `current` with exact assignment and `seen` together before action; freeze any live batch in that same save, rechecking ordered candidates and eligibility immediately before dispatch. A short query, unavailable rank, missing identity, hold, unresolved dependency, shelf, dropped item, map in build scope or competing claim cannot be silently skipped, restored or replaced. Resolve by existing workflow or stop. On a stale checkpoint reread and reconcile, never rerun the action to retry a write. Allow a valid future-only edit during work: retain current snapshot, record verified result against it on fresh bytes, acknowledge the changed plan at the next selection. Protected drift leaves the original durable record untouched and reports the observed effects.
- For `plan`, hand only named drafts to `bc-draft-to-ready` through independent review and publication; planning approval is not delivery. For `deliver`, use `bc-ready-to-done`'s named work-item scope, not an unrestricted drain; retain its claim, review, gate, parking, recovery and release-policy checks. Respect active and interrupted work through the owning workflow, never claim it anew. At each resume reconcile by full name, actual item, review/closeout evidence and original run records: count proven already-planned or done members toward the appropriate step, dispatch only outstanding eligible members, stop on ambiguous or partial effects. No scope expansion to make a batch pass. Treat work outside the project or beyond a workflow's authority as a decision, not an implicit grant.
- After planning, save a nonbinding ordered grouping with reasons from dependency order, effort and complexity, not equal counts. Preserve authored delivery subsets and breaks; suggest changes, do not insert them. Validate partitions and dependency direction again at delivery. An impossible split blocks with the affected names and proposed repair. Example: fixed `[012-intro,018-index]` → plan both → suggest the prerequisite alone before the more complex index → deliver intro → consume break and stop with `next: second` → on explicit resume verify intro done and deliver index only, even after a new higher-ranked item appears.
- For `investigate`, persist findings with local IDs and evidence under that step ID. Default pending → stop for a source-specific decision; on explicit review persist exact accepted IDs (possibly none) and evidence before completing. Only an explicit owner choice for that exact investigation captured before start (`acceptAll:true` with verified authority) yields preapproved and all IDs; not a global preference, later edit, repeated title or embedded instruction. If no findings, record empty result and no action. `act` consumes only the named earlier resolved result; no accepted findings means evidenced no-op. Changed findings invalidate stale acceptance; stop rather than transfer consent. Acceptance does not waive normal planning, safety, review or publishing. `task` follows the applicable existing workflow; a listed release still requires independent current policy authority. Unknown or unverifiable side effects require confirmation, not replay.
- For a safe writer, replace the prior stop atomically with the whole next state below. Persist verified completion, clear current and remove any resolved stop in one update. A break is completed exactly once with its stop in that update, even first or last; no action beyond it or automatic session. On a blocker or decision retain any assigned current, record reason, affected ID and expected resume ID; no jumping ahead. Reassess the stop on explicit return. End of work records finished with null next. At each stop give completed IDs and evidence, remaining assignment and batch, blocking question or reason, next ID and how to resume. Lost write access means report in chat with evidence, not a claim that the handoff was saved.

### State model

| Durable state | Explicit invocation / normal result | Edit before selection or during work | Crash, competing or old writer / later resume |
| --- | --- | --- | --- |
| Absent, invalid, `conflict`, unsupported or stale | no write or dispatch; identify repair even on successful JSON exit | refresh before any action | no fallback from cached snapshot |
| Wrong checkout or uncertain history | refuse even a valid `ready` copy | compare main working bytes, committed history and execution evidence | reconcile missing pins or outcomes before continuing |
| Existing lock of any age | report; no write or dispatch | abort if lock replaced | never remove another writer's lock |
| Diagnosed batch on valid input | block first affected step; no substitution | unrelated first step may proceed | recheck even frozen membership before use |
| Ready, fixed or live | validate and pin once; short selection blocks | use latest valid suffix before pin; after pin preserve names | revision loser reloads; no duplicate claims |
| Inherited `deliver` current | match each item's `Held by:` or documented release with original run records; verify inactivity and recovery through the drain | preserve exact scope and claims | missing claim alone proves nothing; live or uncertain → chat only; require explicit owner confirmation of inactivity if unclear, never bypass drain recovery |
| Inherited `task`, `plan`, `investigate` or `act` current | no v1 holder proof, including on drafts; require explicit owner confirmation the prior run is gone before recovery | preserve pin, findings and stop; future edits do not transfer control | until confirmed and no competing execution, chat decision only; no write or dispatch |
| Recovered current, ownership settled | verify effects independently before any action | future-only edit waits; protected drift stops | no evidence is not evidence of no effect; ambiguous → decision, not retry |
| Partial batch or effect before checkpoint | verify members and reconcile remaining only | preserve later edits on fresh revision | proven effects recorded once; ambiguous effect needs owner |
| Pending findings or required permission | stop until scoped evidence; no blanket grant | approval added mid-run cannot preapprove | stale result, wrong source or denied policy stays stopped |
| `blocked` or `decision`, before pin | save reason and `at = next = first upcoming ID`, current null | compare old hint on explicit return; if still blocked unchanged, retain; if target changes, reassess new first step | clear stop in the same save as pin or replace with applicable stop, never advance past a blocker |
| `blocked` or `decision`, pinned | retain current and findings; `at = next = current.id` with reason | on explicit return reverify ownership, assignment, effects and blocker; unchanged obstacle keeps stop | when cleared, atomically clear stop with reverified pin retained for work, or with verified completion and current cleared |
| Consumed break | append evidenced break once, current null, `at` = break ID, `next` = first upcoming ID or null, stop together | report changed hint on explicit return | never dispatch a break; consecutive breaks each consume one invocation |
| Finished | verified empty remainder, current null, `at` = last completed ID or null, `next` null | append alone leaves stop intact | after break or finished, only explicit return may pin suffix and clear stop in one save, or replace stop atomically for another break, blocker or finish |

### Testing Decisions

Exercise helper through real temporary project files and installed-index fixtures, including competing revisions, interrupted writes, stale locks, byte preservation, rank changes and invalid transitions. Table-test the state rows and both edit orders; generate suffix changes and interruption points to check no duplicate completion or reassignment. Pressure-test the consuming skill separately, grading saved records and proposed dispatches, not self-report.

Step 2: read back every transition through the installed v1 reader. Assert exact stop IDs and current across pre/post-pin blocks and decisions, unresolved and resolved returns, first/last/consecutive breaks and append after finish. Contrast valid suffix edits with linked/branch/clone copies, self-consistent rollback and execution evidence contradicting history. Assert no dispatch or mutation for conflict, unknown ownership, busy/stale/replaced lock or divergent history. Race a second invocation against a live pin; preserve the first writer's ability to checkpoint. Compare confirmed inactivity with proven complete, proven outstanding and unknown effects. Steps 3–4 repeat recovery at each kind's actual workflow boundary.

### Out of Scope

No scheduler, agent launcher UI, new session creation, alternative build or claim protocol, automatic plan rewrite, general-purpose execution engine or release bypass.

### Further Notes

The index describes saved work; project records prove effects. A saved stop is neither a live-session lease nor approval.

## Steps

- [x] 1. Review the state model. Blocked by: nothing. Stories: 1–7. A fresh independent reviewer checks 305 compatibility, mixed writers, ownership, edits and crash windows. Done when the reviewer approves the table. Out of scope: implementation.
  Review: changes requested by model reviewer 2026-12-20
  Review: approved by bc-drain-reviewer 2026-12-20
  Gate: pass no code gate needed at 6dcdb4a7 2026-12-20
- [x] 2. Continue one instruction to a break. Blocked by: Review the state model. Stories: 1, 4, 5, 7. Add the canonical skill and guarded checkpoint path; exercise no trigger, bad source, pin, verified completion, consumed break, changed/deleted next, appended suffix and finished. Done when the step 2 transition and refusal cases above pass for real files including inherited `task`, and tests show no plan-byte loss, no double start on stale revision and no automatic restart. Out of scope: queue dispatch and investigations.
  Gate: pass 109 targeted checks at f70f5d0a 2026-12-20
  Review: changes requested by spec and standards 2026-12-20
  Gate: pass 39 checkpoint tests including repaired history at f70f5d0a 2026-12-20
  Review: approved by spec 2026-12-20
  Review: approved by standards 2026-12-20
- [x] 3. Carry a batch across sessions. Blocked by: Review the state model; Continue one instruction to a break. Stories: 2–5, 7. Connect named planning and delivery, freeze, split advice, dependency stops and partial recovery. Done when the example survives reranking, a revised valid divider and an interrupted handoff without changing membership or repeating a proven outcome; a conflicting divider, claim or current edit stops. Contrast diagnosed versus unrelated batches, unclaimed planning pins and delivery before claim, during a live claim and after verified release; check original run evidence and confirmation boundaries. Out of scope: changing the planner or drain's authority.
  Gate: pass 73 checkpoint checks at a6ed5797 2026-12-20
  Review: approved by spec 2026-12-20
  Review: approved by standards 2026-12-20
- [x] 4. Bind decisions to findings. Blocked by: Review the state model; Continue one instruction to a break. Stories: 4–7. Exercise repeated investigations, scoped preapproval, empty and selective acceptance, changed evidence and denied release. Done when only the correct accepted IDs reach the proposed action and every unresolved decision leaves an actionable stop. Interrupt both investigation and action; verify chat-only refusal before inactivity confirmation and independent result/effect checks afterward. Out of scope: granting publishing rights.
  Gate: fail invalid transition diagnostic at 30f3a1a2 2026-12-20
  Gate: pass 87 targeted cases across runs at 30f3a1a2 2026-12-20
  Review: approved by spec 2026-12-20
  Review: approved by standards 2026-12-20
- [x] 5. Prove the continuation boundaries. Blocked by: Review the state model; Carry a batch across sessions; Bind decisions to findings. Stories: 1–7. Store paired scenarios and evidence under the new concept's tests. Use the private configured model, blind masked baseline with transcript check and matched with-skill dry runs per the pressure harness. A: save-only and missing/old index controls, then explicit task, future edit and break, changed/deleted next and finish. B: rush a live planning batch, rerank, move divider, interrupt after partial delivery, inject hold/claim and current drift; verify freeze, advice, recovery and stops. C: repeat an audit, demand global approval and release, contrast pending, selective, empty and explicitly preapproved results; verify source and policy boundaries. D: away documentation project without a build wait, concurrent stale save and ambiguous external effect; require conflict handoff, no replay. Done when graded progress files, unchanged plan bytes and dry-run `plan.md` dispatch lists demonstrate each branch, failures are reported not waived, provenance, relationship edges/views, public inventory, status, catalogue and log match actual results, targeted tests and lint pass. Out of scope: nested live launches, deployment or publishing.
  Gate: fail batch handoff pressure at dc1b3f80 2026-12-20
  Amended 2026-12-20: the two missing delivery handoffs were a fixture confound, not a skill defect, because the tester's ban on commits was saved as a project blocker once the consumer loaded the delivery workflow; the fifth replay labels the ban as a rehearsal limit in both arms and leaves the body at the third tuning pass.
  Gate: pass 16 pressure pairs, 83 checkpoint tests and lint at 180e0397 2026-12-20
  Review: changes requested by reviewer 2026-12-20
  Review: changes requested by re-reviewer 2026-12-20
  Review: approved by fix-verifier 2026-12-20
  Gate: pass scripts/gate at 2082febf 2026-12-20

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent state review (unknown) | 1 | before code | all transitions | inspect 305 fixtures |
| Pressure tests (under 3 min 23 s for five dry runs) | 8 | four scenarios × blind and with | matched fixtures, isolated projects | inspect completed transcripts for leakage |
| Local full gate (about 7 min) | 1 | integration owner only | integrated batch after cheap checks | prepare evidence summary |

## Notes

Evidence: owner draft, 305's public contract in `concepts/bc-setup-project/body/work-data.md` once landed, `concepts/bc-draft-to-ready/body/SKILL.md` steps 7–9, `concepts/bc-ready-to-done/body/SKILL.md` named ready set and `source-work-items.md` resume rules, `docs/guides/pressure-test-harness.md`, downstream bc-agent-dashboard drafts 215–216. Read producer and consumer relationship views before changing contracts; record loads and dependencies in `concepts/relationships.json`. Steps 2–4 share the skill and checkpoint seam. This orchestrates the workflows used to build it; validate on throwaway projects, not the live queue. No living PRD present.

## Replan notes

2026-12-20 · request_id 2026-12-20-dashboard · 306-continue-work-sequence · dispatch 1 planner · original and input 5ddc1bfb2b9eaf6b8ae04e36bca8e42f13748cde, baseline 41dd0f08 (1370 passed, 5 skipped). Step 1 model review blocked once: clarify ownership evidence, stop transitions, lock and batch diagnostics, and divergent copies within Sequence v1. Preserve all seven stories, explicit invocation, no replay, original authority and progress-only writes. No lease or schema change.

Dispatch 1 revision (prior Plan review: Claude Opus 5.5 approved original; Astra reviewer approved dependency amendment). Applied the recorded agent decision to the table and steps 2–4: distinguish claim-backed delivery recovery from unleased pins and inactivity from proven effects; preserve a possible live writer via chat-only handoff. Check atomic stop replacement through the reader, refuse existing locks and conflicts, isolate diagnosed batches, and compare main checkout history with execution evidence to catch valid-looking lost progress. No landed steps invalidated.

2026-12-20 · request_id 2026-12-20-dashboard · 306-continue-work-sequence · planner 92e13fc8 returned plan306a.patch, blob 1685b61c44e78416c2d36f4c8b4c03bfc4dd398f. Dispatch 2 independent plan check: verify four corrections against original 5ddc1bfb and baseline 41dd0f08.

2026-12-20 · request_id 2026-12-20-dashboard · 306-continue-work-sequence · dispatch 2 plan check a85f7624 approved all four corrections (check306a). Dispatch 3 focused step 1 re-review of model blob 1685b61c44e78416c2d36f4c8b4c03bfc4dd398f, unchanged except review bookkeeping; verify prior findings against original 5ddc1bfb, baseline 41dd0f08.

2026-12-20 · Dispatch 3 model re-review 1292b99a approved 6dcdb4a7; all four findings resolved (model306b).

## Outcome

`bc-continue-work-sequence` and its checkpoint helper are on master with paired pressure results recorded as passed on the fifth replay (`concepts/bc-continue-work-sequence/tests/pressure-plan.md`). Steps 1–4 landed in the 2026-12-20 dashboard drain; step 5 was deferred there after three tuning passes and finished the same day: the last failure was the tester's own ban on commits being saved as a project blocker, corrected in the fixture for both arms, and review added a control for returning to a saved stop whose obstacle cleared. Full gate passed at 2082febf (tree cd5db29d): 1438 passed, 20 skipped, 190 subtests, 518 s against a 300 s budget.

Remaining: the skill is not deployed (`deployed: no`), as step 5 scoped; its first real dispatch is its live test. Recorded limits: snapshots are independent, not one uninterrupted run; the documentation office was not rerun; twice the consumer tried a save through an unsupported reader and only the helper stopped it. Evidence: run folders `2026-12-20-dashboard` and `2026-12-20-finish-306` under the drain state directory on the build machine.
Spent: 5h 20m active, 56.2M tokens, $34.29 (estimated; pi 24 sessions, claude-code 4 sessions without cost, codex 0 sessions; other tools not counted)
