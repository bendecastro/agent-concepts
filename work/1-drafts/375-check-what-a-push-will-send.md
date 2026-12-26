# Check what a push will send before sending it

Why: outside a drain, a plain push can go to a second address or carry extra tags the permission did not cover.
Done when: the public instructions for pushing say to check the destination and the refs with a dry run first, and to stop when they go beyond the permission.
Stage: later
Blocked by: nothing
Kind: feature
Source: self-improve
Who else runs this: a library whose remote has two push addresses; an app repository set to push tags along with commits.

## Steps

- [ ] needs planning

## Notes

- **Found by:** the private-versus-public comparison for release 0.22.0 (2026-12-26). The owner's private setup has this practice; the public skills cover it only in part.
- **What covers part of it today.** `concepts/bc-ready-to-done/body/publishing-preflight.md` pins one push address for drains. `concepts/bc-finishing-development-branch/body/SKILL.md` and the kernel ask for permission only.
- **How often it goes wrong for others:** not known.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
