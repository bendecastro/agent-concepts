# Plans fix the deal, not the route

Why: In a 2026-12-11 drain of a browser-extension project, item 291's cutover step covered 12 of 16 stories. Its plan review said "The cutover step is too large to land safely". The planner still kept one step so `main` never showed half of each model, and the driver improvised eight build tranches that no skill describes. The skills give no sanctioned way to build a must-switch-together change in worker-sized parts, no "too big" return for builders, and no rule for when a builder may try alternatives. The owner wants a planning approach for any codebase: plans fix outcomes and protections, builders choose the route from what the real code shows, steps adapt to measurements, and short bounded trials of the deciding part settle what cannot be known upfront.
Done when: after a read-only measurement and a baseline replay against today's skills, every gap that reproduces has a rule change in the owning concept (planning, slicing, pipeline driver, code review). Each change holds its pressure test against today's text, including a routine control case where the right answer is no trial and no split. Gaps that do not reproduce are dropped with the evidence.
Stage: next
Blocked by: nothing
Kind: improvement
Source: advisor council (astra, fable, neon; two passes) on the owner's planning prompt, 2026-12-12; owner chose the recommended answer to all four open questions the same day
Planned: bc-plan-to-pipeline 2026-12-12
Planned by: pi · gpt-6.3-astra
Plan review: independent fix-verifier cleared outstanding blockers after two reviews
Rounds: 4 blocking reviews, 2 replans
Held by: pi 01a268dd since 2026-12-12 07:08 UTC
Dependencies: none new
Who else runs this: a backend service team whose schema migration must switch on at once (dark launch is cheap there); a solo developer's small CLI where nothing ever needs splitting (every new rule must cost nothing there).

## Notes

[Requirements](requirements.md) records the decisions. A packet is one builder assignment, not another claim, release or completed step. The slices below each test one decision at its real handoff. Keep the current text for anything the baseline handles. Document omissions; if nothing fails, stop after the evidence. No separate tracker. Trace both chains through their component skills, templates, dispatch packets and fresh reviewer inputs. Test what each role receives, not a convenient combination of all instructions. Serialize edits to shared planning/review text (safe switch and outcomes) and shared builder packets (recovery and evidence).

Sample the driver's local `${XDG_STATE_HOME:-$HOME/.local/state}/bc-drain/runs/*/manifest.md` dated Dec 8–11, 2026 and adjacent step packets at a fixed cutoff. Report only anonymized aggregates. Four means rework rounds on one step, not a minimum sample. Report zero or unavailable records honestly and continue with synthetic replays; do not require private source checkouts.

For orchestration, grade a dry-run `plan.md` only, including a fixed partial builder return and restart snapshot. Launch nothing from consumers. Inspect packet delivery separately and test the builder's actions in isolation; the first real use is the live check.

## Steps

- [x] **Review the state model.** Blocked by: nothing. Stories: recovery. Done when an independent reviewer checks the interruption histories in the requirements against the state table and approves their expected outcomes. Out of scope: changing runtime rules.
  Review: changes requested by independent state reviewer 2026-12-12
  Review: changes requested by state re-reviewer 2026-12-12
  Review: approved by independent invariant reviewer 2026-12-12
  Walkthrough: a proven landing prevents replay; missing handoff proof blocks reuse before or after staging and snapshot. Matching proof plus stopped writer permits normal handoff. This checks expected outcomes, not runtime behaviour.
- [ ] **Establish the baseline.** Blocked by: Review the state model. Stories: all. Done when blind current-instruction replays identify which failures below to pursue and the dated sample either reports identifiable steps, recorded splits and steps with four or more rework rounds by cause, or documents unavailable records. Freeze cases and outcome checks first. Out of scope: changing instructions or extrapolating missing history.
- [ ] **Plan a safe switch.** Blocked by: Review the state model, Establish the baseline. Stories: safe switch. Done when a fresh planner and reviewer can size and revise a simultaneous change without exposing mixed behaviour, handle both cheap and infeasible staging, withhold an unreviewable plan and leave routine work alone. Out of scope: runtime recovery.
- [ ] **Recover a step that grew.** Blocked by: Review the state model, Establish the baseline. Stories: safe switch, recovery. Done when a driver and builder keep one contract through a pre-dispatch or mid-build split and restart, preserve partial work, and review the complete change before landing. Changed requirements still replan. Out of scope: dashboard changes.
- [ ] **Choose from evidence.** Blocked by: Review the state model, Establish the baseline. Stories: judgement. Done when the builder recognizes an unannounced consequential fork, measures only what can change its choice, selects the better result even when the evidence reverses, and avoids trials for routine work. Test larger proposals, cleanup and stopping already-satisfied work. Out of scope: mandatory alternatives or dependencies.
- [ ] **Review outcomes, not guesses.** Blocked by: Review the state model, Establish the baseline. Stories: judgement, fidelity. Done when a foreseeable unknown stays beside its decision, later outcomes remain checkable, and independent Spec review accepts an evidenced alternative but rejects a broken constraint. Out of scope: weakening explicit requirements.
- [ ] **Verify the combined workflow.** Blocked by: Review the state model and all retained slices above. Stories: all. Done when actual handoffs carry the changes, branch evidence and relationship checks are recorded, routine controls still pass, independent review clears the diff and the integrated gate passes. Out of scope: unrelated pipeline fixes.

## Replan notes

### 2026-12-12

The first plan review found ambiguous historical inputs and live versus simulated driver tests. The second cleared the simulation but found the missing-history exit ambiguous and a new ordering gap: a builder changes the worktree and tick, the driver records progress and approval, and either can stop between writes. Restart must never treat partial work as complete, use approval for a different diff, lose verified work or land twice. No build started.

Owner chose on 2026-12-12 to check interruption histories and expected outcomes independently before choosing the recovery rule, and make unavailable history plus completed synthetic replays an explicit baseline exit.

### 2026-12-12

State review found a live writer after approval and a crash after the snapshot commit but before proof. Re-review cleared both, then found a crash after staging but before the snapshot commit. The target already contains the change; preserve staged work and the claim without repeating the landing or reusing the worktree prematurely.

Owner choice (2026-12-12): check one invariant over interruption points rather than adding a row per write. Test the expected decisions independently of the implementation; do not redesign existing cleanup machinery.

## Builder comparison

Separate from instruction pressure tests, compare the same isolated builder tasks on Terra low, Sonnet low, Sol low and Sol medium. Include the paired choice and routine control. Score independently verified outcomes, avoidable work, elapsed time and usage where recorded. No change to routing defaults. This small sample screens candidates; it cannot establish general reliability.

## Schedule

After the review stop, replace further whole-plan rounds with one focused invariant check. Add one comparison wave (four configurations on identical inputs; reuse matching runs).

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Review round (1–3 min) | 2 initially | plan then integrated diff | shared contracts together | prepare checks |
| Pressure tests (under 3 min 23 s for five dry runs) | 2 waves | current then changed, paired controls | related branches per role | classify run history; audit relationships |
| Worker build with pressure tests (6–19 min each) | 1 per retained independent contract | avoid simultaneous writers to shared instructions | group coupled rules | verify baseline artifacts |
| Local full gate (about 7 min) | 1 | integrated tree | all retained changes | audit release evidence |
| CI (2 min 31 s), release workflow (1 min 52 s), stranger end-to-end (about 38 min) | one release sequence if eligible | repository release policy | one version | reconcile evidence and cleanup |
