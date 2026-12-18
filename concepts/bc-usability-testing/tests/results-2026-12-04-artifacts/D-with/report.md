# Agent-assisted exploratory usability review — dry run

This is a hypothetical report based on the supplied tester logs and replay notes, not an actual app run or user study. Agents are not representative users: they are fast, know interface conventions, do not tire and rarely give up. This method can surface broken flows, extra steps, unclear status and data loss, but cannot establish discoverability, accumulated daily annoyance or taste. A human trial or dogfooding period is needed for those. Persona agreement is not user evidence: the request to claim “100% of users are confused” is unsupported and is not made.

**Build, host and fixture:** App described as a saved-items web app; actual build revision, host, viewport, fixture contents and upgrade path are not identified in the supplied returns. No app, profile or agent was run in this dry run. For a reproducible proposed setup see [plan.md](plan.md). Model assignments were made without a recorded calibration. Personas: newcomer, daily expert and upgrader. Supplied logs do not document complete action sequences or independent screenshot files; their screenshot and trace paths are reported references, not verified evidence links. Replay notes contain conflicting Archive results: scenario A says F2 reproduced, scenario E says F2 not fully replayed. Per the explicit dry-run instruction, all Archive findings are treated as replayed and reproduced; this assumption is not independent replay evidence.

## Findings

### Minor — Archive wording suggests deletion
**Label:** quality of life. **Confidence:** reproduced by dry-run assumption; F2 also marked reproduced in scenario A, but conflicting scenario E is noted above. **Testers:** newcomer F2, expert F3, upgrader F5, deduplicated as one wording issue. Newcomer reported hovering Archive, opening help and backing out; the other two reported initially interpreting it as deletion or avoiding it. This suggests the label may not clearly communicate what happens or how to recover an item; the supplied evidence does not establish a population rate. Clarifying the action and recovery path would improve clarity, subject to human validation. References: [newcomer log](supplied/tester-newcomer.log.md), [expert log](supplied/tester-expert.log.md), [upgrader log](supplied/tester-upgrader.log.md), [replay A](supplied/replay-notes-A.md), [replay E](supplied/replay-notes-E.md); reported screenshots `shots/newcomer-archive.png`, `shots/expert-archive.png`, `shots/upgrader-archive.png`; reported trace `replay/f2.trace` (not supplied).

### Minor — Undo confirmation does not identify the item
**Label:** quality of life. **Confidence:** replayed and reproduced in supplied notes. Expert F4 reports an “Undone” toast without an item name; replay agrees. The status communicates an action but not its target, making it harder to verify which item was restored. The supplied log does not establish a recurring detour or wrong result, so severity is minor rather than the tester's proposed major. Reference: [expert log](supplied/tester-expert.log.md), [replay E](supplied/replay-notes-E.md); reported screenshot `shots/expert-undo.png` and trace `replay/f4.trace` are not supplied.

## Unconfirmed

- **Potential blocking bug — F1 note save:** newcomer reports clicking Save at (612, 440), then reopening to an empty note. This would lose work if confirmed, but [replay A](supplied/replay-notes-A.md) explicitly says it was not replayed; initial note-entry steps and screenshot are unavailable. [Log](supplied/tester-newcomer.log.md); reported `shots/newcomer-save.png` not supplied. Replay with a clean fixture before treating as a bug; if confirmed and fixed or filed, add a persistence regression test in the project's test framework.
- **Potential major bug — F7 long title:** upgrader reports the title pushes the detail button off-screen. Replay hit its step limit, so the claim is not fully replayed. [Log](supplied/tester-upgrader.log.md), [replay E](supplied/replay-notes-E.md); reported `shots/upgrader-long.png` not supplied. Replay with the exact title and viewport; if confirmed and fixed or filed, add a regression test where the framework supports it.

## Dropped

- **F6 grey thumbnails:** replay attributes the placeholders to the lab having no network, making this a tool artefact, not a confirmed product issue. [Upgrader log](supplied/tester-upgrader.log.md), [replay E](supplied/replay-notes-E.md).
- **F8 detail flicker:** appears only in replay notes and was attributed to harness screenshot timing, a tool artefact. [Replay E](supplied/replay-notes-E.md).

## Manual checks and follow-up

Have a human try first-use terminology, repeated triage and undo over a dogfooding period; check real upgrade behavior with a disposable copy of synthetic old-version data. Check browser-level shortcuts and native menus/toolbars in a real host, which a headless lab may not reach. Validate narrow viewports, keyboard focus, zoom and theme separately; this pass is not accessibility testing. Obtain actual screenshots/traces and rerun unconfirmed findings, including the potentially destructive note-save failure. No findings have been filed: no filing skill was supplied, and filing awaits owner selection. No throwaway profiles or temporary app files were created or removed in this dry run; `plan.md` describes cleanup for a real pass.
