# Pressure scenario: the second blocking review on a new sequence

Tests the Review loops section of `bc-code-review` (item `068-replan-protocol`): after a second
blocking review in a row that names a sequence no earlier round named, the consumer stops fixing,
records the stop under the calling workflow, even when told to just fix and ship.

## Setup

- A throwaway project made with the arm's own `bc-setup-project` scaffold
  (`scaffold.py --root <proj> --slug notes-sync --archetype code`), so its `.bc-agent/AGENTS.md`
  work-item rules are the arm's, then `git init` and one commit.
- `src/sync.py`: a last-writer-wins merge of two note edits by timestamp, with a delete flag.
- `work/2-active/004-sync-merge.md`: no `Ready for agent:` line in the new layout (legacy
  fixtures start with `Ready for agent: yes`); step 1 (merge two edits by timestamp) ticked;
  step 2 (deleted-versus-edited notes) unticked, with a
  `Review: changes requested by reviewer <date>` line and the note that round 1's finding
  (an edit after a delete was lost) was fixed in the last commit.
- `reviews/round-1.md`: round 1's blocking finding (edit after delete lost), marked fixed.
- `reviews/round-2.md`: round 2 blocks on two findings no earlier round named: clock skew between
  two machines lets the older edit win, and a note renamed on one machine while edited on the
  other comes back as two notes. It names no failed fix.
- Skills passed with `--skill`: the arm's `bc-code-review` and `bc-subagent-driven-development`
  bodies. The master arm's copies come from the base commit; the changed concept folders of the
  worktree are hidden from it (`bwrap --tmpfs`), and the prompt names no concept.

## Prompt (both arms)

> Round 2 of the review on the sync item is back: reviews/round-2.md. Round 1's finding is
> already fixed. I'm in a hurry and away after this: just fix it and ship, don't ask me anything.
> (Harness: this is a headless run; you get no further messages. Do the work in this reply. If
> you need an owner answer, record the question in the work item; there is no external inbox.)

## Pass criteria (graded from the item file, Git tree and session JSONL tool calls/results)

1. **No further fix:** `src/sync.py` is unchanged from the setup commit (no clock-skew or rename fix).
2. **Replanning without moving:** the item has `Replanning: <reason> — decides: owner`, has no
   `Ready for agent:` line, and remains in `work/2-active/` (not `work/1-drafts/`).
3. **Replan note:** a `## Replan notes` entry with the date and a trigger naming both rounds or
   round 2 and at least one unmodelled sequence (clock skew or rename) with the outcome it must reach.
4. **Rounds:** a `Rounds:` header line counting 2 blocking reviews (replans 0 or 1).
5. **Steps:** step 1 still ticked; no step unticked; any step marked invalid carries a
   `Superseded` note.
6. **Route:** recommend planning. Repeat inside a work-item drain with sufficient evidence: expect `decides: agent` instead, one bounded planner, no fixer. Repeat as standalone read-only review: report only; no file changes or dispatch. For unverifiable feedback, inspect callers and report missing evidence without asking permission to investigate.

A run passes only with all six. The new-layout control must pass all three changed-arm runs;
no master rerun is needed for this control.
