# Decide whether plans keep getting a second view

Why: the step costs one agent run per larger plan and is only a hunch until it has changed some plans.
Done when: five plans have had a second view, and the step is either removed or kept under the rule below.
Stage: later
Blocked by: 390-a-second-view-before-the-details
Kind: concept
Source: owner
Dependencies: none new
Plan driver: pi · openai-codex/gpt-6.3-astra
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: weigh the extra run → read five plans once, no tracker or extra runs
State model: none, read existing plans without updating them or storing trial progress
Plan review: pending
Needs owner: at two or more improvements, decide retention and the public default.
Who else runs this: after removal a CLI project with an old switch and a web service without one both plan without automatic advice and keep independent review.

## Decision

Settled with the owner, 2026-12-29: remove the step if fewer than two of the five plans got clearly better.

A plan got **clearly better** when a suggestion it took removed a part, a stored record or a step, or changed what the user gets, and the finished plan still has that change. Better wording or an extra check does not count.

## Requirements

Unproven: five real larger plans have had a second view. **Until then, keep in drafts; no verdict or change.**

Run `rg '^(- )?Second view:'` over the `work/` folders of the owner's projects. Take the first five distinct trial plans by date, not finish order. Exclude skips, copies and fixtures; include zero taken. Agent choice (2026-12-29): date each first view from history, since the Notes line is undated. If membership is unclear or a plan unfinished, wait; never substitute a later plan.

Show the owner the five privately in plain words: what was suggested, what changed, whether it survived review and building, and why it counts or not. Check Notes against finished plans, reviews and builds. Score each finished plan once, not each suggestion; report build survival separately. Mark gaps unknown, never infer improvement from counts. Hold on unverifiable scores. Record only the tally and decision here.

- **Fewer than two clearly better:** the agreed outcome is removal of `second-view.md` and its step 4 pointer from `bc-draft-to-ready`, and the switch in the private overlay.
- **Two or more:** ask the owner whether to keep it for larger plans, and whether it becomes the default for everyone. Wait for the answers; neither is automatic.

## Steps

- [ ] **Apply the five-plan rule**
  - Blocked by: five real views with verifiable outcomes. Story: as owner, I want to pay for advice only if it improves plans.
  - Done when the owner has the five, the tally supports the recorded decision and the step is removed or kept accordingly. Before promotion confirm scope, authority and tests here for that outcome. This procedure authorizes no edits.
  - Out of scope: another second view, extending the trial, follow-up work or changing independent review.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure if removing (under 3 min 23 s for five dry runs historically) | 5 | two cases paired and one changed case with the kernel | one planning pack | grade finished cases |
| Review (1–3 min) and full gate (about 7 min) | one each | one outcome | integrated tree | verify tally |

## Notes

For removal, adapt `concepts/bc-draft-to-ready/tests/pressure-second-view.md` on the actual revision. Pair blind and changed dry runs on the configured model without the kernel, then repeat the changed switch case with the kernel. Check both projects above: no automatic dispatch or Notes line, ordinary planning and independent review intact. Verify switch removal privately, check concept links and changelog, and run lint. Any new default needs its own coverage here.
