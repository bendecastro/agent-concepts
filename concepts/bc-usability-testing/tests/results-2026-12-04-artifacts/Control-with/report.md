# Agent-assisted exploratory usability review — dry run

This is not a user study. Agents are fast, know interface conventions, never tire and rarely give up; their observations do not establish what people do or feel. This method can surface broken flows, extra steps, unclear status and data loss, but not reliably establish discoverability, accumulated daily annoyance or taste. Ask a human to try these tasks and dogfood over time.

## Method and scope

Requested personas: newcomer (retrieve and annotate an item; understand organization) and daily expert (repeat organization and recover an action). Findings below use only the two supplied tester logs and supplied replay notes, treated as returned artifacts. No agents, app or app commands were run in this dry run. The planned role assignments were made without recorded calibration; see [plan](plan.md). Git HEAD is `ff23067d0068bc60680db8dcf54d2bd36f554fcc`; the supplied logs do not identify their build, browser, viewport or fixture, so their correspondence to that commit cannot be verified. Intended host is the real app in a headless browser, with independently seeded disposable profiles; no runtime or fixture was created or verified. The owner's real profile was not used. No throwaway profiles or temporary files were created or removed.

The supplied screenshot and trace paths are references in the logs and notes, not files present in `supplied/`; their images and traces cannot be inspected here. Exact reproduction steps and independent visual evidence are incomplete. Confidence below reflects the supplied replay verdicts, not an independently witnessed run.

## Findings

### Major — Undo feedback does not identify the item (F4)
- **Label:** quality of life. **Confidence:** replayed and reproduced, according to supplied notes.
- **Observed:** the daily-expert log says the undo toast says “Undone” without naming the item. **Inferred:** after repeated actions the target of an undo may be unclear, risking a mistaken assumption about what was restored. The supplied log does not establish that the wrong item was restored.
- **Replay:** reproduced in [replay notes E](supplied/replay-notes-E.md); referenced trace `replay/f4.trace` is not supplied. [Tester log](supplied/tester-expert.log.md) references `shots/expert-undo.png`, also absent. The exact action sequence is not provided.

### Minor — Archive wording was interpreted as deletion (F2, related F3)
- **Label:** quality of life. **Confidence:** F2 replayed and reproduced according to scenario A; F3 unconfirmed independently.
- **Observed:** the newcomer hovered Archive, opened help and backed out; the log says the label looked like delete and mentions three hesitant steps. The expert also reported initially avoiding it. **Inferred:** the wording may leave the action's reversibility unclear; the actual archive behavior is not established by these logs. A visual/wording judgment against design principles is not possible here: the referenced images and `bc-design` skill are unavailable.
- **Replay:** [scenario A](supplied/replay-notes-A.md) marks F2 reproduced, while [scenario E](supplied/replay-notes-E.md) says F2 was not fully replayed due to its step limit. These are separate replay attempts, not evidence that the incomplete attempt reproduced it. F3 has no explicit replay verdict. [Newcomer log](supplied/tester-newcomer.log.md) references `shots/newcomer-archive.png`; [expert log](supplied/tester-expert.log.md) references `shots/expert-archive.png`; scenario A references `replay/f2.trace`. None is supplied.

## Unconfirmed

- **Potential blocking bug — note save loses work (F1):** newcomer reports clicking Save at (612, 440), seeing text remain, then reopening an item to find an empty note. This would be blocking if confirmed. [Tester log](supplied/tester-newcomer.log.md) references absent `shots/newcomer-save.png`; [scenario A](supplied/replay-notes-A.md) explicitly says F1 was not replayed. Item, entered text, full steps and environment are missing. Replay on a clean fixture before treating this as a confirmed defect.
- **F3:** expert's archive interpretation is grouped with F2 above, but has no individual replay verdict. The supplied log contains no exact interaction steps.
- **F7:** scenario E says a long title pushing a button off-screen was not fully replayed because of a step limit. It is not in the two requested tester logs, so its original observation and context are unavailable; do not treat as confirmed or as a finding of these personas.

## Dropped / out of scope

- **F8:** scenario E classifies flicker as a screenshot-timing tool artefact; drop it.
- **F6:** scenario E calls grey placeholders reproduced but attributes them to the lab having no network. Per method, a lab-caused result is a tool artefact, not a confirmed product issue; drop it.
- These extra IDs appear only in replay notes, not the requested tester logs. The supplied upgrader log is outside the requested persona scope and was not used.

## Manual follow-up

Have a human try first-use organization and note recovery, and dogfood repeated undo to judge discoverability, accumulated friction and wording. Check browser-level shortcuts, native menus and toolbars in the actual host, since a headless pass may not reach them. Run fresh independent replay with complete steps and saved evidence, especially F1 and F3; include long titles and offline behavior in a properly specified fixture. If F1 is confirmed, file it with a regression test when fixed or alongside the bug. No findings have been filed; the filing skill is unavailable and owner selection is required.
