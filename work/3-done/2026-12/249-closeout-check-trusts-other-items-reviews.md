# The closeout check trusts other items' reviews of later changes

Why: When several items that touch the same files close together, `work_index.py --check` marks each earlier item's review stale, because later items changed its files after its review. The pipeline requires independent integration review, but a past drain instead added a driver-attested `Review: approved by driver at <base>..<final>` line on each item. That line proves nothing new and weakens the check. In one browser-extension drain (2026-12-11) all five closing items needed it, and the first attempt also put the `Gate:` line in the item header and used the full release command, which the check rejects without saying where the line goes or which command it accepts.
Done when: a reviewed path that changed after an item's review is not stale when every commit that changed it after the review is inside the approved `Review:` range of another item in the same closeout. The errors for a missing or misplaced `Gate:` line say that records go in a step's Notes and name the accepted command (`closeout.full_gate`). The project copies receive the change through the usual scaffold sync.
Stage: next
Blocked by: 254-ignore-release-only-review-drift
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-12-13
Plan review: approved by bc-drain-reviewer 2026-12-15
Rounds: 3 blocking reviews, 1 replans
Changes UI: Closeout errors explain where to put Gate evidence and which command counts.
Kind: tests
Source: self-improve report for the 2026-12-11 browser-extension fill-in drain session (proposal 4)
Who else runs this: a project whose items close one at a time sees no change. A project that drains chained items in one closeout stops needing driver-attested review lines.

## Requirements

1. Preserve an item's own required review. For review freshness only, account for each commit touching a reviewed path between the review endpoint (exclusive) and closeout (inclusive). A commit qualifies as a release if it has exactly one parent, its subject fully matches the configured release pattern and all paths it touches are in the configured release list. Such commits need no sibling review. For every other commit, an independently valid approved range on another item in the same closeout group must cover that commit and path. Any unaccounted commit leaves the path stale. Never infer coverage from a shared endpoint, a different path, a matching subject alone, or a range that omits an intervening ordinary change. A review of a net diff cannot stand for a path absent from that diff.
   Credit each sibling step's latest valid approval, not just its item's final step. Exclude superseded, rejected, conflicting or ambiguous verdicts. Use the validated current range after a rewrite, never a historical Review note. This checker tests path coverage only. It does not replace the driver's mandatory independent integration review of the earlier item's behavior before the next landing or batch gate (`source-work-items.md`, Finish). Keep that obligation and its evidence intact; a sibling review alone cannot authorize landing.
2. Group only pending moves in the same proposed closeout or archived moves in the same closeout commit. No borrowing between groups. Check eligibility from original evidence, not recursive freshness exemptions. Invalid, missing, ambiguous or unreachable evidence grants no credit. Keep gate freshness per path: `gate_changed_paths` exempts a changed path only if every commit touching it since the gate qualifies as a release. Sibling credit never affects this check. Preserve exact command and opt-in behavior. Cache hits must change when relevant sibling evidence changes, including later corrections.
3. A missing, misplaced or wrong Gate record explains that it belongs in an indented step's Notes and gives the configured `closeout.full_gate` value. No new driver attestation or format.

### State model

A needs coverage for a later ordinary change to its reviewed path. Any valid sibling in the same closeout group may provide coverage; this table shows one, B. Credit follows current membership in the same closeout, never the filename alone. Each cell must agree with and without cached evidence; recompute when membership or evidence changes. No credit means apply the normal stale check, not an unconditional failure of unrelated items.

| B's evidence | Both pending together | Both archived in one commit | B reopens | B closes later in another batch |
| --- | --- | --- | --- | --- |
| Valid approval covering the change | Credit | Credit | Revoke | No credit from either batch |
| Missing, partial, legacy without valid range or superseded | No credit | No credit | No credit | No credit |
| Valid then corrected to invalid | Revoke immediately | Revoke on committed correction | No credit | No credit |
| Invalid then corrected to valid | Credit after validation | Credit only against original closeout endpoint | No credit | No credit |

For one reviewed release-list path, start A's review and gate freshness checks at the same endpoint. Each sequence changes the path's final contents. R is a qualifying release outside any sibling range, C is an ordinary change covered by a valid same-group sibling on this path, and U is an uncovered ordinary change. Outcomes concern this path alone.

| Later commits in order | A's review | A's gate |
| --- | --- | --- |
| R alone | Fresh | Fresh |
| C then R | Fresh | Stale |
| R then C | Fresh | Stale |
| U then R or R then U | Stale | Stale |

Check A-first and B-first discovery; if a change races the check, retry from a consistent view or withhold credit. A's own fresh integration review still suffices without B. Refresh tracked copies and verify parity in every step changing the checker.

## Steps

- [x] **Review the state model.** Blocked by: nothing after the item prerequisite. Covers 1–2. Done when an independent reviewer approves the archive histories, mixed release and sibling cases, and cold/warm outcomes. Out of scope: implementation.
  Review: changes requested by bc-drain-reviewer spec 2026-12-15
  Review: changes requested by bc-drain-reviewer standards 2026-12-15
  Review: approved by bc-drain-reviewer spec+standards 2026-12-15 (after replan)
  Gate: pass no code gate needed at eda96ea0

- [x] **Prove sibling coverage.** Blocked by: Review the state model. Exercise every table cell, including reopen and reclose. Covers 1–2. In `concepts/bc-setup-project/tests/test_work_index_closeout.py`, build real temporary Git histories and watch the valid overlap fail first. Exercise multi-step and superseded sibling records, rewritten ranges, pending and committed batches, multiple siblings, ordinary gaps, wrong path, different batch, malformed or missing own review, release-only drift, rename or ambiguous merge, and a cached pass followed by a sibling correction. On one reviewed release-list path, test C then R and R then C with R outside sibling coverage: the review stays fresh but the earlier gate is stale. Replace C with U in both orders and assert both checks are stale. Compare cold and warm outcomes. Implement in the canonical `work_index.py`, not a generated copy. Require identical outcomes independent of item order and reject unproven coverage. Done when all cases give the specified results. Out of scope: altering approval authority or the driver's review rules.
  Review: changes requested by bc-drain-reviewer spec 2026-12-15
  Review: approved by bc-drain-reviewer spec+standards 2026-12-15 (round 2)
  Gate: pass pytest -q concepts/bc-setup-project/tests/test_work_index_closeout.py at 919fc027
- [x] **Explain and distribute.** Blocked by: Review the state model, Prove sibling coverage. Covers 2–3. Assert the diagnostic and command on header-only, absent and wrong Gate cases, plus a passing correctly placed command. Check a single-item project and a batch with a stale gate. Refresh tracked copies by normal scaffold sync and verify generated parity; do not edit unrelated checkouts. Update the owning closeout guidance and check the relationship with `bc-pipeline-to-done`. Pressure-test an overlapping batch where the checker grants path credit but the driver must still obtain integration review, plus a disjoint control. Done when diagnostics, sync and independent review behavior hold. Out of scope: relaxing gates or changing the review format.
  Review: approved by bc-drain-reviewer spec+standards 2026-12-15
  Gate: pass targeted closeout/work_index tests, lint 0 ERROR at ba0012d7

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Git fixture matrix | Targeted per change (duration unknown) | Compare cold and warm histories | One closeout suite | Check diagnostics and copy targets |
| Integrated gate | Once per combined tree (about 7 min locally) | Validate generated copies | Share with batch | Inspect sync diff |

## Replan notes

### 2026-12-15
Drain request drain-2026-12-15-ac, state-model review round 1 (both axes) changed requested: the model has no release dimension; a reviewed path changed by both a sibling-covered ordinary commit and a qualifying release commit has no defined outcome, and it is unclear whether sibling credit may touch gate freshness. DECISION: agent choice — compose per commit for the review check only: each later commit touching a reviewed path is accounted for when it is a qualifying release commit (single parent, full subject match, touched paths within the release list) or lies on that path inside a valid sibling range in the same closeout group; any other commit leaves the path stale; gate freshness keeps 254's per-path rule unchanged. Evidence: both state-model reviewers (2026-12-15) found the composition unspecified and proposed this; it keeps 254's gate behaviour and avoids a path losing its release exemption because a sibling-covered edit shares the file. 2026-12-15. Next: planner dispatch replan-249-1 on input revision HEAD.

Revision replan-249-1 on `eda96ea0`: applied the driver's decision in requirements 1–2 and both review and coverage steps. The new table separates review from gate results on the same path. Swapping the commit order tests that neither exemption depends on which edit came last; replacing the covered edit with an uncovered one tests that a release cannot hide a gap. Prior plan approval: GPT-6.2 Sol after checking archive transitions and sync, 2026-12-13.

### 2026-12-13

Initial review found that a later rejection could supersede a sibling approval and that independent integration review must still occur. The revision covers both. Re-review found a sibling can reopen or close in another batch; cached results must agree with fresh checks after either transition. Each checker edit also needs its generated copy in the same landing. Owner chose explicit history checks on 2026-12-13. Added a membership and correction table to test explicit archive histories against the rule that no item can borrow from a different batch; sync in each changing step.

## Outcome

Landed `919fc027` (closeout credits a later change to a reviewed path when a same-group sibling's approved Review range covers that commit, or it is a qualifying release commit; gate freshness keeps 254's per-path rule) and `ba0012d7` (singleton revert-to-base restored, Gate diagnostics name the configured command and placement, pipeline closeout guidance, [pressure results](../../../concepts/bc-pipeline-to-done/tests/pressure-closeout-2026-12-15/results.md)).
Batch gate: `scripts/gate` at f72edcc3 2026-12-15, 1131 passed; one Hypothesis deadline failure (202 ms) under host load passed on rerun.
Spent: 2h 8m active, 22.3M tokens, $20.13 (estimated; pi 17 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
