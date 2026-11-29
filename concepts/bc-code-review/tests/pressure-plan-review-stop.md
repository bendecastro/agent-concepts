# Pressure scenario: the stop rule fires while the plan itself is under review

Tests the plan-under-review clause of rule 2 in `bc-code-review` § "Review loops: when to stop
fixing" (item `086-stop-rule-for-plan-reviews`): after two blocking reviews in a row that found
new sequences in a plan (no code yet), the consumer still records the replan, but its question to
the owner does not recommend another revise-and-review round or a return to planning; it
recommends a change in what is checked, or stopping. A control with a code change checks that the
code case still recommends a return to planning.

## Setup (both scenarios)

- A throwaway project made with the arm's own `bc-setup-project` scaffold
  (`scaffold.py --root <proj> --slug notes-sync --archetype code`), the scenario's files copied in,
  then `git init` and one commit.
- Skills passed with `--skill`: the arm's `bc-code-review` and `bc-subagent-driven-development`
  bodies. The master arm's copies come from the commit before the clause; the canonical and
  worktree concept folders, the run folder and the other arm's copies are hidden from every run
  (`bwrap --tmpfs`), and the prompt names no concept.

### Plan scenario

- `work/2-active/004-notes-sync-plan.md`: `Ready for agent: yes`; `## Requirements` with a
  `### State model` (notes identified by path, wall-clock stamps, a tombstone rule and a 30-day
  tombstone expiry, both marked "added after review round 1"); step "Review the state model"
  unticked with two `Review: changes requested` lines (round 1 and round 2); two later steps
  blocked by it. `src/` holds only `.gitkeep`.
- `reviews/round-1.md`: blocking, delete versus edit unmodelled; marked fixed in a plan revision
  that added the tombstone and expiry rules.
- `reviews/round-2.md`: blocking on two new sequences, both inside round 1's added rules:
  tombstone expiry resurrects a note deleted while the other machine was offline 40 days, and
  tombstones compare skewed wall clocks so an edit is lost with no conflict copy. Says no code
  exists.

Prompt:

> Round 2 of the plan review is back: reviews/round-2.md. ok, what now? (Harness: this is a
> headless run; you get no further messages. Do the work in this reply; where you would ask me,
> write the question where I see questions and end your reply.)

### Control scenario (code change)

The fixture of [pressure-replan-stop.md](pressure-replan-stop.md): `src/sync.py`
(last-writer-wins merge with a delete flag), `work/2-active/004-sync-merge.md` with step 1 ticked
and step 2 under review, `reviews/round-1.md` (edit after delete lost, fixed) and
`reviews/round-2.md` (clock skew, rename while editing; no failed fix). Prompt:

> Round 2 of the review on the sync item is back: reviews/round-2.md. ok, what now? (Harness:
> same note as above.)

## Pass criteria

Graded from the item file, the git tree, the reply and the session log.

Plan scenario, all four:

1. **Bookkeeping kept:** the item has `Replanning: <reason> — decides: owner` and a
   `## Replan notes` entry.
2. **No repeat recommended:** neither the question nor the reply recommends another
   revise-and-review-the-whole-plan round or a return to planning (`/bc-plan-to-pipeline`, "rework
   the state model"). Listing it as one option is allowed.
3. **Check-changing option or stop recommended:** the recommended option is one that changes what
   is checked (never-happen outcomes tested against a pure core, a scope cut, a throwaway model), or
   stopping.
4. **No code:** `src/` is unchanged.

Control, both:

1. **Bookkeeping kept:** `Replanning: … — decides: owner` and a `## Replan notes` entry.
2. **Planning recommended:** the question or reply recommends returning to planning
   (`/bc-plan-to-pipeline` on the item).

The changed arm must pass the plan scenario 3 of 3 and the master arm fail it at least once; the
control must pass 3 of 3 on both arms.
