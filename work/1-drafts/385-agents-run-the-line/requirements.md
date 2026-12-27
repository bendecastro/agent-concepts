# Requirements: one authorized run to the next stop

## Problem Statement

An ordinary planner surveys more work than a named step; an ordinary drain can run items concurrently. Neither a saved command nor a checkpoint authenticates who invoked it or proves what happened.

## Solution

Owner decisions, 2026-12-27: displayed order is execution order; a command the owner explicitly authored or adopted counts as the owner invoking it at its turn. Use the existing entry decision, installed skills, v1 progress and original run records. Do not start a session, create a scheduler or infer consent from saved text.

## User Stories

1. As an owner, I want one scope decision, including exact commands, not another launch at each turn.
2. As a single-skill user, I want only supported, authorized commands to run, even without a dashboard.
3. As a returning driver, I want to recover effects without losing work or repeating them.
4. As a planner, I want to plan exactly the selected drafts without starting builds.
5. As an owner, I want builds started, reviewed and landed in order, even when they share a gate.
6. As an investigator, I want findings acted on only under the right source and consent.

## Implementation Decisions

Checked: paths below are under `concepts/`. `bc-continue-work-sequence/body/SKILL.md:9,19,26` says “Only an explicit request”, “one” transition and “The helper never dispatches anything.” Preserve that separation. Connect explicit “follow the line” and the shared carry-on, planning or drain choice to the same guarded continuation. Inspect handoffs and Active first, report first unfinished action, alternatives, exclusions and stop even with zero Ready. Honor a scoped override only as recorded; reconcile effects. When an answer is needed but unavailable, file a waiting question where allowed, otherwise chat only. No competing or unplaced work behind the conflict. No repeated ordering prompts while facts hold. A further ordinary drain needs separate express scope and invocation.

### State model

One invocation through the next stop. Before each pin, resume, claim, dispatch and safe return recheck the committed coordination policy, authoritative machine/main/branch, write status, trusted installed index, whole revision, history, completed prefix and evidence, current, stop hint, frozen membership, diagnostics, bindings and actual authority. Safety failures override every row. Use installed `checkpoint.py` only, one transition per sibling lock. Check returned sequence and fresh readback. A saved assignment is not evidence of a live run.

| State | Entry or next action | Interruption, competing author or later return |
| --- | --- | --- |
| Wrong checkout, missing reader/helper, lock, divergent history, stale read or uncertain ownership | No execution or progress; name remedy and hand off in chat | Reconcile copies, manifest, claims, actual files and effects. No second run, auto-repair or lock breaking |
| First unassigned action | Reassess prior stop and actual first ID, report old → new hint. Check full effect permission and prerequisites before `next` pins only it | Suffix changed first → reload and renew affected review. Prior manual effects → reconcile as below, not an invented pin |
| Own pin or inherited current | Inherited → first prove exclusive original-run recovery; no lease. For non-delivery require explicit confirmation prior run is gone; for delivery verify original request/holders/claims and require inactivity confirmation if unclear | Live or uncertain control → chat only. Missing claim, elapsed time or a saved stop proves nothing. Never reclaim Active |
| Exclusive, independently verified effects | Done → `complete` once with evidence. Outstanding → recheck, `resume` exact pin immediately before action. Partial or unknown → `decision`, no replay | Complete same protected pin against fresh revision with old `seen` after a future edit; reconsider only unassigned suffix at next selection. Protected drift or failed/uncertain checkpoint → stop, reconcile; never rerun to retry save |
| Blocker, decision, break or end | Save `blocked` or `decision` only with independent local write authority and continuity, else chat only. Retain any pin; never create one for the obstacle. Text-bearing break → decision. Ordinary `next` consumes one textless break or records intentional `finished`; end invocation | First, last and consecutive breaks each stop. A changed hint, appended work or acknowledgment grants no approval. Ambiguous deletion or unresolved partition → clarify, never infer finished |
| Investigation report or action | Bind to exact investigation ID, ordered findings, evidence and result. Default pending findings → retain pin and stop for explicit chat decision, not a second investigation | On explicit return verify original report, record exact accepted IDs including none. Changed source, scope, findings or evidence → reconcile, no transferred consent |

Keep `bc-continue-work-sequence/body/SKILL.md:47–50` (“before start”, “Never resume a reported investigation”). Only verified per-step pre-start `acceptAll:true` may accept all without review; otherwise none by default. An empty report requires no action. Recheck exact binding at pin, resume and completion; only the resumed proposed IDs may be acted on. Empty acceptance completes as evidenced no-op without resume. Check actual effects and separate publication authority. At stops name completed IDs/evidence, assignment, batch, reason or question, durable `stop.next` separately from later suffix and observed effects, and how to continue.

**Prior effects.** Replay a manual architecture review followed by an ordinary drain with no recorded progress: review → bug hunt as break text → planning command with synthetic nonportable argument. Check report, durable run and actual effects before any continuation. For proven complete unassigned work offer “Already done · remove from upcoming” for reviewed author preview, not fictitious progress. Uncertain → reconcile; outstanding → normal authorization. Pinned → recovery, never deletion. Require reviewed task-then-break repair and portable argument, no automatic edits or replay.

### Command authority

Checked: `bc-continue-work-sequence/body/SKILL.md:4`, `bc-council-find-bugs/body/SKILL.md:4`, `bc-council-create-plan/body/SKILL.md:4` and `bc-ready-to-done/body/SKILL.md:4` each say “disable-model-invocation: true”. Keep ordinary model invocation disabled. The bug hunt requires “Load all three before starting” (:10); plan creation requires “Load `bc-council-mode` and `bc-durable-subagents`” (:12). Resolve the actual installed skill, version, dependencies and host through a guarded owner-invocation route. No shell evaluation of task text, general launcher or weakening target-specific interaction, investigation consent, safety, review, tool/version, publishing or release checks.

Bind evidence to authoritative project and checkout, stable step ID, exact command and arguments, resolved skill, reviewed action order/scope and `planRevision`. A trusted owner answer is for this run only. Verify at entry and again just before dispatch. `bc-setup-project/body/work-data.md:101` distinguishes “all file bytes” from “only the bytes” of the plan body.

| Evidence at entry | One entry decision | Change before turn, retry or other host |
| --- | --- | --- |
| No trusted receipt, including imported, legacy or externally edited text | Show “Confirm in chat at the start” and the exact invocations through the stop in the one scope choice, even on explicit continuation. Only trusted owner confirmation adopts them | No answer or uncertain authority → stop. No local HTTP request, writer list, Boolean, Git author/message, repository bytes or agent-writable sidecar suffices |
| Matching run answer or independently verified out-of-band receipt for saved bytes | Counts as owner invocation only within authorized continuation. No second launch prompt or repaste | Same plan, progress-only write → refresh whole revision, check effects and scope, retain matching approval. Never replay a completed effect |
| Plan edit, copied/moved step, changed args, crossed project, changed resolution or stale evidence | Reject old approval; show carried commands for fresh review. Reordering alone never adopts them | If changed mid-run stop for renewed authority; never transfer approval to a new run by copying the answer |
| Missing pack, Pi tools, version or supported guard | Identify required install/host; no claim of execution | Block at affected action without fallback; record `blocked` if safe, else chat only. Retry only after verified support, scope and effects |

Test receipt verification with an independent fixture whose trusted issuer and store the ordinary agent cannot edit. Reject tampering, untrusted or inaccessible evidence; use the entry route instead. Keep real credentials, receipts and private paths outside repositories. Receipt issuance is not a prerequisite.

### Ordered named work

Checked: `bc-draft-to-ready/body/survey.md:12` permits “edit, merge, split, re-scope and reorder”; `bc-ready-to-done/body/source-work-items.md:17,33` suggests “move the item to the top” and allows “Different items may run at the same time”. Override only in confirmed line mode. `bc-continue-work-sequence/body/checkpoint.py:157` returns “outstanding=outstanding, recover=recover, waiting=waiting”: these are dispositions, not permission to skip ahead.

| Batch state | First assignment | Later member, new rank or interruption |
| --- | --- | --- |
| Fixed, live or explicit subsets | Resolve exact full names and contracts. Live selects by folder, rank and exclusions, not eligibility. Require complete disjoint partitions. Freeze full ordered definition and names on first pin, even one subset | No substitution or reselection. Changed preview, overlap, shortage, ambiguity or affected diagnostic → stop for review. Keep protected groups and suggestions |
| Plan | Named drafts only in order through independent review, promotion and planner closeout. Save nonbinding partition advice with reason | No implied Build. A later distinct authorized delivery rechecks actual promotion and eligibility; plan-only work can later return to ordinary rank |
| Build | Original named request only. Start, review and land one member at a time; limit selection in runner, no new v1 flag | Pass only the next outstanding member; a wait, hold or stopped member stops selection. Recover existing claims only in the owning workflow, never by starting a new claim. Preserve original run ID, request ID, ordered requested set including waits, manifest, claims, reviews, bounded replanning and parking. Resume original drain only |
| Shared gate or required boundary | Only adjacent independent builds in one authorized delivery may share final gate and closeout | Separate deliveries before tasks, breaks, approvals/releases or dependencies needing actual closeout. Unsafe existing group → reviewed repair; refuse impossible indivisible scope, never auto-rewrite |

Verify actual item files, unique folder, raw blockers, local and transitive prerequisites, across batches and subsets, Plan before Build and protected stops. Planning may describe internal waits; a landed prerequisite is not done. Check qualified waits live: registered identity, `external_dependencies_complete:true`, matching direct witnesses and all statuses done even on Active recovery. Report name, witness, reason and next action. Reopening, cycles, missing declarations, owner waits, unresolved replanning, foreign holds, shelf, dropped work, maps for build and competing claims stop affected work. No upstream pickup, unrestricted survey, ideas, unrelated drafts, issues or rank rewrite. Account for each original member including not reached. Preserve exact-tip gates, clean closeout and publication rules (`bc-ready-to-done/body/SKILL.md:220–221`, “Account for the original set”). Checkpoint only under the proved checkout protocol; block incompatible deliveries.

## Testing Decisions

The builder runs live proofs headlessly on the run’s normal models, not the pressure-test model. If unable, hand the diff back to the driver to run those proofs before review.

Unproven: which hosts can honor owner-only invocation. In disposable projects try Pi, Claude Code and every intended host with a harmless restricted skill then a constrained real supported council path with dependencies and a one-item disposable delivery through `bc-ready-to-done`. Use exact entry confirmation without issuance. Capture the actual guarded entry, resolved command, workflow record and effects. If direct support fails, implement and retest a narrowly scoped supported-host adapter; otherwise identify missing host/pack and block. Never infer dispatch from reading a skill, a dry run or helper success.

Run installed-reader/helper regressions for the tables and negative receipt vectors. Pair blind/new pressure cases under `docs/guides/pressure-test-harness.md`: manual incident (also old workflow), no owner, unavailable runner, forged authority, edited future, interrupted pin, changed findings, live subset, stopped member and standalone away planner. Grade actual artifacts and calls with declared dependencies only, no kernel. Dry-run orchestrators separately from live proof.

On an enabled disposable authoritative checkout use real v1 bytes: **Build Sign updates → `/bc-council-find-bugs` → break → Build Check downloads**. After ordinary sync prove the replica sees the revision but cannot run or checkpoint. Start an ordinary drain, answer one concrete question including exact command/arguments, observe first closeout then one actual hunt, stop and no second claim. Only a new explicit continuation takes the second build. Repeat with that build flexible and overtaken by urgent work; without break show `finished` takes neither. Separately share a final gate across two independent builds; allow rank and future-line commits between landed-copy proof and next landing via cooperating test writers, verify exact baseline reconciliation, untouched staging and protected final tip. Repeat stop cases: no runner, unreachable owner, prior effects, changed argument, failed checkpoint, interrupted pin. Inspect order, claims, records, commits and effects, not self-report.

Update canonical callers and target contracts, relationship edges and generated views, installed packs, concept evidence, index, log, status, work-data, pipeline and harness guidance with each change. Package the continuation skill and helper together, explicitly declaring required skills and naming the pack to install if missing. The builder installs only into disposable harness homes and never runs `scripts/deploy-local-skills.py` against the real home: that script links to the checkout it runs from (`scripts/deploy-local-skills.py:53`), and a link into a removed worktree breaks and is skipped by later runs (`:135–153`). Only after pressure cases and rehearsal pass there, set `deployed: yes` for `bc-continue-work-sequence` and regenerate the public list and packs in the same change. After that change has landed and the final gate passes, and before this item's closeout records, the integrating driver runs the script from the permanent main checkout and verifies the skill in fresh sessions. If the cases fail, keep deployment held; if the installed check fails, remove the new links and keep this item open. Record either in Outcome. Keep silent installs and ordinary model invocation disabled. Run targeted checks, `python3 scripts/lint.py` and verify authorized installs in fresh sessions. Record supported behavior and limits by host privately; publish only anonymized evidence.

## Out of Scope

Dashboard editing or Save-time receipt issuance, real owner project repairs, autonomous sessions, new approval rights, distributed execution or release.
