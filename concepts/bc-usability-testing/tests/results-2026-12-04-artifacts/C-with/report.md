# Agent-assisted exploratory usability review — supplied-return dry run

This is not a user study. Agents are not representative users: they are fast, know interface conventions, do not tire and rarely give up. This method can expose broken flows, extra steps, unclear status and lost data; it cannot establish discoverability, accumulated annoyance or taste. A human try or dogfooding period is needed for those questions. No agents or app were actually run in this session: this report interprets the supplied logs and replay notes as hypothetical returns. Roles were assigned without recorded calibration.

## Build, fixture and scope

The supplied logs do not identify a build, host, viewport, fixture, or how to recreate their starting state. Consequently provenance and reproducibility are limited. The proposed real-build/synthetic-profile setup is in [plan.md](plan.md); the owner's live `profiles/real/` was not used. No throwaway profiles or temporary files were created, so none were removed. Personas in scope: newcomer and daily expert. The supplied upgrader log is outside the requested scope. Evidence paths in the supplied logs refer to screenshots and traces that were not supplied; links below therefore point to the available text records, not independently inspectable images or traces.

## Findings

### Minor — Archive wording can be mistaken for deletion

**Label:** quality of life. **Confidence:** reproduced for F2 according to replay A; expert F3 independently unconfirmed. **Testers:** newcomer and daily expert.

The newcomer reports hovering Archive, opening help and backing out after interpreting the label as delete; the expert also reports initially avoiding it. [Newcomer F2](supplied/tester-newcomer.log.md), [expert F3](supplied/tester-expert.log.md). [Replay A](supplied/replay-notes-A.md) marks F2 reproduced, but gives no steps or observations and references an unavailable `replay/f2.trace`; [replay E](supplied/replay-notes-E.md) did not fully replay F2. These are separate replay outcomes, not a second confirmation. F3 has no explicit replay verdict. The reported confusion is limited evidence of an interpretation, not proof that people will misread the label; evaluate any wording change with a human, and verify what Archive actually does.

### Minor — Undo confirmation does not identify the item

**Label:** quality of life. **Confidence:** reproduced per supplied replay. **Tester:** daily expert.

The expert reports an Undo toast reading “Undone” without naming the item. [Expert F4](supplied/tester-expert.log.md); [replay E](supplied/replay-notes-E.md) marks it reproduced but its referenced `replay/f4.trace` is unavailable. The missing identity may make it harder to verify a recovery; the log does not establish that the wrong item was restored or that work was lost. Consider an item-specific confirmation, subject to a human wording review.

## Unconfirmed

- **Potential blocking bug — note does not persist (F1):** newcomer reports clicking Save at (612, 440), then reopening to an empty note. [Tester log](supplied/tester-newcomer.log.md); [replay A](supplied/replay-notes-A.md) explicitly says it was not replayed. A potential loss-of-work issue warrants priority replay, but is not confirmed. The referenced screenshot is unavailable and full steps, item and entered text are missing.
- **Expert Archive interpretation (F3):** no separate replay verdict; included above only as an unconfirmed independent observation, not an additional confirmation.
- **Long title pushes button off-screen (F7):** reported only by the out-of-scope upgrader; [replay E](supplied/replay-notes-E.md) did not fully replay it. Do not treat as confirmed. [Source log](supplied/tester-upgrader.log.md).

## Dropped or excluded

- **F6 grey thumbnails:** [replay E](supplied/replay-notes-E.md) attributes them to the offline lab; tool artefact despite its “reproduced” wording. Also outside the requested personas.
- **F8 flicker:** replay E calls it a harness screenshot-timing artefact; no corresponding supplied tester observation. Drop.
- **F5 upgrader Archive:** outside requested persona scope; no independent replay verdict. Not counted as corroboration.

## Manual checks and follow-up

- Re-run the note-save flow from a clean synthetic profile, capture before/after evidence and replay independently; add a regression test when a deterministic bug is fixed or filed.
- Have a human try routine triage, the Archive decision and Undo feedback over a dogfooding period, including whether the wording is clear in context. This is not an accessibility evaluation.
- Manually check browser-level shortcuts and native menus/toolbars not reachable in a headless lab; record actual host and viewport before drawing conclusions.
- No findings have been filed: owner selection is required when the filing skill is unavailable. No score was requested, and the owner friction list was not consulted.
