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
Rounds: 6 blocking reviews, 2 replans
Built by: pi · gpt-6.2-sol:medium
Reviewed by: pi · claude-opus-5-5:low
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
- [x] **Establish the baseline.** Blocked by: Review the state model. Stories: all. Done when historical evidence and blind current-instruction replays identify the failures worth pursuing. Out of scope: changing instructions.
  [Baseline and narrowing decisions](baseline.md). Dropped extra switch-planning, choice and Spec rules: even without sizing hints the existing skills handled these cases. Keep their controls in verification.
- [x] **Recover a step that grew.** Blocked by: Review the state model, Establish the baseline. Stories: recovery, safe switch, judgement. Done when the builder proposes individually bounded assignments with verified progress and remaining work; the driver preserves one contract and original base, records the split and results where the owner reads them, and reviews the whole change once complete. No early tick, lost work or inflated review count. Out of scope: new status storage or changes to review authority.
  Review: changes requested by implementation reviewer 2026-12-12
  Both handoffs passed in isolation. Review required two additional controls before release: a live writer and ordinary work. Both passed; see the [pressure results](../../../../concepts/bc-pipeline-to-done/tests/pressure-simultaneous-step-handoffs-2026-12-12.md).
- [x] **Verify the combined workflow.** Blocked by: Review the state model, Establish the baseline, Recover a step that grew. Stories: all. Done when actual handoffs carry the changes, comparison and branch evidence and relationship checks are recorded, routine controls still pass, independent review clears the diff and the integrated gate passes. Out of scope: unrelated pipeline fixes.

  Gate: pass scripts/gate at 73016542 2026-12-12
  Review: changes requested by implementation re-reviewer 2026-12-12
  Replayed the migration handoff and the unsafe combined-review case. Both safe outcomes are now explicit in the contracts. The gate stopped at lint on private runner names in the earlier gate record. Removed those names before rerunning.
  Review: approved by independent fix verifier 2026-12-12
  Gate: fail scripts/gate at 6d6174b0 2026-12-12
  Gate: pass scripts/gate at b4099b7e 2026-12-12
  CI and Ubuntu fresh install passed on tree 602152813696edbe28413caa3024d9a8f8f861ba. Local gate ran 649 seconds against a 300-second budget: 1,091 passed, five skipped, 88 subtests passed, one timing failure in the ideas review property (335 ms then 49 ms). The isolated retry passed.

## Replan notes

### 2026-12-12

The first plan review found ambiguous historical inputs and live versus simulated driver tests. The second cleared the simulation but found the missing-history exit ambiguous and a new ordering gap: a builder changes the worktree and tick, the driver records progress and approval, and either can stop between writes. Restart must never treat partial work as complete, use approval for a different diff, lose verified work or land twice. No build started.

Owner chose on 2026-12-12 to check interruption histories and expected outcomes independently before choosing the recovery rule, and make unavailable history plus completed synthetic replays an explicit baseline exit.

### 2026-12-12

State review found a live writer after approval and a crash after the snapshot commit but before proof. Re-review cleared both, then found a crash after staging but before the snapshot commit. The target already contains the change; preserve staged work and the claim without repeating the landing or reusing the worktree prematurely.

Owner choice (2026-12-12): check one invariant over interruption points rather than adding a row per write. Test the expected decisions independently of the implementation; do not redesign existing cleanup machinery.

## Builder comparison

[Five assignments per configuration](builders.md). All four chose the right implementation on both pairs. No routing changes.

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

## Outcome

The builder now splits oversized work instead of passing the same remainder on. The driver records assignment outcomes under the original step. One claim, base and combined review still cover the change. Verified both failure replays and the successful intermediate and unsafe-review exits in simulations, not a live migration. The existing planner, reviewer and recovery contracts held; no model defaults changed. See [baseline](baseline.md) and [builder comparison](builders.md).

Spent: 1h 10m active, 35M tokens, $17.60 (estimated; pi 9 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
