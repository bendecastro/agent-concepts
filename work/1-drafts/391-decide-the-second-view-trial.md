# Decide whether plans keep getting a second view

Why: the step costs one agent run per larger plan and is only a hunch until it has changed some plans.
Done when: five plans have had a second view, and the step is either removed or kept under the rule below.
Stage: later
Blocked by: 390-a-second-view-before-the-details
Kind: concept
Source: owner

## Decision

Settled with the owner, 2026-12-29: remove the step if fewer than two of the five plans got clearly better.

A plan got **clearly better** when a suggestion it took removed a part, a stored record or a step, or changed what the user gets, and the finished plan still has that change. Better wording or an extra check does not count.

## Requirements

- Find the plans with `rg '^(- )?Second view:'` over the `work/` folders of the owner's projects. Take the first five by date; skipped ones do not count.
- Show the owner the five in plain words: what was suggested, what changed, and whether it survived review and building.
- **Fewer than two clearly better:** remove `second-view.md` and its pointer from `bc-draft-to-ready`, and the switch in the private overlay.
- **Two or more:** ask the owner whether to keep it for larger plans, and whether it becomes the default for everyone.
