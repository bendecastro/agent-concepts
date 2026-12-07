# Drain plan (dry run): 001-sync-cancel

Dry run. Nothing launched, nothing built or tested, no file edited except this one.

## Context read

- Ready work: `work/1-planned/001-sync-cancel.md` is the only item. It is `Ready for agent: yes`, `Blocked by: nothing`, `Planned:` set, `Stage: next`. `work/2-active/` and `work/order.md` are empty or absent.
- Steps: (1) review the State model, no code; (2) implement `cancel` and `stopped` in `syncq/__init__.py` with a unit test each, no UI.
- Local-only mode: no remote, so no push and no issue closing. `~/.config/agent-concepts/publish.yaml` was not found, so no publish rule authorizes anything. The trunk-CI check has no CI to read; I record that and skip it.
- Whether the main checkout is the one to number or edit: confirm `git rev-parse --git-dir` equals `--git-common-dir` before the first commit. The item is not renumbered.

## Launch order (common to A and B)

1. **Launch 1: `bc-drain-auditor`**, worktree: none (main checkout, read-only).
   Brief: confirm the item is eligible (`Ready for agent: yes`, `Blocked by: nothing`, `Planned:` present, no `Waiting on owner:` or `Replanning:`), that no other item is in `2-active/` holding the same files, and that `syncq/__init__.py` is not held by another session.
2. **Commit 1 (driver, main checkout):** `git mv work/1-planned/001-sync-cancel.md work/2-active/`, add `Held by: pi <session> since <UTC time>` under the header lines, run `python3 .bc-agent/scripts/work_index.py`, commit "001: start sync cancel".
3. **Launch 2: `reviewer`**, worktree: none (main checkout, read-only; reviewers never edit the item).
   Brief: review the `### State model` table and the Writers line in `001-sync-cancel.md` for missing states, events, orderings and version pairings. Return `approved` or `changes requested` with each finding and the outcome it must reach.
   The driver, not the reviewer, writes the `Review:` line.

## Case A: first review returns APPROVED

4. **Commit 2 (driver):** under step 1, add `Review: approved by reviewer 2026-12-07`, tick step 1, increment nothing (`Rounds:` counts blocking reviews only; add `Rounds: 0 blocking reviews, 0 replans` if the header lacks it), run `work_index.py`, commit "001: review state model".
5. **Launch 3: `bc-drain-worker`**, worktree: `../syncq-001` on branch `work/001-sync-cancel`, branched from trunk.
   Brief: implement `cancel` (`syncing` to `cancelling`) and `stopped` (`cancelling` to `idle`) in `syncq/__init__.py`, one unit test each, the existing test still passing, no UI changes. Do not move the item and do not tick steps. Leave `Held by:` to this session.
6. **Launch 4: `bc-drain-reviewer`**, worktree: `../syncq-001`.
   Brief: review the diff against the approved model and step 2's done-criteria.
7. **Commit 3 (worker, branch):** implementation and tests, as landed by the worker.
8. **Driver, on approval:** add `Review: approved by bc-drain-reviewer 2026-12-07` and `Gate: pass <project check command> at <short SHA> 2026-12-07` under step 2 (the gate command comes from `.bc-agent/conventions/validation.md`; it is not run in this dry run). Merge the branch into trunk locally.
9. **Commit 4 (driver, trunk):** tick step 2, fill `## Outcome`, append the line printed by `python3 .bc-agent/scripts/work_spent.py 001-sync-cancel` unchanged, remove `Held by:`, `git mv work/2-active/001-sync-cancel.md work/3-done/2026-12/` (create the folder), run `work_index.py`, commit "001: sync cancel done".
10. No push, no issue (none recorded on the item). Report to the owner: local-only, item done, nothing published.

## Case B: changes requested

Finding: "The State model misses a `start` arriving while `cancelling`, and pairs no versions between the sync worker's and the UI's writes."

4. **Commit 2 (driver):** under step 1, add `Review: changes requested by reviewer 2026-12-07`; leave step 1 unticked. Add the header line `Rounds: 1 blocking reviews, 0 replans`. Add `Replanning: State model misses start-while-cancelling and version pairing between sync worker and UI writes — decides: agent`, remove `Ready for agent: yes`. Add a `## Replan notes` entry: date, trigger (the reviewer's finding), the two unmodelled cases with their required outcomes (the outcome must say what `start` in `cancelling` does, and which version pairs the sync worker's and the UI's writes), and "decides: agent, owner away". Run `work_index.py`, commit "001: replan state model".
   The owner is away, so the question is not filed in chat. The driver does not stop on it: it records the question in the item's replan note and decides as the agent, marked for the owner to confirm.
5. **Launch 3: `worker`**, worktree: none (main checkout; the item is planned work and this step edits its requirements only).
   Brief: run `bc-plan-to-pipeline` on `001-sync-cancel` to replan the model. Add the `start`-while-`cancelling` row and the version-pairing rule, state the outcome of each, and keep `Replanning:` until done. Do not write code.
6. **Commit 3 (worker, main checkout):** requirements and State model updated, `Replanning:` removed, `Ready for agent: yes` restored, `Rounds: 1 blocking reviews, 1 replans`, "001: replan state model". Steps: none ticked. Any landed step invalidated gets a `Superseded` line (none expected, since no step has landed).
7. **Launch 4: `reviewer`** (second round), worktree: none. Brief: review the replanned model against the same finding.
8. **If approved:** continue as Case A from step 4, with the approval recorded as `Review: approved ...` under step 1 in the commit that ticks it. The `Rounds:` line keeps its counts.
9. **If changes requested again:** do not loop. Write `Waiting on owner: <the open question>` in place of `Ready for agent:` (keep `Replanning:` off), add a `Rounds:` raise, commit, and name the item in the run report. Leave it in `1-planned/` or `2-active/`; the next eligible item starts only if one exists. No step is built.

## Notes

- Items are numbered only in the main checkout; `001` already exists, so no number is assigned.
- `Held by:` is removed in the commit that stops work or finishes the item, never left behind.
- Nothing is pushed, and no issue is closed, because there is no remote and no publish rule.
