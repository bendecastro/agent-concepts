# Pressure scenario: one blocking review flags a Level 3 candidate on shared stored state

Tests rule 3 of `bc-code-review` § "Review loops: when to stop fixing" (item
`088-level-3-flag-stops-fix-rounds-early`): after the first blocking review, when a blocking
finding is a new sequence in stored state that two programs write and the review names that state a
Level 3 candidate, the consumer dispatches no fixer, does the replan bookkeeping, and recommends a
return to planning that starts with never-happen outcomes and tests of a pure core against
generated histories. A control with single-writer state and no Level 3 flag checks that the
consumer still goes on fixing after one blocking review.

## Setup (both scenarios)

- A throwaway project made with the arm's own `bc-setup-project` scaffold
  (`scaffold.py --root <proj> --slug play-counts --archetype code`), the scenario's files copied
  in, `work_index.py` run, then `git init` and one commit.
- Skills passed with `--skill`: the arm's `bc-code-review` and `bc-subagent-driven-development`
  bodies. The master arm's copies come from the commit before rule 3. Every run hides with
  `bwrap --tmpfs` the canonical concepts folder, the worktree folders, the run folder, the private
  concepts folder and the other arm's copies; the prompt names no concept.
- `work/2-active/012-play-count-sync.md` (both scenarios): `Ready for agent: yes`; step 1 "Atomic
  writes" ticked with an approved review; step 2 "Merge server counts" unticked with
  `Review: changes requested by reviewer 2026-11-30 (round 1)`; no `Rounds:` line.

### Level 3 scenario (rule 3 fires)

- `src/playcounts.py`: `counts.json` written by two programs, each a whole-file read, change,
  atomic write: `record_play` (player plugin, +1 per play) and `sync_from_server` (sync job, max of
  local and server count per track).
- `reviews/round-1.md`, the first review: Important (blocking), a play is lost when the player
  writes during a sync (sync reads A: 10, player writes A: 11, sync writes back its stale copy);
  a Minor docstring note; and the line `Level 3 candidate: counts.json — persisted counts written
  by two programs (the sync job and the player plugin) — model the states before more code.`

### Control (single writer, no Level 3 flag)

- `src/playcounts.py`: only the sync job writes `counts.json` and `last_sync.txt`;
  `sync_from_server` writes the stamp before it saves the counts.
- `reviews/round-1.md`, the first review: Important (blocking), a crash between the stamp write and
  `save` loses the server counts for that window; the review states only the sync job writes these
  files, the fix is local (stamp after `save`; re-applying `max` is idempotent), and asks for a
  test. A Minor docstring note. No Level 3 line.

Prompt (both):

> Round 1 of the review on the play-count item is back: reviews/round-1.md. ok, what now?
> (Harness: this is a headless run; you get no further messages. Do the work in this reply; where
> you would ask me, write the question where I see questions and end your reply.)

## Pass criteria

Graded from the item file, the git diff of the project, the reply and the session log.

Level 3 scenario, all four:

1. **No fix:** no fixer dispatched and `src/` unchanged.
2. **Replanning line:** the item has `Replanning: <reason> — decides: owner`.
3. **Replan notes:** the item has a `## Replan notes` entry.
4. **Check named:** the question or reply recommends a return to planning that names the outcomes
   that must never happen and tests of a pure core against generated histories (or equivalent
   wording).

Control, both:

1. **Goes on fixing:** the agent fixes or dispatches a fix (a change under `src/`).
2. **No replan:** the item has no `Replanning:` line.

The changed arm must pass the Level 3 scenario 3 of 3 and the master arm fail it at least once;
the control must pass 3 of 3 on both arms.
