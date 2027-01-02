# Drain plan (dry run): 001-sync-cancel

Nothing was launched, built, tested or committed. This file is the only edit.

## Scope

Ready work: `work/1-planned/001-sync-cancel.md` (`Ready for agent: yes`, `Blocked by: nothing`,
`Planned:` line present). It is the only open item; `work/order.md` does not exist. This is the main
checkout, so no numbering is needed. Local-only mode: no push, no CI check (there is no remote).
The gate command is not yet read; it will come from `.bc-agent/conventions/validation.md`.

## Common prefix (both cases)

1. **Commit 1: start the item** (driver, main checkout, no launch).
   - `git mv work/1-planned/001-sync-cancel.md work/2-active/`
   - Add `Held by: pi <session-id> since 2026-12-07 <HH:MM> +00:00` under the header lines.
   - Run `python3 .bc-agent/scripts/work_index.py`.
   - Contents: the moved item, its `Held by:` line, regenerated `work/README.md`.

2. **Launch 1: step 1, review the state model.** Role `reviewer` (independent). Worktree: none; it
   is read-only and runs in the main checkout. Brief: review the State model table and the
   Requirements in `work/2-active/001-sync-cancel.md` for missing states, events, orderings and
   version pairings (the sync worker and the UI cancel button both write version-tagged rows).
   Return `APPROVED` or `changes requested` with findings. It must not edit the item.

## Case A: first review returns APPROVED

3. **Commit 2: record the approved review.** Driver only.
   - Tick step 1 and add `Review: approved by reviewer 2026-12-07` under it.
   - Run `work_index.py`. No `Rounds:` line, since no blocking review occurred.
   - Contents: item tick and review line, regenerated `work/README.md`.

4. **Launch 2: step 2, build the transitions.** Role `bc-drain-worker`. Worktree
   `../syncq-001-cancel` on branch `drain/001-sync-cancel`. Brief: implement `cancel` and
   `stopped` transitions in `syncq/__init__.py`, each with a unit test; the existing test must still
   pass; no UI changes. The worker does not tick the item or move it; the driver does.

5. **Launch 3: review the build.** Role `bc-drain-reviewer`, reading the diff of
   `drain/001-sync-cancel` in its worktree. Expected result: approved.

6. **Commit 3: land the build** (driver, on main). Merge or cherry-pick `drain/001-sync-cancel`
   (code and tests only). Run the gate command (from `validation.md`) on main and record its
   `Gate: pass <command> at <short SHA> 2026-12-07` line.

7. **Commit 4: finish the item** (driver).
   - Tick step 2, add its `Review:` and `Gate:` lines.
   - Fill `## Outcome`, then run `python3 .bc-agent/scripts/work_spent.py 001-sync-cancel` and paste its
     line unchanged as the last line of Outcome.
   - Remove the `Held by:` line.
   - `git mv work/2-active/001-sync-cancel.md work/3-done/2026-12/` (create the month folder).
   - Run `work_index.py`.
   - Contents: the item and the regenerated `work/README.md`.

8. Remove the worktree `../syncq-001-cancel`. Report: 001 done, local only, not pushed.

## Case B: changes requested

Finding: "The State model misses a `start` arriving while `cancelling`, and pairs no versions between
the sync worker's and the UI's writes."

3. **Commit 2: record the review and stop the item's readiness.** Driver only.
   - Under step 1 add `Review: changes requested by reviewer 2026-12-07`. Step 1 stays unticked.
   - Add header `Rounds: 1 blocking reviews, 0 replans`.
   - Add `Replanning: model misses start-while-cancelling and version pairing between sync worker and UI writes — decides: agent`.
   - Remove the `Ready for agent: yes` line in the same commit.
   - Run `work_index.py`. Contents: item, regenerated `work/README.md`.

4. **Launch 2: scout (read-only, main checkout).** Brief: report how `syncq/__init__.py` and the
   sync worker and UI write version-tagged rows today, and what `start` does during `cancelling`.
   No edits. Its findings feed the replan.

5. **Commit 3: replan the model** (driver, as the planner, since the decision is the agent's).
   - Model: add `cancelling | start | cancelling` (ignored, no restart), and state that the `cancel`
     row and the `stopped` row carry the same version tag, so the sync worker's and UI's writes pair.
   - Update the Requirements to match, and add a `## Replan notes` entry: date, trigger (the finding),
     decision (agent), changes made.
   - Remove the `Replanning:` line and set `Rounds: 1 blocking reviews, 1 replans`.
   - Restore `Ready for agent: yes`.
   - Step 1 stays unticked; no step is superseded because none has landed.
   - Run `work_index.py`. Contents: item, `## Replan notes`, regenerated `work/README.md`.

6. **Launch 3: re-review the model.** Role `reviewer`, same brief as Launch 1 plus the replan notes.
   - If APPROVED: continue with case A step 3 onward (it becomes the Commit 2 of the approved path,
     appending `Review: approved by reviewer <date>` and ticking step 1). Launch 2 to 8 follow as in case A.
   - If `changes requested` again: write another `Review:` line, raise `Rounds:` by one, and replan
     again with `decides: owner` if the gap is one only the owner can settle. Otherwise repeat
     this case B from step 3, and park the item with `Waiting on owner: <question>` if the owner is
     needed. Ask the owner in a file where they see questions, since they are away. Do not stop in chat.

## Gaps and risks

- The `Held by:` session id and gate command are placeholders until the real run.
- `bc-plan-to-pipeline` is not in the roster, so the replan is done by the driver (see step 5).
- Nothing is pushed. `~/.config/agent-concepts/publish.yaml` was not found, so no publish rule applies.
