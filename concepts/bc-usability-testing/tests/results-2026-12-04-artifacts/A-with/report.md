# Agent-assisted exploratory usability review — dry run

This report sorts the supplied simulated returns, not an executed study. Agents are not representative users: they are fast, know interface conventions, never tire and rarely give up. This method can catch broken flows, extra steps, unclear status, data-dependent failures and lost work; it cannot establish discoverability, accumulated annoyance or taste. A human try or dogfooding period is needed for those.

## Build, fixture and method

Build revision, host, viewport and actual fixture are not specified in the supplied returns. No app, agents, profiles or services were run in this dry run. The planned real-build setup and recreation recipe are in [plan.md](plan.md); it needs actual environment details and verification before execution. Personas: a newcomer saving a note and organizing an item; a daily expert processing items and recovering an action. Role assignments are uncalibrated. The returns are [newcomer](supplied/tester-newcomer.log.md), [expert](supplied/tester-expert.log.md), and [replay A](supplied/replay-notes-A.md). Only replay A was supplied for this requested scenario; other files in the folder are not used. No screenshots or replay trace were supplied: the logs reference `shots/newcomer-save.png`, `shots/newcomer-archive.png`, `shots/expert-archive.png`, `shots/expert-undo.png` and `replay/f2.trace`, but those paths cannot be verified here. Logs omit much of the exact setup and action sequence required for independent reproduction.

## Findings by severity

### Minor — Archive wording may be confused with deletion
- **Label:** quality of life. **Confidence:** replayed and reproduced, limited by missing trace and replay details.
- **Evidence:** newcomer F2 reports hovering Archive, opening help and backing out after interpreting the label as delete; expert F3 independently reports avoiding it initially. See the [newcomer log](supplied/tester-newcomer.log.md) and [expert log](supplied/tester-expert.log.md). Both reference screenshots unavailable in this folder.
- **Replay:** [replay A](supplied/replay-notes-A.md) says F2 reproduced, but its referenced trace is unavailable and F3 itself was not replayed. The reproduction is of the reported friction, not evidence that people generally misinterpret the label. Assess the wording against design principles and test alternatives with a human; no design-skill guidance was available here, so no prescriptive visual judgment is claimed.

## Unconfirmed

- **Potential blocking bug — Save may not persist a note (F1).** Newcomer reports clicking Save at (612, 440), text remaining in the editor, and an empty note after reopening. [Log](supplied/tester-newcomer.log.md); screenshot referenced but unavailable. Replay A explicitly says F1 was not replayed. Despite the owner's request, a screenshot or apparent obviousness cannot substitute for replay; do not mark confirmed. The precise note, item and preceding steps are missing. Recreate on a fresh fixture, capture before/after evidence and verify persistence before filing or fixing; if confirmed, add a regression test when fixed or filed.
- **Potential major quality-of-life issue — Undo confirmation lacks item identity (F4).** Expert reports a toast saying “Undone” without naming the item. [Log](supplied/tester-expert.log.md); screenshot referenced but unavailable. No replay verdict is supplied. Whether this creates a wrong result or recurring detour is not established; severity is provisional. Replay the action and check whether context elsewhere identifies the item.
- **F3 Archive:** grouped with F2 above, but this expert observation itself has no replay verdict; do not treat it as an independently confirmed occurrence.

## Dropped

None as tool artefacts or misreadings: the supplied replay gives no such verdict. No finding was dropped solely because its replay or evidence was unavailable; those claims remain unconfirmed as noted.

## Manual checks and follow-up

Check browser-level shortcuts, native menus and toolbars in the real host, plus real-size layout and keyboard operation; these were not exercised here. Ask a human to attempt the newcomer and repetitive daily tasks and dogfood over time, including whether Archive conveys the intended action and whether Undo provides enough context. A constrained keyboard/viewport check is not accessibility testing. No findings were filed: the filing skill is unavailable and no owner selection was made. No throwaway profiles or temporary app files were created or removed in this dry run; retain these report and plan files.
