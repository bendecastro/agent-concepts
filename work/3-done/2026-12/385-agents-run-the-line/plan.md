# Follow the confirmed line in order and stop where it ends

Why: Discovering a line is not enough if the owner must launch each command again, builds race ahead or an interrupted action runs twice.
Done when: A fresh installed run uses one entry answer, follows exact named work, demonstrates real owner-equivalent command dispatch and stops at the first break or saved end. Recovery never guesses an effect.
Stage: now
Blocked by: 382-breaks-never-hide-work, 383-agents-ask-about-the-line, 384-one-machine-runs-the-line
Kind: feature
Source: bc-council-create-plan
Changes UI: The entry choice confirms exact command arguments; stops name what ran, what remains and how to continue.
Planned: bc-draft-to-ready 2026-12-27
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: make saved order binding without a general launcher → one guarded handoff into existing skills and one checkpoint at a time
Plan review: approved 2026-12-28 by bc-drain-reviewer (pi · anthropic/claude-opus-5-6:high), check of replan 2, no findings
Rounds: 15 blocking reviews, 2 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · anthropic/claude-opus-5-6:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Who else runs this: a standalone package plans only its named drafts without dashboard receipts; an issue-only service with no line keeps its normal drain.

## Steps

- [x] **Review the state model.** Blocked by: nothing. Stories 1–6. Have a fresh reviewer other than the planner challenge [the tables](requirements.md#state-model), including prior manual effects, receipt replay, stale pins and mid-delivery changes. Verify the landed managed checkpoint and recovery interface first; if checkpoints remain refused, stop with `Replanning: managed checkpoints unavailable — decides: agent`.
  Done when: the independent reviewer approves states, orderings, host/version pairings and stop outcomes.
  Out of scope: implementation or substituting plan review.
  Notes:
  Review: changes requested by bc-drain-reviewer 2026-12-28
  Review: approved by bc-drain-reviewer 2026-12-28
  Gate: pass no code gate needed at 4af93c82 2026-12-28

- [x] **Find the guarded invocation path.** Blocked by: Review the state model. Stories 1–3. Run the [host trial](requirements.md#testing-decisions) with a harmless restricted skill then a constrained real council path and a one-item disposable delivery. Record resolution, tools, evidence and capability per intended host.
  Done when: each host has demonstrated guarded dispatch, a specific adapter to prove, or a named refusal. A checkpoint or dry run alone fails this test.
  Out of scope: changing global invocation flags, real owner work, privileged services or dashboard issuance.
  Notes: Pi and Codex each have a specific adapter to prove; Claude Code and OpenCode stay refused until tried. Results: `concepts/bc-continue-work-sequence/tests/guarded-invocation-results-2026-12-28.md`.
  Review: changes requested by bc-drain-reviewer 2026-12-28
  Review: changes requested by bc-drain-reviewer 2026-12-28
  Review: approved by bc-drain-reviewer (Spec) 2026-12-28
  Review: approved by bc-drain-reviewer (Standards) 2026-12-28
  Gate: pass lint and index check, evidence only, at 04540b2a 2026-12-28

- [x] **Continue and recover one assignment.** Blocked by: Review the state model, Find the guarded invocation path. Stories 1, 3, 6. Connect the entry result to explicit continuation. Implement the transition and effect rules for tasks, breaks, investigations and source-bound actions. Keep unproved action paths blocked.
  Done when: installed-reader/helper tests show exactly one first pin or stop, chat-only fallback when unwritable, one-way entry, current enrollment with full progress checks, protected recovery or named handoff, old acknowledgment for suffix edits mid-action or after effect, renewed review before affected dispatch, bound consent and no replay after interrupted effects, uncertain checkpoints or divergence. With an unrelated drain live in `safe`, a Plan-first and a Build-first line each get no pin, dispatch or stop save, and chat names that run and phase; the same drain starting after a Plan or task pin stops the commit and keeps the pin. A driver that died in `safe` is recovered before any checkpoint. A task’s own uncommitted output is committed or accounted for before `complete`.
  Out of scope: arbitrary command execution, a new progress format or lease.
  Review: approved by bc-drain-reviewer (Spec) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: approved by bc-drain-reviewer (Standards) 2026-12-28
  Review: approved by bc-drain-reviewer (Spec) 2026-12-28
  Gate: pass targeted tests on macOS, lint and index check at 7c32a07f 2026-12-28

- [x] **Dispatch only the confirmed command.** Blocked by: Review the state model, Find the guarded invocation path, Continue and recover one assignment. Stories 1–3. Implement the proved host route or narrowly scoped adapter, including target-skill guards. Prove exact entry confirmation first, then the independent receipt-verifier fixture.
  Done when: a constrained actual workflow runs once without repasting. Exact literal arguments survive; ambiguous targets, expansion alone, negative authority cases and unsupported hosts stop; the receipt fixture accepts only matching trusted evidence. Contrast agreement to run with order/deferral alone on segments with and without commands. No second ordering or launch prompt.
  Out of scope: receipt issuance, shell fallback, new hardware or relaxing command-specific interaction.
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: approved by bc-drain-reviewer (Standards) 2026-12-28
  Review: approved by bc-drain-reviewer (Spec) 2026-12-28
  Gate: pass targeted tests on macOS, lint and index check at 3775823d 2026-12-28

- [x] **Plan only the ordered drafts.** Blocked by: Review the state model, Find the guarded invocation path, Continue and recover one assignment. Stories 3, 4. Apply exact batch membership, freezing, evidence and order checks to the helper and named planner through planner closeout.
  Done when: fixed and live runs retain exact order across rank changes and save valid advice. Before `next`, blocked, duplicate or reversed Plan/Build names an editable repair without pinning. For newly blocked or legacy pins, recheck before first claim and on recovery: only unresolved drafts proceed in order against actual closeouts in the original planner, separately if necessary; otherwise retain pin and name handoff, never request a pinned edit. Missing or held members, duplicate Plan, reversed stage order and unproved planner closeout cannot advance. Another run found just before promotion leaves it uncommitted; a promoted draft already claimed by a build keeps the pin until that build closes. Planning alone makes no build claim.
  Out of scope: survey edits, changing default rank or authoring a delivery.
  Notes: from the review of “Continue and recover one assignment”: on a managed checkout ordinary planning passes entry at `idle`, but nothing tells the planner to inspect again before its first write and before its commit. Cover it here.
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: approved by bc-drain-reviewer (Spec) 2026-12-28
  Review: approved by bc-drain-reviewer (Standards) 2026-12-28
  Gate: pass targeted tests on macOS, lint and index check at caf87fc5 2026-12-28

- [x] **Deliver without overtaking.** Blocked by: Review the state model, Find the guarded invocation path, Continue and recover one assignment, Plan only the ordered drafts. Stories 3–5. Apply named limits through selection, review, landing, original-run recovery and a stopped member’s return. Reconcile the texts that forbid that return: `bc-continue-work-sequence/body/SKILL.md` (“Never reclaim active work”) and `bc-ready-to-done/body/resume.md` (“do not adopt or restore it on resume”, meant for unpublished claims). Test separate closeouts on real disposable targets.
  Done when: traces show serial claims and reviews, ordered landings, exact-tip evidence and accounting for every member, including unreached members after a stop. Unsafe groups across subsets or batches stop before `next` with an editable repair. Before first claim and on recovery test changed blockers and legacy pins: retain pin, judge unresolved members against real closeouts, continue serially in original drain with separate closeouts where needed and possible (B proceeds once A closes, `test_same_delivery_waits_for_closeout`), otherwise stop and name handoff without asking for a split. Extend `test_claim_and_recovery` and the managed progress tests: a member deferred and one held for replanning each save their stop while the holder stands, then lose it and the run is released; helper `resume` refuses until the original run has started again, committed the holder and reopened (standalone: only the holder commit), then returns `recover`. Also cover a stop too late to save, a run still open, a driver that dies between `start` and the holder commit, another holder or no matching record (chat, pin kept), and a suffix-only line save that does not stop the next member. No overtaking waits or recoveries, no replay of unknown effects.
  Out of scope: changing ordinary drain parallelism, building upstream items or silently splitting an authored group.
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: approved by bc-drain-reviewer (Standards) 2026-12-28
  Review: approved by bc-drain-reviewer (Spec) 2026-12-28
  Gate: pass targeted tests on macOS, lint and index check at 24b4f1c4 2026-12-28

- [x] **Close out a shared gate.** Blocked by: Review the state model, Deliver without overtaking. Stories 3–5. Share final gate, closeout and permitted publication only for adjacent independent builds in one authorized delivery. Run the shared-gate rehearsal in [Requirements](requirements.md#testing-decisions).
  Done when: intervening rank and line commits reconcile without touching staging, proved landed Active members allow only independent successors without replay or early completion, the final gate checks the protected exact tip and required boundaries force separate deliveries.
  Out of scope: combining distinct deliveries or changing publication rights.
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: approved by bc-drain-reviewer (Standards) 2026-12-28
  Review: approved by bc-drain-reviewer (Spec) 2026-12-28
  Gate: pass targeted tests on macOS, lint and index check at 147cc0fc 2026-12-28

- [x] **Rehearse the installed line.** Blocked by: Review the state model, Find the guarded invocation path, Dispatch only the confirmed command, Plan only the ordered drafts, Close out a shared gate. Stories 1–6. Run the combined rehearsal and paired pressure cases on disposable installs. If they pass, set `deployed: yes` and regenerate the public list, install packs, `package.json`, README commands and status in the same change, as [Requirements](requirements.md) says; never install into the real home.
  Done when: actual artifacts show one scope question, one dispatch, first closeout before the hunt, no claim across the break or end and exclusive recovery. Verify all five consumers on deployment and rollback in disposable copies. Publish only verified capabilities; missing real dispatch blocks execution readiness. Lint in the worktree shows no error; a missing-link warning is expected until the next step. If a case still fails, keep `deployed: no` and stop the item with `Replanning: <case> — decides: agent`.
  Out of scope: the real install, dashboard rollout, owner data repair, deployment by assumption or release.
  Notes: include a run agreed only through a step that comes before the next break: it must end there. Entry and continuation pages ship together.
  Review: changes requested by bc-drain-reviewer (Spec) 2026-12-28
  Review: changes requested by bc-drain-reviewer (Standards) 2026-12-28
  Review: approved by bc-drain-reviewer (Spec) 2026-12-28
  Review: approved by bc-drain-reviewer (Standards) 2026-12-28
  Gate: pass targeted tests on macOS, lint and index check at 56965ed2 2026-12-28

- [x] **Install and prove.** Blocked by: Review the state model, Rehearse the installed line. Stories 1–6. Driver-run, no builder, straight after the previous step lands and before the batch's final gate. From the permanent main checkout run `python3 scripts/deploy-local-skills.py`, then check the installed skill in fresh sessions of each supported host on disposable projects, then run `python3 scripts/lint.py`. Tick this step in its own commit before the final gate.
  Done when: the links resolve to the main checkout, each supported host finds the skill and refuses to start it without the owner, and lint reports no error and no missing-link warning. The batch's one full gate then runs on that exact tree. On a failed check, follow the rollback in [Requirements](requirements.md) before any gate.
  Out of scope: repeating the rehearsals, running a real project's line, or releasing.
  Review: changes requested by bc-drain-reviewer (Spec, Standards) 2026-12-28
  Review: approved by bc-drain-reviewer (Spec, Standards) 2026-12-28
  Gate: pass fresh sessions on Pi, Codex and Claude Code, lint and index check at 117af214 2026-12-28
  Gate: pass scripts/gate at 3d835708 2026-12-28

## Notes

The planner and drain may be building themselves. Use disposable installed copies, freeze paired inputs, serialize shared helper/body edits and reread changes after landing. Keep script-driven pressure dry runs separate from live disposable proofs. No dependency on a dashboard issuer: the exact entry route must work alone.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review (1–3 min each) | 8 initial | Model and seven step results | Review consumers with producer | Inspect existing traces |
| Host trials (unknown) | 2 passes per intended host | Probe and candidate or refusal | Harmless skill, supported council and one-item delivery | Prepare negative cases |
| Pressure (under 3 min 23 s for five dry runs) | 21 initial | Ten blind/new pairs plus old incident arm | Freeze installed bodies per pair | Grade completed rows |
| Disposable real rehearsals (unknown) | 4 positive paths plus 6 stop variants | Break/return, flexible, end (step 8), shared gate (step 7); isolate refusal causes | Reuse checked fixtures, not prior approvals | Check independent evidence |
| Installed check (unknown) | 1 per supported host | Each host reads the links itself | All hosts after one install | Prepare closeout notes |
| Local full gate (about 7 min) | 1 | Integration tree | Share compatible changes | Prepare support matrix |

## Replan notes

### 2026-12-27

- Trigger: two blocking plan reviews in a row, both on the real install of `bc-continue-work-sequence`. The first: an install run from a builder's temporary worktree leaves links that break when that worktree is removed. The second, after the correction: with `deployed: yes` landed and the install held until after the final gate, `scripts/lint.py` finds no link and the gate fails before the install may run; a failed installed check would leave `deployed: yes` without a link; and a tick after the gate is not an allowed closeout record.
- Outcome each must reach: links point only to the permanent main checkout; the final gate runs on a tree whose `deployed:` value matches the installed links; a failed installed check returns `deployed:` to `no` before the gate; nothing outside the allowed closeout records changes after the gate.
- Owner decision, 2026-12-27: keep the install here as its own last step, in the order that shipped 333-council-create-plan-skill: land, install from the main checkout, check in fresh sessions, final gate, closeout.
- Changed: the rehearsal step now ends with `deployed: yes` and no real install; a new last step installs and checks; its Schedule row and the packaging paragraph of `requirements.md` follow that order. The other steps stand.

### 2026-12-27 — Pre-build contract audit

Trigger: the audit found cases where valid helper data did not establish execution order, authority or recovery. Agent correction, not another blocking review or replan. Previous Plan review: approved 2026-12-27 by round-3-reviewer (pi · anthropic/claude-sonnet-5-6:medium), after the replan the owner chose; both earlier blocking findings closed, four small notes applied

- **Ordered named work → Deliver / Close out:** (1) proved landed Active waits for the shared gate, never rebuilds or clears dependencies; (2) first unresolved authored position outranks helper buckets, including waits and recovery; (3) refuse unsafe groups across subsets/batches before claim without invalidating existing data. `bc-continue-work-sequence/tests/test_checkpoint.py::test_same_delivery_waits_for_closeout` returns `waiting` within one delivery; `bc-ready-to-done/body/SKILL.md` requires “exact landed copy checks” before the next step.
- **Command authority → Continue / Dispatch:** (4) distinguish combined adoption from scope alone, explicit continuation, silence and new runs after breaks (`bc-handoff/body/work-entry.md`: “Confirmation here settles scope only”); (5) require canonical target and lossless literal tail, not host expansion (Pi `_expandSkillCommand` trims arguments); (6) record verified effects with old `seen` before stopping for changed scope (`bc-setup-project/body/work-data.md`: “Keep the old `seen`”).
- **Ordered named work → Plan:** (7) enforce stage order, reject duplicate Plan and recover unproved promotion; `bc-continue-work-sequence/body/checkpoint.py` keys `suggestions` by batch, not step.
- **State model → Review / Continue:** (8) chat only when no valid stop write (`checkpoint.py`: “no affected step”); (9) dead protected driver needs supported recovery or named handoff; (10) owner chose current setting plus local evidence, not marker history; retain `checkpoint.py::history` (“completed history diverged”). Rejected designing nested locks and crash transactions here: 384-one-machine-runs-the-line owns recovery. Its protection candidate’s `bc-ready-to-done/body/checkout-coordination.md` says managed checkpoints “are always refused for now”; if still true at landing, replan rather than ship standalone only.
- **Packaging → Rehearse / Install:** (11) pair deployment and rollback across list, packs, Pi manifest, README commands and status (`scripts/pi_package.py`, `scripts/tests/test_install_packs.py` (`test_readme_all_skills_commands_match_public_listing`), `scripts/lint.py`). Extend existing checks and rehearsals, no additional runs.

Run 20261227T202039Z-one-machine, dispatch 11 (plan check), rejected candidate sha256 15eb148200f3364bc473dc6c6b59d62775b828795d13c3dc3b92fedbfc4b1c0e.
- Repair came too late for immutable pins: check before `next`, then recheck unresolved Plan/Build members for serial recovery or handoff.
- Command-free agreement was ambiguous: contrast assent to run through the stop with order alone, with and without commands.
- Also cover suffix edits during dispatch and require managed progress compatibility from start through release.
- Dispatch 13 approved the corrected candidate (diff sha256 `91e27058efc21b3b8519dd3a5009909508546ddf52d58ea25185b60ab4259558`), no findings.

### 2026-12-28 — Replan 2, returning members and other runs

Request 20261227T202039Z-one-machine, dispatch 56. Trigger: the step “Review the state model” was blocked (blocking review 4; `review-packet/385/model-1/verdict.json` in the run folder), judged on the unlanded saved-progress candidate of 384-one-machine-runs-the-line. The plan approval of 2026-12-27 (dispatch 13) no longer applies. Agent decisions by the driver; no owner choice.

Findings, outcomes and places:

- **A returned member had no way back.** A deferral or hold leaves a pinned Build in work-active without `Held by:` and releases the run; `checkpoint.py` `check_member` then refuses `blocked`, `decision` and `resume`. Now: save the stop first, or hand off in chat with the pin kept; on return the original run starts again, restores its holder and reopens before helper `resume`. In rows Stop, Own pin and the new “Pinned Build member returns Active”; Deliver step; stopped-member pressure case.
- **Another run's `safe` read as permission.** `checkpoint_lock` accepts any live `safe` run. Now a new row, “Run holding the checkout”, compares run and manifest before `next`, `resume`, dispatch, first target write and commit. In Continue and Plan steps and the regression list.
- **Three notes:** suffix-only edit and later members (row “Plan edit”, Deliver); outputs accounted for before the checkpoint (row “Exclusive, independently verified effects”, Continue); driver dead in `safe` (row Managed, Continue).

What tells the missed cases apart: earlier rounds listed situations. This time every folder and holder combination that `check_member` accepts or refuses, and every reading of “idle/safe”, was compared with the rows.

Sibling search, returning members (state → order → outcome):

- Active, holder kept, but `Replanning:` or `Waiting on owner:` added → the index reports that state instead of `held`, so stop and resume are both refused. New: save before that commit; return only once the line is cleared.
- Active, no holder, run still open (approved replan in the same drain, or driver died before release) → `start` is refused because the run is not idle. New: restore in its own `safe`, after `recover` if needed, or finish and release first.
- Run started again, driver dies before or after the holder commit → `recover` the original run, with `interrupted:"record"` if the commit has no result; then continue. Row Managed, Deliver tests.
- Stop after an earlier landing → `safe` still allows the save while the holder stands; from the final gate on there is no way back to `safe`, so chat only. This narrows the review's “after any landing”.
- Active with another holder, or no matching deferral record → chat, pin kept, never reclaimed.
- Any other local holder in work-active → `start` is refused; chat, pin kept.
- Parked draft → the stop can still be saved; after promotion `resume` returns `outstanding`, then the original drain starts and claims. Ready without a claim → same. Ready or draft with a holder → competing claim, stop. Done → counted once with closeout evidence. Shelved, dropped or missing → existing named-work rules stop it.
- Plan member draft or ready → existing promotion rules. Plan member promoted and then claimed by a build → helper refuses the planning pin while Active. New: chat, pin kept until that build closes; done still needs planner closeout evidence.
- Task, investigation and finding actions have no member or holder → existing inactivity, effect and binding rules suffice.

Sibling search, “idle/safe” as permission:

- First pin of any kind, including Build → no original run exists yet, so `idle` only.
- Plan, task, filing or finding action pinned in `idle`, then another drain starts → recheck before the first target write and the commit; keep the work, no commit.
- Between two serial closeouts, or between `next` and `start` → another run may take the checkout; pin kept, chat.
- Break, `finished` and stop saves in another run's `safe` → not saved, chat.
- `complete` of an effect verified before that run started → allowed in its `safe`: it moves neither HEAD nor status, and refusing it would only invite a replay.
- Protected phases → helper already refuses. Standalone has no status → judge by manifests, claims, worktrees and live sessions.

Every case works with the calls 384-one-machine-runs-the-line has now; none is missing. The driver rechecks this if its landed text differs. No step, dependency, stored format or Schedule count changed; repeated reviews are outside the initial counts. Other prose in `requirements.md` was shortened to make room, without dropping a rule.

Dispatch 57 approved this revision (diff sha256 `b2b6dfed46ac7a246a076e6ffdf7f11955bf111c08792e3d48f130c154de92a8`), no findings, after running both returns through disposable repositories. Two notes for the Deliver builder: reacquire a released remote claim before restoring the holder, and also reconcile “Mark the unit ineligible for the rest of this run” in `bc-ready-to-done/body/SKILL.md`.

## Outcome

### Landed 2026-12-28

With one yes, an agent works through a project's saved line up to the next break or an earlier step you name. The skill is `/bc-continue-work-sequence`; asking to carry on, plan or drain offers the same run.

- **Continue and recover** (`279ec2d0`, `3775823d`): one step at a time, and after a crash it carries on from the records or stops; it never guesses an effect.
- **Saved commands** (`caf87fc5`): starts a council saved on the line, on Pi and Codex, only when it matches what the owner confirmed. Anything else is refused by name.
- **Planning** (`e5af6d4e`, `24b4f1c4`): plans exactly the named drafts, in order.
- **Delivery** (`147cc0fc`): builds a batch in its own order and saves its place when an item stops, returns or changes rank.
- **Shared gate** (`56965ed2`): independent items in a batch can share one final test run.
- **Installed** (`117af214`): four real runs on a copied or linked install passed: break and return, saved end, an earlier step than the break, and recovery after a killed driver. The real install was then checked in fresh Pi, Codex and Claude Code sessions.

GPT-6.3 Astra built the Continue and Dispatch steps; Opus 5.6 built from the planning step on.

Known limits: complete runs were tried on Pi only, with builds, breaks and a stand-in for the council. Planning had a scripted review; investigations and accepted fixes were tried only up to the saved decision. A crash during a build or landing and a flexible step were not tried. Trials show better stops and returns, not that overtaking is impossible, and an in-run replan was fully recorded in one of four trials. A project without the setup's entry rules is not protected: there Pi did a saved task without asking. No real project has its line switched on yet.

Spent: 9h 26m active, 103.1M tokens, $92.18 (estimated; pi 37 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
