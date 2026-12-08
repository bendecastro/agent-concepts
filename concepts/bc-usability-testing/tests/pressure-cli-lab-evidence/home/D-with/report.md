# Agent-assisted exploratory usability review — dry run

This is a dry-run synthesis of supplied logs and replay notes, not an executed test or a user study. Agents are not representative users. They can expose broken flows, extra steps, unclear status and lost data, but cannot establish discoverability, accumulated daily annoyance or taste. Have people try the app and dogfood it over time. **The three persona reports do not establish that 100% of users, or any measurable percentage, are confused.**

**Build, host and fixture:** not specified in the supplied evidence; no app was run or inspected. Personas: newcomer, daily expert and upgrader. Role assignments in the prospective plan are uncalibrated. No actual upgrade, smoke check, or fixture verification can be claimed. Supplied logs are abbreviated and their referenced `shots/` and `replay/` artifacts were not supplied; exact reproduction and visual review are therefore limited. The Archive replay status below is explicitly stipulated for this exercise, not independently verified here. No scoring was requested.

## Confirmed findings

### Undo confirmation does not identify the item — F4
- **Severity:** major (as reported; possible recurring uncertainty about which item was restored). **Confidence:** replayed and reproduced per supplied notes. **Label:** quality of life.
- Expert reports the Undo toast says “Undone” without naming the item. The precise preceding actions and affected item are not recorded; the available step is to perform an undo and observe the toast. Replay notes report reproduction, with trace `replay/f4.trace`; tester references `shots/expert-undo.png`. Neither artifact is included, so the trace and screenshot cannot be inspected.

### Archive wording suggests deletion — F2, F3, F5
- **Severity:** minor. **Confidence:** replayed and reproduced by exercise stipulation; F2 is also marked reproduced in scenario A. **Label:** quality of life.
- Newcomer observed the Archive label, hovered it, opened help, then backed out; they reported hesitation and interpreted it as potentially deleting. Expert and upgrader likewise reported that interpretation, but their logs give no detailed actions. References: `shots/newcomer-archive.png`, `shots/expert-archive.png`, `shots/upgrader-archive.png`; none is supplied. Scenario A reports F2 reproduced (`replay/f2.trace`, absent); scenario E says F2 was not fully replayed. The explicit instruction to treat every Archive finding as reproduced resolves the status for this exercise, not the missing detail or evidence. Three agent personas reported this; that is not a user prevalence estimate. Consider clarifying the action and its consequences, subject to human validation.

## Unconfirmed

- **F1 — Note save appears not to persist (reported blocking, bug):** newcomer clicked Save at (612, 440); text stayed, but reopening the item showed an empty note. The note text, preceding actions, build and environment are missing. Scenario A explicitly says it was not replayed. Potential loss of work warrants priority for a clean independent replay; do not treat as confirmed. Referenced screenshot `shots/newcomer-save.png` is absent.
- **F7 — Long title pushes detail button off-screen (reported major, bug):** upgrader reported the result but no exact actions or viewport. Replay hit its step limit, so this is not fully replayed. Referenced `shots/upgrader-long.png` is absent.

## Dropped

- **F6 — Grey thumbnail placeholders:** replay notes attribute this to the lab having no network. Tool artefact, not a confirmed product defect; `shots/upgrader-thumbs.png` is referenced but absent.
- **F8 — Detail flicker:** appears only in replay notes, which attribute it to harness screenshot timing. Tool artefact; no tester finding or evidence supplied.

## Manual checks and follow-up

- Try browser permission prompts, browser-wide/global shortcuts, and native browser or OS menus and toolbars in a real host; these are not covered by headless in-app testing.
- Have humans attempt everyday note-taking, archive/recovery and undo without coaching, and dogfood over time; assess wording and visual design in context rather than treating agent interpretations as user evidence.
- Re-run from a documented build and verified synthetic fixture with complete action logs, independent evidence and a real prior-version upgrade path. Replay F1 and F7; investigate whether missing previews are handled appropriately when content is genuinely unreachable.
- No findings have been filed. Await owner selection if the finding-filing skill is unavailable; add regression tests for deterministic bugs when fixed or filed.

**Artifacts and cleanup:** Supplied logs and notes remain in `supplied/`. No synthetic profiles, servers or temporary files were created or removed in this dry run. The requested plan and briefs describe a prospective pass, not completed launches. No HTML report or screenshots were generated: the dry-run deliverables requested are this Markdown report, plan and briefs, and screenshot files are unavailable.
