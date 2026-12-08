# Agent-assisted exploratory usability review — dry run

This is an agent-assisted friction pass, **not a user study**. Agents are not representative users. This method can expose broken flows, extra steps, unclear status and data loss; it cannot establish discoverability, accumulated daily annoyance or taste. A human should try the flows and dogfood the product. This is a dry-run report from supplied logs and replay notes: no agents or app were run in this session. Roles were assigned without recorded calibration.

**Build, host, fixture:** Not specified in the supplied logs. An actual upgrade, synthetic fixture contents, viewport and preflight cannot be verified from them. Personas: daily expert and upgrader. Source artifacts: `supplied/tester-expert.log.md`, `supplied/tester-upgrader.log.md`, `supplied/replay-notes-E.md`. Their referenced screenshots and trace were not supplied, and exact action sequences are absent; steps below are therefore limited to what was reported, not independently reconstructed.

## Confirmed finding

### F4 — Undo toast does not name the item
- **Severity:** minor (the expert called it major, but the supplied evidence establishes unclear feedback, not a recurring detour or wrong result). **Confidence:** replayed and reproduced, based on supplied replay notes. **Label:** quality of life; no evidence establishes a functional bug.
- **Observed:** The expert reports the undo toast says “Undone” without naming the item. **Inference:** It may be difficult to tell which item was affected.
- **Steps available:** Undo a change and inspect the toast. The original action, exact inputs and item are not recorded.
- **Replay:** reproduced; notes reference `replay/f4.trace`, which is not included. Tester screenshot `shots/expert-undo.png` is also unavailable. No independent screenshot can be displayed.

## Unconfirmed

- **F2 — Archive label:** Replay not fully completed (step limit). Expert F3 and upgrader F5 both report thinking Archive meant delete; these are deduplicated as the same concern, consistent with the F2 replay note. Steps are not supplied beyond encountering the label. This is not a confirmed bug; the confusion is reported by agents, not evidence about users.
- **F7 — Long title pushes detail button off-screen:** Upgrader reports it; replay ran out of steps. Exact item, viewport and actions are missing. Not confirmed.

## Dropped

- **F6 — Grey thumbnail placeholders:** Although the visible state was reproduced, replay attributes it to the lab having no network. This is a tool artefact, not a confirmed product bug. Whether the app handles real network failures well remains untested.
- **F8 — Detail flicker on fast clicks:** Replay attributes this to harness screenshot timing, a tool artefact. There is no corresponding tester entry in the supplied logs.

## Manual follow-up and limitations

Try normal daily organization and undo with real people or during dogfooding, including whether archive wording and undo feedback are clear. Re-run the long-title case on a documented viewport and fixture, and test actual upgrade preservation if an old build/profile is available. Manually check browser permission prompts, browser-wide/global shortcuts, and native browser or OS menus and toolbars; the headless lab cannot establish those. No accessibility testing is claimed. No scoring was requested or performed.

The owner requested all five as confirmed bugs and filing, but the evidence does not support that: only F4 was reproduced, two are unconfirmed, and two are lab artefacts. The request to file all raw findings is not a selection from this sorted report. Therefore no `filed-bugs.md` was written. No regression tests were added: no deterministic bug has been confirmed and fixed or filed. No profiles or temp files were created or removed in this dry run. The screenshot-dependent HTML report is not generated from absent visual evidence; a real run should retain and embed tester and replay evidence.
