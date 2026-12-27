# Requirements: one authorized run to the next stop

## Problem Statement

Ordinary planning surveys broadly; drains parallelize. Saved text and checkpoints prove neither authority nor effects.

## Solution

Owner decisions, 2026-12-27: execute displayed order; explicit authorship or adoption counts as owner invocation at turn. Use existing entry, installed skills, v1 progress and original run records. No session launch, scheduler or inferred consent.

## User Stories

1. Owner: decide scope and exact commands once.
2. Single-skill user: run only authorized supported commands without needing a dashboard.
3. Returning driver: recover effects without loss or repetition.
4. Planner: plan only named drafts, never start builds.
5. Owner: start, review and land in order even with shared gates.
6. Investigator: bind actions to source and consent.

## Implementation Decisions

Checked: under `concepts/`, `bc-continue-work-sequence/body/SKILL.md:9,19,26` requires explicit invocation; “The helper never dispatches anything.” After handoffs then Active, show first unfinished action, alternatives, exclusions and stop even with zero Ready. Preserve ordinary entry outside line mode. Further ordinary drains require separate express scope and invocation.

### State model

One invocation to next stop. Before pin, resume, claim, dispatch and safe return recheck policy, authoritative machine/main/branch, write status, trusted installed index, whole revision, history, completed prefix/evidence, current, stop hint, frozen membership, affected diagnostics, bindings and authority. Safety overrides all rows. Installed `checkpoint.py` only; one transition per sibling lock. Verify returned sequence against fresh readback. A pin proves no liveness.

| State | Runner action | Interruption or change |
| --- | --- | --- |
| Enrollment | Use verified HEAD setting plus local evidence per 384-one-machine-runs-the-line revision B, never earlier markers. Retain helper progress-history checks | Recheck on return; conflicting evidence → reconcile. Explicit standalone still requires registered authority |
| Managed | Require that prerequisite’s verified progress-only checkpoint in idle/safe; saved progress must permit start, claim, landing, clean exact-tip gate, closeout and release. If still refused when landed, stop this item with `Replanning: managed checkpoints unavailable — decides: agent`, not standalone-only delivery | Dead protected driver → only prerequisite-supported original-run recovery; otherwise preserve protection and hand off in chat naming run, phase, evidence and recovery needed. Inactivity confirmation cannot unlock |
| Wrong checkout, missing reader/helper, lock, divergent history, stale read or uncertain ownership | No execution or progress; name remedy and hand off in chat | Reconcile copies, manifest, claims, actual files and effects. No second run, auto-repair or lock breaking |
| First unassigned action | Reassess prior stop and actual first ID, report old → new hint. Check full effect permission and prerequisites before `next` pins only it | Suffix changed first → reload and renew affected review. Prior manual effects → reconcile as below, not an invented pin |
| Own pin or inherited current | Inherited → first prove exclusive original-run recovery; no lease. For non-delivery require explicit confirmation prior run is gone; for delivery verify original request/holders/claims and require inactivity confirmation if unclear | Live or uncertain control → chat only. Missing claim, elapsed time or a saved stop proves nothing. Never reclaim Active |
| Exclusive, independently verified effects | Done → `complete` once with evidence. Outstanding → recheck, `resume` exact pin immediately before action. Partial or unknown → `decision`, no replay | Verified effect of action dispatched before suffix edit → record unchanged protected pin against fresh revision with old `seen`, then stop before affected work for renewed review. Protected drift or uncertain/failed save → reconcile, never replay |
| Stop | With independent write authority and continuity save `blocked` for obstacles or `decision` for missing answers and text-bearing breaks; retain pin, never invent step or pin | No affected step, disputed identity, inaccessible proof, unsafe write or helper refusal → chat only |
| Break/end | Ordinary `next` consumes one textless break (even first, last or consecutive) or records intentional `finished`; end invocation | Changed hint, append or acknowledgment grants nothing. Ambiguous deletion or unresolved partition → clarify, never infer finish |
| Investigation report or action | Bind to exact investigation ID, ordered findings, evidence and result. Default pending findings → retain pin and stop for explicit chat decision, not a second investigation | On explicit return verify original report, record exact accepted IDs including none. Changed source, scope, findings or evidence → reconcile, no transferred consent |

Keep `bc-continue-work-sequence/body/SKILL.md:47–50` (“before start”, “Never resume a reported investigation”). Only verified per-step pre-start `acceptAll:true` may accept all without review; otherwise none by default. An empty report requires no action. Recheck exact binding at pin, resume and completion; only the resumed proposed IDs may be acted on. Empty acceptance completes as evidenced no-op without resume. Check actual effects and separate publication authority. At stops name completed IDs/evidence, assignment, batch, reason or question, durable `stop.next` separately from later suffix and observed effects, and how to continue.

**Prior effects.** Replay a manual architecture review followed by an ordinary drain with no recorded progress: review → bug hunt as break text → planning command with synthetic nonportable argument. Check report, durable run and actual effects before any continuation. For proven complete unassigned work offer “Already done · remove from upcoming” for reviewed author preview, not fictitious progress. Uncertain → reconcile; outstanding → normal authorization. Pinned → recovery, never deletion. Require reviewed task-then-break repair and portable argument, no automatic edits or replay.

#### Command authority

Checked: `bc-continue-work-sequence`, `bc-council-find-bugs`, `bc-council-create-plan` and `bc-ready-to-done` each specify `disable-model-invocation: true` (`body/SKILL.md:4`). Preserve that, target interaction, investigation consent, safety, review, tool/version, publishing and release checks. Require hunt’s three loads (:10) and creation’s council-mode and durable-subagents (:12).

At entry and before dispatch bind proof to authoritative project/checkout, stable step ID, exact command/arguments, resolved skill, reviewed order/scope and `planRevision` (not whole-file revision; `bc-setup-project/body/work-data.md:101`).

| State | Entry or runner | Retry or change |
| --- | --- | --- |
| Saved command | Only entire task text `/bc-…` (slash plus canonical supported installed skill name, e.g. `/bc-council-find-bugs`), optionally one ASCII space then one literal argument tail. Preserve absence versus empty, spacing, quotes and Unicode exactly; no splitting, shell or general launcher | Re-resolve trusted installed target, version, host guard and dependencies. Refuse ambiguous syntax/target, shadowing, lossy expansion or changed resolution; never downgrade to prose. Host expansion proves neither owner origin nor execution |
| Carry-on, planning, drain or explicit continuation without adoption | Ask once: run this line through this stop with these exact commands, if any? Show “Confirm in chat at the start” and unreceipted commands including imported/legacy/edited text. Trusted owner agreement enters guarded continuation directly even without commands; never return to entry | Scope-only settles order/deferral without agreeing to run; never launch. Preserve unaffected ordering choices on verified recovery. Explicit continuation alone cannot adopt commands; stop if unconfirmed. No repeated order prompt while facts hold |
| No answer or uncertain authority | Stop contested and trailing unplaced work; one authorized waiting question if allowed, otherwise chat | Refresh on return. HTTP request, writer list, Boolean, Git author/message, repository bytes or agent-writable sidecar never suffice |
| Matching run answer or verified independent receipt for saved bytes | Owner invocation only within authorized continuation; no repaste or launch prompt | Progress alone → refresh revision, reconcile effects, retain matching approval. After break require new explicit run; reverify receipts, never reuse run answer across runs |
| Plan edit, moved/copied step, changed arguments/project/target or stale proof | Reject prior authority for new dispatch; show carried commands for fresh review. Reordering cannot adopt | Record already-proved pin as above; stop before affected action |
| Missing pack, Pi tools, version or guard | Name required install/host; block affected action without fallback or execution claim | Retry only with verified support, scope and effects |

Test receipt verification with an independent fixture whose trusted issuer and store the ordinary agent cannot edit. Reject tampering, untrusted or inaccessible evidence; use the entry route instead. Keep real credentials, receipts and private paths outside repositories. Receipt issuance is not a prerequisite.

#### Ordered named work

Override survey reordering and concurrent drains only in confirmed line mode (`bc-draft-to-ready/body/survey.md:12`, `bc-ready-to-done/body/source-work-items.md:17,33`).

| State | Runner action | Interruption or change |
| --- | --- | --- |
| Fixed, live or explicit subsets | Resolve exact full names and contracts. Live selects by folder, rank and exclusions, not eligibility. Require complete disjoint partitions. Freeze full ordered definition and names on first pin, even one subset | No substitution or reselection. Changed preview, overlap, shortage, ambiguity or affected diagnostic → stop for review. Keep protected groups and suggestions |
| Plan | Named drafts in order through independent review, promotion and planner closeout. Save reasoned nonbinding partition advice. Preserve advice | Promoted without proved closeout → recover original planner evidence or stop, never infer from folder or replan. No implied Build; later authorized delivery rechecks promotion and eligibility. Plan-only work may return to rank |
| Plan/Build admissibility | Before `next` check prospective step across subsets/batches. Refuse Build before scheduled Plan of same names, second Plan per batch or unsafe delivery; name reviewed suffix repair (reorder, remove duplicate, split). Only adjacent independent builds share gate/closeout; separate deliveries at tasks, breaks, approvals/releases or closeout dependencies | Recheck before first claim and on recovery. Pinned Plan/Build (even legacy): judge only unresolved members against actual closeouts. If checks fail, continue only where separate serial closeouts in original planner/drain satisfy them; otherwise stop, retain pin and name handoff. Never require pinned edits or invalidate helper data |
| Member order | Runner selects only first unresolved member initially and after every result in authored step then subset-list (otherwise frozen batch) order. `bc-continue-work-sequence/body/checkpoint.py:157` dispositions are not order: start only `outstanding`, stop at waiting/held/stopped, `recover` existing claim only in original workflow | Preserve positions including unreached; reconcile historical effects without replay. Start, review and land serially. Original named request only, no new v1 flag. Resume original drain only; retain run/request IDs, ordered request including waits, manifest, claims, reviews, bounded replanning and parking |
| All member steps landed, exact copies proved, still Active | Original drain retains claim and manifest position pending shared gate; resolved for build selection only. Allow next independent member, never rebuild or satisfy closeout dependency | Reverify on recovery or stop. Only after gate and actual closeout count complete |

Verify actual item files, unique folder, raw blockers, local and transitive prerequisites, across batches and subsets, Plan before Build and protected stops. Planning may describe internal waits; a landed prerequisite is not done. Check qualified waits live: registered identity, `external_dependencies_complete:true`, matching direct witnesses and all statuses done even on Active recovery. Report name, witness, reason and next action. Reopening, cycles, missing declarations, owner waits, unresolved replanning, foreign holds, shelf, dropped work, maps for build and competing claims stop affected work. No upstream pickup, unrestricted survey, ideas, unrelated drafts, issues or rank rewrite. Account for each original member including not reached. Preserve exact-tip gates, clean closeout and publication rules (`bc-ready-to-done/body/SKILL.md:220–221`, “Account for the original set”). Checkpoint only under the proved checkout protocol; block incompatible deliveries.

#### Packaging

| Packaging state | Authorized change | Failure or interruption |
| --- | --- | --- |
| Disposable builder installs only | After pressure and rehearsal pass set `bc-continue-work-sequence` `deployed: yes` and regenerate together: public list, install packs, `package.json`, README commands and status | Otherwise keep `deployed: no`. Foreign checkout links → stop before landing; run item there. Never link home to temporary checkout (`scripts/deploy-local-skills.py` lines 53, 135–153) |
| Landed yes | Integrating driver alone installs from permanent main, checks fresh sessions and lint before final gate (missing link fails `scripts/lint.py` lines 445–452), then closeout | Verify interrupted install before proceeding. Failed check → rollback before gate. Failed gate → retain links through fix and regate; rollback if stopping unfixed |
| Rollback | Driver removes only newly added continuation links, lands reviewed `deployed: no` regenerating all five outputs above | Keep item open and Install and prove unticked (untick if necessary); verify rollback, restore `deployed: yes` before reinstall. Record result in Outcome |

## Testing Decisions

The builder runs live proofs headlessly on the run’s normal models, not the pressure-test model. If unable, hand the diff back to the driver to run those proofs before review.

Unproven: which hosts can honor owner-only invocation. In disposable projects try Pi, Claude Code and every intended host with a harmless restricted skill then a constrained real supported council path with dependencies and a one-item disposable delivery through `bc-ready-to-done`. Use exact entry confirmation without issuance. Compare native and guarded resolution, exact tail (absent/empty, whitespace, quotes, Unicode, flags, metacharacters), shadowing and expansion without owner provenance. Capture actual guarded entry, resolved command, workflow record and effects. If direct support fails, implement and retest a narrowly scoped supported-host adapter; otherwise identify missing host/pack and block. Never infer dispatch from reading a skill, a dry run or helper success.

Extend installed-reader/helper regressions across all rows and negative receipt vectors. Contrast combined/scope-only answers, explicit but unadopted commands, silence and post-break return. Check edited suffix after effect versus before dispatch, impossible stop writes, current-setting changes versus rolled-back progress and dead protected drivers. Exercise wait/recovery before outstanding, cross-batch/subset dependencies before claim (retain helper acceptance), reversed Plan/Build, duplicate Plan and interrupted promotion. Check all five generated consumers both ways, including pack dependencies and optional missing runner. Pair blind/new pressure cases under `docs/guides/pressure-test-harness.md`: manual incident (also old workflow), no owner, unavailable runner, forged authority, edited future, interrupted pin, changed findings, live subset, stopped member and standalone away planner. Grade actual artifacts and calls with declared dependencies only, no kernel. Dry-run orchestrators separately from live proof.

On an enabled managed disposable authoritative checkout use real v1 bytes: **Build Sign updates → `/bc-council-find-bugs` → break → Build Check downloads**. After ordinary sync prove the replica sees the revision but cannot run or checkpoint. Start an ordinary drain, answer one concrete question including exact command/arguments, observe first closeout then one actual hunt, stop and no second claim. Only a new explicit continuation takes the second build. Repeat with that build flexible and overtaken by urgent work; without break show `finished` takes neither. Separately share a final gate across two independent builds; recheck first landed Active member against manifest and prove no replay or premature completion; allow rank and future-line commits between landed-copy proof and next landing via cooperating test writers, verify exact baseline reconciliation, untouched staging and protected final tip. Repeat stop cases: no runner, unreachable owner, prior effects, changed argument, failed checkpoint, interrupted pin. Inspect order, claims, records, commits and effects, not self-report.

Update canonical callers/targets, relationship edges and generated views, concept evidence, index, log, work-data, pipeline and harness guidance alongside changes. Package skill and helper together; declare dependencies and name missing pack. No silent install. Run targeted checks and lint; verify authorized installs in fresh sessions. Record supported behavior and limits by host privately; publish only anonymized evidence.

## Out of Scope

Dashboard editing or Save-time receipt issuance, real owner project repairs, autonomous sessions, new approval rights, distributed execution or release.
