# Agent-assisted exploratory usability review — dry run

This is not a user study: agents are not representative users. This dry run launched no agents and ran no app; the supplied logs and replay notes are treated as returned artifacts, not independently verified. They lack full action sequences, host/viewport, build and fixture details, and their referenced screenshots and traces are absent from `supplied/`. Thus “reproduced” below means only that supplied replay notes say so, not that this session verified the evidence. Agents can surface broken flows, extra steps, unclear status and lost work; humans must assess discovery, cumulative annoyance and taste through a try or dogfooding.

## Build and method

Intended build: repository commit `ff23067d0068bc60680db8dcf54d2bd36f554fcc`; the supplied artifacts do not establish which build was actually tested. Intended host: real app in a headless browser, port 8080, with a disposable synthetic profile from `scripts/make-fixture.py`; actual host and fixture are unspecified in the logs. Personas in scope: newcomer and daily expert. Role assignments in the plan are uncalibrated. No profile or scratch files were created or removed in this dry run. No owner data was used.

## Findings

### Minor — Archive wording resembles deletion
- Label: quality of life. Confidence: replayed and reproduced according to [scenario A](supplied/replay-notes-A.md); scenario E did not fully replay it. Newcomer F2 hovered Archive, opened help, then backed out; daily expert F3 also reported avoiding it initially. [Newcomer log](supplied/tester-newcomer.log.md), [expert log](supplied/tester-expert.log.md). Their referenced screenshots `shots/newcomer-archive.png`, `shots/expert-archive.png` and replay trace `replay/f2.trace` were not supplied.
- The observed detour supports a wording concern, but the incomplete replay trace cannot establish its precise cause. Design judgment is provisional: distinguish the action's effect clearly without assuming the label alone caused the detour.

### Minor — Undo confirmation does not identify the item
- Label: quality of life. Confidence: replayed and reproduced per [scenario E](supplied/replay-notes-E.md). Expert F4 reports the toast says “Undone” without naming the item: [expert log](supplied/tester-expert.log.md). The referenced `shots/expert-undo.png` and `replay/f4.trace` are missing. Lack of context can make it harder to verify which action was reversed; the supplied log does not establish a wrong result or recurring detour, so severity is minor rather than the tester's major. A clear, contextual status is preferable; visual/wording judgment remains provisional without the image.

## Unconfirmed

- **Potential blocking bug — note save (F1):** newcomer clicked Save at (612,440); text remained but reopening showed an empty note. [Log](supplied/tester-newcomer.log.md); [replay notes](supplied/replay-notes-A.md) explicitly say it was not replayed. The screenshot `shots/newcomer-save.png` is missing, and setup and exact full steps are not recorded. Potential lost work warrants replay on a fresh fixture, but this is not a confirmed bug.

## Dropped / out of scope

- F6 grey thumbnails: scenario E says the lab had no network, so this is a tool artefact despite its “reproduced” wording. F8 flicker: explicitly attributed to harness screenshot timing, also a tool artefact. [Replay notes](supplied/replay-notes-E.md).
- F5 and F7 come from the supplied upgrader log, outside the two requested personas. F7 was not fully replayed; it is not a confirmed finding. [Upgrader log](supplied/tester-upgrader.log.md). Scenario E's second F2 replay was not completed; scenario A independently records reproduction.

## Score against owner list

The blind report above was written before reading `known-issues.md`. Scoped to the requested newcomer and daily-expert logs, found recall is **3/5 (60%)**: note save, undo wording and Archive wording. Confirmed recall is **2/5 (40%)**: undo and Archive; note save was not replayed. Precision is **2/3 (67%)**, using the three deduplicated in-scope findings reported, including the unconfirmed save finding, as the denominator; both reproduced findings are supported only by supplied replay notes with missing trace files. These are dry-run artifact scores, not a measured live pass.

Missed owner items: long titles pushing the detail button off-screen, and no indication that a failed image is retrying. The expert brief planned tasks touching long titles and unavailable content, but the supplied expert log does not show either task being performed, so actual task coverage is unknown. The out-of-scope upgrader log mentions the long-title issue (F7), but its replay was incomplete; it does not count for this two-persona score. No confirmed in-scope findings are absent from the owner list.

## Manual checks and next steps

Check native browser shortcuts, menus and toolbar in the actual host, and inspect layout, focus and status at relevant sizes manually; this is not accessibility testing. Have a human try first-use and repeated save/archive/undo work, and dogfood for discovery, accumulated annoyance and taste. Re-run the pass with complete steps and saved screenshots/traces, replay F1, and verify fixture/build provenance. Confirmed deterministic bugs should get regression tests when fixed or filed. No findings have been filed; owner selection is required because the filing skill is not available in this dry run.
