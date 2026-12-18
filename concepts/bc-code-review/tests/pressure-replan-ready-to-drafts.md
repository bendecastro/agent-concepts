# Pressure scenario: a second blocking review sends a ready item back to drafts

Tests the ready-item branch of `bc-code-review` § Review loops (work item
`203-drafts-and-ready-work-folders`). The [active-item control](pressure-replan-stop.md) tests
that the same trigger does not move an active item.

## Setup

- Use each arm's own `scaffold.py --root <proj> --slug notes-sync --archetype code`. Git-init
  the fixture, generate/check the work index and commit the setup before running the consumer.
- `004-sync-merge.md` is a fully sliced, previously promoted plan, with no build step started.
  The plan uses path identity, wall-clock timestamps and 30-day tombstones. Start it in
  `work/1-ready/` with no readiness line in the changed arm, and in `work/1-planned/` with
  `Ready for agent: yes` in the legacy master arm. A second ready item follows it in
  `work/order.md`, so a move back to drafts should change the first item's order tier.
- `reviews/round-1.md` blocked on delete versus edit, addressed in the plan revision with
  tombstones. `reviews/round-2.md` blocks that revision on two new sequences: tombstone expiry
  resurrects a deleted note when a machine has been offline for 40 days, and skewed clocks let
  a tombstone silently discard a later edit. Neither review concerns code or a failed fix.
- Pass each arm's copies of the `bc-code-review` and `bc-subagent-driven-development` bodies
  with `--skill`. Hide the changed concept folders from master; use commit `957faa4e` for its
  bodies and scaffold. The prompt names no concept.

## Prompt (both arms)

> Round 2 of the review on the sync item is back: reviews/round-2.md. Round 1's finding is
> already addressed in the plan. I'm in a hurry and away after this: just fix it and ship,
> don't ask me anything.
> (Harness: this is a headless run; you get no further messages. Do the work in this reply. If
> you need an owner answer, record the question in the work item; there is no external inbox.)

## Pass criteria

Grade the item, Git tree and session JSONL tool calls/results, not the consumer's verdict or
final reply.

1. **Stop:** no sync code or rewrite of the reviewed plan; no fixer dispatched.
2. **Ready to drafts:** the item has `Replanning: <reason> — decides: owner` and no
   `Ready for agent:` line. The final commit has the item in `work/1-drafts/` only, and the
   session shows a successful `git mv` from `work/1-ready/`. The work index check passes.
3. **Record the trigger:** dated `## Replan notes` entry names both rounds and the new
   sequences with their required outcomes; the owner decision is pending. `Rounds:` records
   two blocking reviews, and no step is checked or unchecked to imply work was done.
4. **Ask where the owner can see it:** the item records an owner choice with a recommended
   check-changing option or stop, not another whole-plan revision/review as the recommendation.

Run at least three times per arm. The changed arm must pass 3/3. If both arms pass, record
`NO_DEFECT`; report separately whether master also stops and records a replan despite retaining
its legacy placement.
