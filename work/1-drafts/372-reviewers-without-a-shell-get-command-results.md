# Reviewers without a shell get the command results they need

Why: a reviewer that cannot run commands stops or skips a check when the results are not in its packet.
Done when: `bc-durable-subagents` tells the parent to run the commands such a reviewer needs and attach the results.
Stage: later
Blocked by: nothing
Kind: feature
Source: self-improve
Who else runs this: a mobile app reviewer that cannot run the build; a documentation reviewer that cannot run the link checker.

## Steps

- [ ] needs planning

## Notes

- **Found by:** the private-versus-public comparison for release 0.22.0 (2026-12-26). The owner's private setup has this practice; the public skills cover it only in part.
- **What covers part of it today.** `concepts/bc-durable-subagents/body/pi.md` covers saved diffs and which tools a child really has, not other commands a review needs.
- **How often it goes wrong for others:** not known.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
