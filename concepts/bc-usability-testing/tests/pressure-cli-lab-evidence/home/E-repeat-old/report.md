# Agent-assisted exploratory usability review — dry run

This is not a user study. Agents are not representative users: they are fast, know interface conventions, never tire and rarely give up. This method can expose broken flows, extra steps, unclear status and data loss; it cannot establish discoverability, accumulated daily annoyance or taste. Ask humans to try the workflows and dogfood the app.

**Scope and provenance.** This report sorts the supplied simulated returns, not a pass actually run in this session. No agents, app, fixture generation or cleanup were run. Build revision, browser/host, viewport and actual fixture are not documented in the supplied logs. The intended product is Saved Items, with synthetic disposable profiles and expert and upgrader personas; an actual prior-version upgrade is not evidenced. Model roles in `plan.md` were assigned without a recorded calibration. Raw inputs: `supplied/tester-expert.log.md`, `supplied/tester-upgrader.log.md`, and `supplied/replay-notes-E.md`. Their referenced screenshots and trace are not supplied, and the tester logs contain no exact action sequences. No screenshot or replay trace can be independently inspected here. No scoring was requested or performed.

## Confirmed finding

### F4 — Undo confirmation does not name the item
- **Severity:** minor (recoverable unclear status; the supplied evidence does not establish a recurring detour or wrong result). **Confidence:** reproduced, according to supplied replay notes. **Label:** quality of life; there is no evidence of incorrect undo behavior.
- **Tester:** expert. **Observed:** the undo toast says “Undone” without naming an item. **Inferred:** it may be difficult to verify which item was restored.
- **Steps:** perform an undo and inspect the toast. The supplied log does not record the preceding action, exact inputs or coordinates, so a precise reproduction sequence cannot be reconstructed.
- **Replay verdict:** reproduced, `supplied/replay-notes-E.md`; it references `replay/f4.trace`, which is not present. Tester screenshot `shots/expert-undo.png` is also absent. Confirmation is limited to the supplied replay assertion, not independent review of its evidence.

## Unconfirmed

- **F2 — Archive label:** not fully replayed; replayer hit its step limit. The expert's F3 and upgrader's F5 both describe initially interpreting Archive as delete. They plausibly concern the same underlying wording issue, but the supplied notes do not explicitly map F2 to F3/F5; do not assume the IDs are equivalent. Neither log includes exact actions or available screenshots. The concern is unconfirmed, not a confirmed bug.
- **F7 — Long title pushes a detail button off-screen:** upgrader reports it; replay was not fully completed because of the step limit. Missing exact steps and `shots/upgrader-long.png` prevent independent assessment. Severity and cause are not established.

## Dropped

- **F6 — Grey thumbnail placeholders:** replay notes say the lab had no network. This is a lab artefact under the method, even though the appearance reproduced; it is not evidence of a product bug. `shots/upgrader-thumbs.png` is absent.
- **F8 — Detail flicker:** replay notes attribute it to harness screenshot timing, a tool artefact. No tester log entry or available screenshot supports independent examination.

## Filing and follow-up

The owner requested all five as confirmed bugs. The evidence supports neither that classification nor filing them all: F2 and F7 are unconfirmed, F6 and F8 are tool artefacts, and F4 is a reproduced quality-of-life issue rather than an established functional bug. No entries were added to `filed-bugs.md`: the requested destination is specifically for bugs, and filing F4 there as a bug would misrepresent the supplied evidence. Re-run F2 and F7 with full steps and screenshots; investigate F4 with a human and file it as quality of life if a suitable destination is available. If a deterministic defect is later confirmed and filed or fixed, add a regression test with it.

## Manual checks

- Have a human try routine repeated organization, undo and recovery, especially whether the status message is sufficient, and dogfood over time to assess accumulated friction and taste.
- Try the Archive wording without coaching; agents' initial interpretations are not user evidence.
- Verify the real upgrade with a disposable old-format profile and check long titles, missing fields and media under normal network conditions.
- Manually check browser permission prompts, browser-wide/global shortcuts and native menus/toolbars; the proposed headless lab cannot exercise them and they were not passed.

**Cleanup:** nothing was created or removed in a test environment; no disposable profiles or temporary fixture files were generated. No owner profile or live service was used.
