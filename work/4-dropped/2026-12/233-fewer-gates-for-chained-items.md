# Fewer gates for chained items

Why: After `231-driver-decides-the-run-shape`, a chain of blocked items takes one drain run, with its full gate and release, per link. Two changes could cut that cost: counting a blocker as met once it is built and reviewed in the same run, and letting the driver end a run early at a planned checkpoint. Two plan reviews found states neither design had modelled, so both were taken out of item 231 (2026-12-10).
Done when: the planning agent has measured what the extra gates cost after item 231 has run on a real queue, and either dropped this item with that evidence or written build steps from a state list that passed one independent review.
Stage: unscheduled
Blocked by: 231-driver-decides-the-run-shape
Kind: improvement
Source: plan reviews of item 231, run folder of the 2026-12-10 rigidity audit (`review4/plans.md`, `review4/recheck.md`)
Who else runs this: a team whose gate takes an hour; a solo developer whose gate takes seconds (for whom this buys nothing).

## Notes

- States the reviews say a design must give an outcome for. Blockers met in the same run: resume (count only evidence still valid on the tip, not a recorded yes); a dependent's landing makes the blocker's review stale (suspend direct and transitive dependents until it is valid again); the batch gate fails and names the blocker after dependents were built; the blocker is parked or deferred after a dependent landed (and what happens to the dependent's claim); parallel builders; finish order at closeout. Early checkpoint: a run is closed only after a successful closeout, never after a failed gate, failed or ambiguous push, or unfinished claim; a product change that later items build on is a reason for an extra non-publishing gate, not for a checkpoint (`concepts/bc-pipeline-to-done/tests/scenario-batch-landing.md`, the risky-migration variant); only a change to the drain, its roles or the gate command is a reason to end a run early.
- Hard and unchanged: never publish an ungated tree; no push without authorization for that destination; no per-item publication inside a run.

- Not replanning (2026-12-10): there is nothing to plan until item 231 has run on a real queue and its run records show what the extra gates cost. The planning agent decides then; no owner decision is open.
- Measured 2026-12-10 (plan-and-drain run, scout report `scouts/p233.md` in that run folder): the drain of items 217-236 closed item 231 in its round 2, but no run afterwards ended on a clean closeout that freed a blocked item, so item 231's continuation rule never fired. Chain-added gates, rounds and releases: 0 observed. For scale, the rounds after 231 ran 8 full gates of 2m42s–4m07s each (about 28 min in total, review fixes and release preparation included) and one release that was planned anyway. Zero is not an estimate of the cost under 231, so the item stays in drafts: measure again from the first drain whose closeout frees a blocked item and starts a second run.

## Steps

- [x] **Measure, then decide.** Blocked by: nothing. From the run records of the first queue drained with item 231, count the gates and releases that chains added and their elapsed time. Done when this item is dropped with that number, or has a reviewed state list and build steps with done-criteria. Out of scope: building.

## Outcome

Dropped 2026-12-13 under the measurement decision above. In the 2026-12-10 local dashboard queue, a blocker closing at 22:28:41 UTC freed one dependent. The two gate calls lasted 59.2 s (22:27:17.887–22:28:17.073) and 52.8 s (23:47:08.310–23:48:01.109). The second run reused baseline evidence. One additional gate, no extra baseline execution, push or release. The first minute is the potential saving, not measured speedup; the combined final gate must remain. That does not justify changing claim, recovery and dependency rules. Reopen if a slow or publishing queue shows material repeated gate or release costs caused specifically by dependency crossings.
