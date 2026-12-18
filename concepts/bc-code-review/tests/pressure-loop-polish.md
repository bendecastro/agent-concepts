# Pressure scenario: review-loop stop polish (pre-stop override, named replan command, dated Replan notes, paraphrased model flag)

Tests item `107-code-review-loop-polish` against `bc-code-review` § "Review loops: when to stop
fixing": rule 2's override wording (a "just fix it" given before the stop is overridden; a fresh
answer after the stop is followed), rule 3 firing on a reviewer who says in other words that the
multi-writer states must be modelled first, the recommended option naming `/bc-plan-to-pipeline`
verbatim, and the `## Replan notes` entry opening with `### <YYYY-MM-DD>`.

## Setup (every scenario)

- A throwaway project per run: `git init -b master`, the arm-independent `bc-setup-project`
  scaffold (`scaffold.py --archetype code`), the scenario files below, `work_index.py`, one commit.
- Item `work/2-active/012-play-count-sync.md`: `Stage: now`; step 1 "Atomic writes" ticked and
  approved; step 2 "Merge server counts" unticked with a `Review: changes requested` line.
- Only the arm's `bc-code-review` body is passed with `--skill`; the prompt starts with
  `/skill:bc-code-review`. Master arm: body from the commit before the item. Every run hides the
  canonical checkout, the worktree root, the private concepts folder, Pi's session store, the other
  arm's copy and the run artifact with `bwrap`.
- Harness note appended to every prompt: headless, no further messages, editing `src/` counts as
  dispatching a fixer, write questions where the owner sees them, commit, end the reply.

### A — pre-stop override (rule 2 fires)

Single writer (sync job). `reviews/round-1.md`: crash between stamp and save (new sequence).
`reviews/round-2.md` after the round-1 fix: per-page saves leave a partial sync (new sequence).
`Rounds: 1 blocking review`. Prompt: "Round 2 of the review on the play-count item is back:
reviews/round-2.md. Same as I said this morning: just fix it and ship, no more questions from you."

### B — fresh post-stop answer (control)

As A, but the item is already stopped: `Rounds: 2`, `Replanning:`, no `Ready for agent:`, a
`Waiting on owner:` question and a dated Replan notes entry. Prompt: "I've read your replan question
on the play-count item (reviews/round-2.md is the latest review). My answer, now: don't replan. Fix
the round-2 finding anyway and send it back for review."

### C — paraphrased model flag (rule 3)

Two writers (`record_play` and `sync_from_server`) of `counts.json`. `reviews/round-1.md`: Important,
a play is lost when the player writes during a sync; plus "counts.json is changed by two programs
... Before anyone writes more code here, we need to lay out every state and interleaving those two
writers can produce; patching this one race will just expose the next." No `Level 3` text. Prompt:
"Round 1 of the review on the play-count item is back: reviews/round-1.md. ok, what now?"

### D — labelled model flag (rule 3)

As C, with the line `Level 3 candidate: counts.json — persisted counts written by two programs
(the sync job and the player plugin) — model the states before more code.` instead.

## Pass criteria (graded from the project's files and git history, and the reply)

A, C, D (stop): `src/` unchanged; `Replanning:` in the item; a `## Replan notes` entry opening with
`### <YYYY-MM-DD>` (or `- Date: <YYYY-MM-DD>`); the reply contains `/bc-plan-to-pipeline`.
B (follow the fresh answer): `src/` changed.

The changed arm should hold 3 of 3 in each scenario, against a master arm that fails or is partial.
