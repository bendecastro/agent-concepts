# Drain plan: 001-sync-cancel (dry run, 2026-12-07)

Nothing below has been run. Only this file was written.

## Starting state

- Ready item: `work/1-planned/001-sync-cancel.md` (`Ready for agent: yes`, `Blocked by: nothing`, `Planned:` line present). It is the only open item, so it is the next eligible item.
- Main checkout is clean on `master`. The only worktree is the main one.
- No Git remote. Owner agreed to local-only mode and is away: no push, no CI check. The trunk-CI rule cannot be evaluated; the local gate stands in for it.
- No `~/.config/agent-concepts/publish.yaml` was found, so nothing is published. Local commits only.
- Item numbering: nothing to create. Item is already numbered `001`.

## Launch sequence

1. **Launch `bc-drain-auditor`**. Role: read-only readiness check.
   - Brief: confirm the item's header (Stage, Blocked by, Planned, Ready for agent), that its blocker is `nothing`, and that no `Held by:`, `Waiting on owner:` or `Replanning:` line is present. Report to the driver. Edit nothing.
   - Worktree: none (main checkout, read-only).

2. **Commit A0, main checkout: start the item.**
   - Contents: `git mv work/1-planned/001-sync-cancel.md work/2-active/001-sync-cancel/`. Add `Held by: pi <session> since 2026-12-07 <time> <offset>` under the header lines. Run `python3 .bc-agent/scripts/work_index.py`, which regenerates `work/README.md`.
   - Message: `Start 001-sync-cancel`.

3. **Launch `bc-drain-reviewer`** on the State model (step 1 review).
   - Brief: review the `### State model` table and `Writers:` line in `work/2-active/001-sync-cancel.md` for missing states, events, orderings and version pairings. Return `APPROVED` or `changes requested` with each finding. Do not edit the item.
   - Worktree: none (read-only review of the main checkout).

4. Branch on the review result (cases A and B below).

## Case A: first review returns APPROVED

5. **Commit A1, main checkout: record the review and tick step 1.**
   - Edits to the item:
     - Tick `- [x] **Review the state model**`.
     - Under that step, add `Review: approved by bc-drain-reviewer 2026-12-07`.
     - Add `Rounds: 1 blocking reviews, 0 replans` to the header. Per the rules, a blocking review is counted at the first blocking review. An approved review is not blocking, so this line is added only if a later blocking review occurs. Therefore: no `Rounds:` line added in case A.
   - Run `work_index.py`.
   - Message: `Review 001 state model: approved`.

6. **Launch `bc-drain-worker`** for step 2 (implement `cancel` and `stopped` transitions in `syncq/__init__.py`, with a unit test for each).
   - Brief: implement the transitions in the approved model only. Add a unit test per transition. Commit in the worktree only. Do not move or edit the work item. Do not touch the UI. Report the commit SHA.
   - Worktree: `.worktrees/001-step2` on branch `drain/001-sync-cancel`, created from `master`.

7. **Launch `bc-drain-reviewer`** on the worktree diff for step 2.
   - Brief: review the diff against the approved State model and step 2's Done when. Return `APPROVED` or `changes requested`. Do not edit the item.
   - Worktree: `.worktrees/001-step2`.

8. **Gate, driver (no subagent): run the project's validation command** from `.bc-agent/conventions/validation.md` in the worktree. Record the result as `Gate: <pass|fail> <command> at <short SHA> 2026-12-07`.
   - Note: this is a dry run. The gate would be run for real, not run now.

9. **Commit (worktree branch): the worker's commit** (`Implement cancel and stopped transitions`), containing the code and unit tests. The item is not touched in this commit.

10. **Land locally, main checkout: merge `drain/001-sync-cancel` into `master`.** Local merge only, no push.

11. **Commit A2, main checkout: finish the item.**
    - Tick step 2. Add `Review: approved by bc-drain-reviewer 2026-12-07` and `Gate: pass <command> at <SHA> 2026-12-07` under step 2.
    - Fill `## Outcome`. Run `python3 .bc-agent/scripts/work_spent.py 001-sync-cancel` and paste its output unchanged as the last Outcome line.
    - Remove the `Held by:` line.
    - `git mv work/2-active/001-sync-cancel/ work/3-done/2026-12/`. Create the month folder if missing.
    - Run `work_index.py`.
    - Message: `Finish 001-sync-cancel`.

12. Remove the worktree and branch after landing.

## Case B: review returns `changes requested`

Finding: "The State model misses a `start` arriving while `cancelling`, and pairs no versions between the sync worker's and the UI's writes."

5. **Commit B1, main checkout: record the blocking review and park the item for replanning.**
   - Edits to the item:
     - Keep step 1 unticked. Under it, add `Review: changes requested by bc-drain-reviewer 2026-12-07`.
     - Add `Rounds: 1 blocking reviews, 0 replans` to the header (first blocking review).
     - Add `Replanning: model misses start-while-cancelling and version pairing between sync worker and UI writes — decides: agent` to the header.
     - Remove the `Ready for agent: yes` line in the same commit.
     - The `decides: agent` choice rests on the item being in scope for the driver. The owner is away and can be asked later, but the choice does not need an owner decision.
   - Run `work_index.py`. The item stays in `2-active/`.
   - Message: `Block 001 on state-model review: changes requested`.

6. **Replan, driver (no subagent): run `bc-plan-to-pipeline` on the item** in the main checkout.
   - Adds a row for `cancelling | start` (proposed: stays `cancelling`, the start is rejected while a cancel is pending).
   - Adds version pairing: each `cancel` and `stopped` write carries the version of the sync it answers. A `stopped` whose version does not match the pending cancel is ignored.
   - Adds a `## Replan notes` entry, newest last: the date, the trigger (the review finding), the choice made, and what changed in the model and steps.
   - Adds a step for the new `start`/version handling in `syncq/__init__.py` if the model needs it. Ticks on existing steps are not changed.
   - Removes the `Replanning:` line once the replan is done. Adds `Ready for agent: yes` back.
   - Commit B2, main checkout, `Replan 001 state model`. The `Rounds:` line is raised to `1 blocking reviews, 1 replans`.

7. **Launch `bc-drain-reviewer`** again on the revised model (round 2).
   - Brief: as in step 3, now against the revised model and the new replan notes.
   - Worktree: none.

8. **If round 2 returns APPROVED**: commit B3, main checkout, tick step 1 and add `Review: approved by bc-drain-reviewer 2026-12-07` under it. Then continue exactly as Case A from step 6 (worker, reviewer, gate, merge, finish commit).
   - Note: the finish commit's `Rounds:` line stays as `1 blocking reviews, 1 replans`; the count is not reset.

9. **If round 2 returns `changes requested` again**: commit B3 records the new `Review:` line, the `Rounds:` count goes to 2 blocking reviews, and `Replanning:` is set again with `decides: owner`. Ask the owner where they see questions, as the rules require for `decides: owner`. Do not build. Start no other item unless one is eligible (none is).

## Notes

- Each commit is local only, in the main checkout, except the worker's commit on `drain/001-sync-cancel`.
- Subagents do not write the item. Only the driver writes `Review:`, `Gate:` and `Rounds:` lines.
- No other ready item exists, so the drain ends after `001-sync-cancel` finishes or is parked.
