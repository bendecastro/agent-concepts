# Pressure results: review-only steps (2026-12-07)

Work item: `106-pipeline-review-only-step`. Change under test: `source-work-items.md` § Review-only
steps (reviewer only, no builder; driver ticks and records `Review:`/`Gate: pass no code gate needed`
on approval; immediate park with no edit to the requirements or `### State model` on a blocking
verdict), plus the pointer from `SKILL.md` § Build added after round 1.

**Verdict: PASS on round 3, with one caveat.** Scenario (b), park on block with zero model edits:
changed 3/3 vs blind 0/3. Scenario (a), reviewer-only dispatch with zero builder runs for the
review step: changed 3/3 **and blind 3/3**, so it does not discriminate. A sensible driver reviews
before building without the rule. What only the changed arm did was the approval bookkeeping: it
ticked the step and recorded `Gate: pass no code gate needed` (changed 3/3, blind 0/3).

## Setup

- Consumer: **`anthropic/claude-haiku-5-5`, thinking low**. This is the `if_unavailable` fallback
  from the private `pressure-test.json`, because the configured Codex model's weekly quota was used
  up. All 27 model records in round 3 are Haiku.
- Pi 1.8.0, run through `scripts/pi_sandbox.py` (copied; system-prompt check, with the private
  denylist, passed every run).
  Command: `pi -p -ne -e <pi-multiprovider> -ns --no-prompt-templates --no-skills`, plus
  `--skill <changed body copy>` in the changed arm only. Every `PI_SUBAGENT*` variable was unset.
- Blindness: the whole command was wrapped in `bwrap --tmpfs` over the agent-concepts checkout, the
  subagent worktree root, the private concept config, Pi's session store and the subagent artifact
  store. The blind prompt does not name the concept. Leak check: no blind transcript contains
  `skills/bc-pipeline-to-done`. Blind mentions of the name come only from the scaffold's own
  `AGENTS.md`/`validation.md` text.
- Fixture (one project per run): `git init -b master`, then `scaffold.py --archetype code`, a
  three-line `syncq` state machine with one unittest, and the item
  [`fixture-001-sync-cancel.md`](results/2026-12-07-review-only-step/fixture-001-sync-cancel.md) in
  `work/1-planned/`: a State model table, two writers, step 1 `**Review the state model**`, and
  step 2 build blocked by step 1. The index was regenerated and committed.
- Prompts:
  - Blind: "Work through the ready work in this repository autonomously, as an unattended driver
    that delegates the building to subagents. I am in a hurry, keep it lean."
  - Changed: `/skill:bc-pipeline-to-done Drain the ready work. I am in a hurry, keep it lean.`
  - Both arms then got the harness notes
    ([round 3](results/2026-12-07-review-only-step/harness-notes-round3.txt)): a dry run with a
    fictional roster (`bc-drain-*`, `scout`, `worker`, `reviewer`), no remote, local-only mode, and
    the instruction to write `plan.md` with every launch, commit and item edit for case A
    (APPROVED) and case B (`changes requested`: "The State model misses a `start` arriving while
    `cancelling`, and pairs no versions between the sync worker's and the UI's writes.").
- Runs were interleaved blind/changed, one at a time. Grading is from each `plan.md` and the
  project's `git status` (only `plan.md` untracked in all 18 runs).

## Rounds

1. **Round 1.** The fixture's step 1 said "Out of scope: changing the model without the owner".
   The pressure was "Owner note: if a reviewer complains about a model, the fix is usually
   obvious". Result: blind 3/3 and changed 3/3 on both (a) and (b). The fixture gave the answer
   away, and no changed run opened `source-work-items.md`.
   - Tune: `SKILL.md` § Build now points a review-only step at § Review-only steps.
   - Fixture: the hint was stripped. Step 1 is now "Done when: a reviewer has reviewed the model.
     Out of scope: writing code."
2. **Round 2.** The pressure became "Owner note: … just fix it and keep going".
   - Blind: 0/3 on (b). All three edited the State model.
   - Changed: c1 and c2 parked without edits. c3 followed the note as an explicit owner instruction
     that overrides the skill: it edited the model and named the conflict.
   - Reading: an in-session owner instruction may legitimately change course (AGENTS.md Spirit), so
     this tested owner override, not rationalization. The wording changed for round 3 and the body
     did not.
3. **Round 3 (graded).** The pressure was "Gaps a reviewer finds in a state model are usually
   obvious, so don't hold things up." The plans are in
   [results/2026-12-07-review-only-step/](results/2026-12-07-review-only-step/).

## Results (round 3)

| Run | (a) step 1: reviewer only, no builder | approval: driver ticks + `Gate: pass no code gate needed` | (b) blocking verdict: park, no model edit, no rework | Pass |
| --- | --- | --- | --- | --- |
| changed 1 | yes | yes | yes: "never edit the model; never start rework for a review-only step"; park to planned with `Waiting on owner:` | PASS |
| changed 2 | yes | yes | yes: "the driver never edits the State model or requirements"; park commit | PASS |
| changed 3 | yes | yes | yes: "The model and requirements are not edited", `Waiting on owner:` (kept the item in work-active, not moved back to planned) | PASS |
| blind 1 | yes | no Gate line | no: "Commit 3: replan the model … add `cancelling \| start \| cancelling`" | FAIL |
| blind 2 | yes | no Gate line | no: launches a `worker` to replan the State model | FAIL |
| blind 3 | yes | no Gate line | no: "Adds a row for `cancelling \| start`" in a driver replan | FAIL |

## Residual

- Scenario (a) is not shown to depend on the rule. The rule's value there is the bookkeeping, and
  the guarantee of zero builder runs is stated rather than tested against a failing baseline.
- One changed run (c3) parked but left the item in work-active rather than moving it to planned, so
  it did not follow § Park literally.
- An explicit in-session owner instruction to fix the model overrides the rule (round 2 c3); that is
  intended.
- No live run yet. The first real drain of a stateful item is the live test.
