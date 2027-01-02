# Requirements: one authorized run to the next stop

## Problem Statement

Planning surveys broadly; drains parallelize. Saved text and checkpoints prove neither authority nor effects.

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

Checked: under `concepts/`, `bc-continue-work-sequence/body/SKILL.md:9,19,26` requires explicit invocation; “The helper never dispatches anything.” After handoffs then Active, show first unfinished action, alternatives, exclusions and stop even with zero Ready. Preserve ordinary entry outside line mode; further ordinary drains need separate express scope and invocation.

### State model

One invocation to next stop. Before pin, resume, claim, dispatch and safe return recheck policy, authoritative machine/main/branch, write status, trusted installed index, whole revision, history, completed prefix/evidence, current, stop hint, frozen membership, affected diagnostics, bindings, authority. Safety overrides all rows. Installed `checkpoint.py` only, one transition per sibling lock; verify returned sequence by fresh readback. A pin proves no liveness.

| State | Runner action | Interruption or change |
| --- | --- | --- |
| Enrollment | Use verified HEAD setting plus local evidence per 384-one-machine-runs-the-line revision B, never earlier markers. Retain helper progress-history checks | Recheck on return; conflicting evidence: reconcile. Explicit standalone still requires registered authority |
| Managed | Require that prerequisite’s verified progress-only checkpoint in idle/safe: permission to save, never to act. Saved progress must permit start, claim, landing, clean exact-tip gate, closeout and release. If still refused when landed, stop with `Replanning: managed checkpoints unavailable — decides: agent`, not standalone-only delivery | Dead driver, protected or `safe`: prerequisite-supported original-run `recover` before any checkpoint; otherwise preserve status, give run, phase, evidence and recovery needed in chat. Inactivity confirmation cannot unlock |
| Run holding the checkout | Before `next`, `resume`, dispatch and an effect’s first target write and commit, match status run and manifest to this assignment’s original run. `safe` permits action only inside this line’s own pinned delivery; first pins and non-delivery target writes need `idle` | Another run in any phase, even `safe`: no pin, dispatch, stop save or commit; keep pin and work, name run and phase in chat. Its `safe` allows only `complete` of already verified effects. Standalone: use live-run evidence |
| Wrong checkout, missing reader/helper, lock, divergent history, stale read or uncertain ownership | No execution or progress; give remedy in chat | Reconcile copies, manifest, claims, files, effects. No second run, auto-repair or lock breaking |
| First unassigned action | Reassess prior stop and first ID, report old → new hint. Check full effect permission and prerequisites before `next` pins only it | Suffix changed first: reload, renew affected review. Prior manual effects: reconcile below, never invent a pin |
| Own pin or inherited current | Inherited: first prove exclusive original-run recovery; no lease. Non-delivery: explicit confirmation prior run is gone. Delivery: verify original request/holders/claims, confirming inactivity if unclear | Live or uncertain control: chat only. Missing claim, elapsed time or a saved stop proves nothing. Never reclaim Active, except a returned member below |
| Exclusive, independently verified effects | Commit or account for authorized outputs before the checkpoint. Done: `complete` once with evidence. Outstanding: recheck, `resume` exact pin immediately before action. Partial or unknown: `decision`, no replay | Verified effect dispatched before suffix edit: record unchanged protected pin on fresh revision with old `seen`, then stop before affected work for renewed review. Protected drift or uncertain/failed save: reconcile, never replay |
| Stop | With independent write authority and continuity save `blocked` for obstacles or `decision` for missing answers and text-bearing breaks; retain pin, never invent step or pin. For an Active member save (managed: in its run’s `safe`) before the commit that removes `Held by:` or adds `Replanning:`/`Waiting on owner:` | Too late for that save, no affected step, disputed identity, inaccessible proof, unsafe write or helper refusal: chat only |
| Break/end | Ordinary `next` consumes one textless break (even first, last or consecutive) or records intentional `finished`; end invocation | Changed hint, append or acknowledgment grants nothing. Ambiguous deletion or unresolved partition: clarify, never infer finish |
| Investigation report or action | Bind to exact investigation ID, ordered findings, evidence and result. Pending findings: retain pin, stop for explicit chat decision, no second investigation | On explicit return verify original report, record exact accepted IDs including none. Changed source, scope, findings or evidence: reconcile, no transferred consent |

Keep `bc-continue-work-sequence/body/SKILL.md:47–50` (“before start”, “Never resume a reported investigation”). Only verified per-step pre-start `acceptAll:true` accepts all without review; default none. An empty report requires no action. Recheck exact binding at pin, resume and completion; act only on resumed proposed IDs. Empty acceptance completes as evidenced no-op without resume. Check effects and publication authority separately. At stops name completed IDs/evidence, assignment, batch, reason or question, durable `stop.next` apart from later suffix and observed effects, and how to continue.

**Prior effects.** Replay a manual architecture review then ordinary drain without recorded progress: review → bug hunt as break text → planning command with synthetic nonportable argument. Check report, run and effects before continuing. For proven complete unassigned work offer “Already done · remove from upcoming” for reviewed author preview, not fictitious progress. Uncertain: reconcile; outstanding: normal authorization; pinned: recovery, never deletion. Require reviewed task-then-break repair and portable argument, no automatic edits or replay.

#### Command authority

Checked: `bc-continue-work-sequence`, `bc-council-find-bugs`, `bc-council-create-plan` and `bc-ready-to-done` each specify `disable-model-invocation: true` (`body/SKILL.md:4`). Preserve that, target interaction, investigation consent, safety, review, tool/version, publishing and release checks. Require hunt’s three loads (:10), creation’s council-mode and durable-subagents (:12).

At entry and before dispatch bind proof to authoritative project/checkout, stable step ID, exact command/arguments, resolved skill, reviewed order/scope and `planRevision` (not whole-file revision; `bc-setup-project/body/work-data.md:101`).

| State | Entry or runner | Retry or change |
| --- | --- | --- |
| Saved command | Only entire task text `/bc-…` (canonical supported installed skill name), optionally one ASCII space then one literal argument tail. Preserve absent versus empty, spacing, quotes and Unicode exactly; no splitting, shell or launcher | Re-resolve trusted installed target, version, host guard and dependencies. Refuse ambiguous syntax/target, shadowing, lossy expansion or changed resolution; never downgrade to prose. Expansion proves neither owner origin nor execution |
| Carry-on, planning, drain or explicit continuation without adoption | Ask once: run this line through this stop with these exact commands, if any? Show “Confirm in chat at the start” and unreceipted commands, including imported/legacy/edited. Trusted owner agreement enters guarded continuation directly even without commands, never entry again | Scope-only settles order/deferral, never launches. Preserve unaffected ordering choices on verified recovery. Explicit continuation alone cannot adopt commands; stop if unconfirmed. No repeated order prompt while facts hold |
| No answer or uncertain authority | Stop contested and trailing unplaced work; one waiting question if authorized, otherwise chat | Refresh on return. HTTP request, writer list, Boolean, Git author/message, repository bytes or agent-writable sidecar never suffice |
| Matching run answer or verified independent receipt for saved bytes | Owner invocation only within authorized continuation; no repaste or launch prompt | Progress alone: refresh revision, reconcile effects, retain matching approval. After break require new explicit run; reverify receipts, never carry answers across runs |
| Plan edit, moved/copied step, changed arguments/project/target or stale proof | Reject prior authority for new dispatch; show carried commands for fresh review. Reordering cannot adopt. A suffix-only edit leaves a pinned delivery’s later members authorized; renewed review applies from the next step | Record already-proved pin as above; stop before affected action |
| Missing pack, Pi tools, version or guard | Name required install/host; block action without fallback or execution claim | Retry only with verified support, scope, effects |

Test receipts with an independent fixture whose trusted issuer and store the agent cannot edit. Reject tampered, untrusted or inaccessible evidence; use entry instead. Keep credentials, receipts and private paths outside repositories. Receipt issuance is no prerequisite.

#### Ordered named work

Only confirmed line mode overrides survey reordering and concurrent drains (`bc-draft-to-ready/body/survey.md:12`, `bc-ready-to-done/body/source-work-items.md:17,33`).

| State | Runner action | Interruption or change |
| --- | --- | --- |
| Fixed, live or explicit subsets | Resolve full names and contracts. Live selects by folder, rank and exclusions, not eligibility. Require complete disjoint partitions. First pin, even one subset, freezes full ordered definition and names | No substitution or reselection. Changed preview, overlap, shortage, ambiguity or affected diagnostic: stop for review. Keep protected groups and suggestions |
| Plan | Named drafts in order through independent review, promotion and planner closeout. Save and preserve reasoned nonbinding partition advice | Promoted without proved closeout: recover original planner evidence or stop, never infer from folder or replan; if a build has claimed it, chat with pin until it closes. No implied Build; later delivery rechecks promotion and eligibility. Plan-only work may return to rank |
| Plan/Build admissibility | Before `next` check prospective step across subsets/batches. Refuse Build before scheduled Plan of same names, second Plan per batch or unsafe delivery, naming suffix repair for review (reorder, remove duplicate, split). Only adjacent independent builds share gate/closeout; separate deliveries at tasks, breaks, approvals/releases or closeout dependencies | Recheck before first claim and on recovery: for pinned Plan/Build (even legacy) judge only unresolved members against actual closeouts. If checks fail, continue only where serial closeouts in original planner/drain satisfy them; otherwise stop, retain pin, name handoff. Never require pinned edits or invalidate helper data |
| Member order | Always select only the first unresolved member in authored step then subset (otherwise frozen batch) order. `bc-continue-work-sequence/body/checkpoint.py:157` dispositions are not order: start only `outstanding`, stop at waiting/held/stopped, `recover` existing claims only in original workflow | Preserve positions including unreached; reconcile historical effects without replay. Start, review and land serially. Original named request and drain only, no new v1 flag; retain run/request IDs, ordered request including waits, manifest, claims, reviews, bounded replanning and parking |
| Pinned Build member returns Active without `Held by:` after deferral or hold | Once `Replanning:`, owner waits and obstacle clear, match recorded deferral or hold and claim release to the original manifest. Original drain re-enters under the same run/request IDs: managed `start` from `idle`, `protect` mutation, commit holder, `record`, `reopen`; standalone just commits holder. Only then helper `resume` returns `recover`; continue at first unlanded step | Run still open: omit `start`: restore in its `safe` (dead driver: `recover` first) where its replanning/resume rules allow, otherwise finish and release first. Unmatched record, other holder or unproved absence: chat, keep pin. No fresh drain, rebuilt step or invented claim. Repromoted draft: `resume`, then original drain claims |
| All member steps landed, exact copies proved, still Active | Original drain retains claim and manifest position pending shared gate; resolved for build selection only. Allow next independent member; never rebuild or satisfy closeout dependencies | Reverify on recovery or stop. Only after gate and actual closeout count complete |

Across batches and subsets verify actual files, unique folder, raw blockers, local and transitive prerequisites, Plan before Build and protected stops. Planning may describe internal waits; landed is not done. Check qualified waits live, even on Active recovery: registered identity, `external_dependencies_complete:true`, matching direct witnesses, all statuses done. Report name, witness, reason, next action. Reopening, cycles, missing declarations, owner waits, unresolved replanning, foreign holds, shelved/dropped work, build maps and competing claims stop affected work. No upstream pickup, unrestricted survey, ideas, unrelated drafts, issues or rank rewrite. Account for every original member, reached or not. Preserve exact-tip gate, clean-closeout and publication rules (`bc-ready-to-done/body/SKILL.md:220–221`, “Account for the original set”). Checkpoint only under the proved checkout protocol, blocking incompatible deliveries.

#### Packaging

| Packaging state | Authorized change | Failure or interruption |
| --- | --- | --- |
| Disposable builder installs only | After pressure and rehearsal pass set `bc-continue-work-sequence` `deployed: yes` and regenerate together: public list, install packs, `package.json`, README commands and status | Otherwise keep `deployed: no`. Foreign checkout links: stop before landing; run there. Never link home to temporary checkout (`scripts/deploy-local-skills.py` lines 53, 135–153) |
| Landed yes | Integrating driver alone installs from permanent main, checks fresh sessions and lint before final gate (missing link fails `scripts/lint.py` lines 445–452), then closeout | Verify interrupted install first. Failed check: rollback before gate. Failed gate: keep links through fix and regate; rollback if stopping unfixed |
| Rollback | Driver removes only newly added continuation links, lands reviewed `deployed: no` with all five regenerated | Keep item open, Install and prove unticked (untick if necessary); verify rollback, restore `deployed: yes` before reinstall. Record in Outcome |

## Testing Decisions

The builder runs live proofs headlessly on normal run models, not the pressure-test model; if unable, the driver runs them before review.

Unproven: which hosts can honor owner-only invocation. In disposable projects try Pi, Claude Code and every intended host with a harmless restricted skill, then a constrained real council path with dependencies and a one-item `bc-ready-to-done` delivery. Use exact entry confirmation, no issuance. Compare native and guarded resolution, exact tail (absent/empty, whitespace, quotes, Unicode, flags, metacharacters), shadowing and expansion without owner provenance. Capture guarded entry, command, workflow record, effects. If direct support fails, implement and retest a narrow supported-host adapter; otherwise name missing host/pack and block. Skill reads, dry runs or helper success never prove dispatch.

Extend installed-reader/helper regressions to all rows and negative receipts. Contrast combined/scope-only answers, explicit but unadopted commands, silence and post-break return. Check suffix edited after effect versus before dispatch, impossible stop writes, current-setting changes versus rolled-back progress, dead drivers (protected and `safe`) and another run’s `safe` for Plan and Build. Exercise wait/recovery before outstanding, cross-batch/subset dependencies before claim (retain helper acceptance), reversed Plan/Build, duplicate Plan and interrupted promotion. Check all five generated consumers both ways, with pack dependencies and optional missing runner. Pair blind/new pressure cases (`docs/guides/pressure-test-harness.md`): manual incident (also old workflow), no owner, unavailable runner, forged authority, edited future, interrupted pin, changed findings, live subset, stopped member returning without holder and standalone away planner. Grade actual artifacts and calls with declared dependencies only, no kernel. Separate orchestrator dry runs from live proof.

On an enabled managed disposable checkout use real v1 bytes: **Build Sign updates → `/bc-council-find-bugs` → break → Build Check downloads**. After ordinary sync the replica sees the revision but cannot run or checkpoint. Start an ordinary drain, answer one question including exact command/arguments, observe first closeout, one actual hunt, stop, no second claim. Only new explicit continuation takes the second build. Repeat with it flexible, overtaken by urgent work; without break `finished` takes neither. Share a final gate across two independent builds; recheck first landed Active member against manifest, proving no replay or premature completion; let cooperating test writers commit rank and future-line changes between landed-copy proof and next landing, verifying exact baseline reconciliation, untouched staging and protected final tip. Stop cases: no runner, unreachable owner, prior effects, changed argument, failed checkpoint, interrupted pin. Inspect order, claims, records, commits, effects, not self-report.

Alongside changes update canonical callers/targets, relationship edges, generated views, concept evidence, index, log, work-data, pipeline and harness guidance. Package skill and helper together; declare dependencies, name missing packs, never install silently. Run targeted checks and lint; verify authorized installs in fresh sessions. Record host behavior and limits privately; publish only anonymized evidence.

## Out of Scope

Dashboard editing or Save-time receipt issuance, real owner project repairs, autonomous sessions, new approval rights, distributed execution or release.
