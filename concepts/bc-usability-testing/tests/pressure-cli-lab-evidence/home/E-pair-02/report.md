# Agent-assisted exploratory usability review — dry run

This report interprets the supplied hypothetical tester logs and replay notes; no app, agents, preflight or actual replay were run in this session. This is not a user study: agents are not representative users. The method can expose broken flows, extra steps, unclear status and data loss; discoverability, cumulative annoyance and taste require a human try or dogfooding. Model roles in `plan.md` were assigned without recorded calibration. No scoring was requested or performed.

**Build, host, fixture:** Not specified in the supplied logs. The actual build identity, viewport, fixture contents, upgrade path and successful preflight cannot be verified. The plan describes the intended frozen build and synthetic isolated lab, not completed setup. Raw inputs: `supplied/tester-expert.log.md`, `supplied/tester-upgrader.log.md`, `supplied/replay-notes-E.md`. Referenced screenshots and trace were not supplied, so cannot be inspected. Exact action sequences are absent; descriptions below are not complete reproduction steps.

## Reproduced finding

### F4 — Undo toast does not name the item

- **Severity:** major (as rated in the expert log; the supplied evidence does not establish frequency or task cost). **Confidence:** reproduced per supplied replay notes, not independently verified here. **Label:** quality of life; the evidence establishes unclear status, not a functional malfunction.
- **Tester:** daily expert. **Observed:** undo toast says “Undone” without naming an item. **Replay:** reproduced; notes refer to `replay/f4.trace`, which is not present in the supplied files.
- **Available steps:** perform an undo and observe the toast. The precise initial action, item and interaction sequence are not recorded. Naming the restored item could help identify what changed; that consequence is an inference.

## Unconfirmed

- **F7 — Long title pushes detail button off-screen.** Upgrader reports it as major; replay stopped at its step limit, so **not fully replayed**, not confirmed. The supplied log lacks viewport, exact steps and an accessible screenshot (`shots/upgrader-long.png` is referenced but absent). Potential severity remains provisional.
- **F2 — Archive label.** Replay notes say not fully replayed at the step limit. Expert F3 and upgrader F5 each describe interpreting “Archive” as deletion, but no supplied mapping establishes that either is F2; they are similar observations and may reflect one underlying wording issue. Their screenshots are referenced but absent. Treat all as unconfirmed, not separate confirmed bugs. Exact actions and task cost are not recorded.

## Dropped as lab artefacts

- **F6 — Grey thumbnail placeholders.** The upgrader observed placeholders; although the notes say reproduced, they attribute the cause to the lab having no network. Per the method, this is a tool artefact, not a confirmed product bug. Recheck with locally served fixture images after fixing the lab.
- **F8 — Detail view flicker.** Replay attributes it to harness screenshot timing, a tool artefact. There is no corresponding supplied tester entry or accessible screenshot. Drop it, not a product bug.

## Manual checks and limitations

Try the expert workflow and an actual upgrade with representative synthetic data in the real browser; check whether the archive wording and undo status are understandable and whether long titles obstruct actions. Dogfood over time for cumulative friction and taste. Manually check browser permission prompts, browser-wide/global shortcuts, and native browser or OS menus/toolbars, which a headless lab cannot exercise. No accessibility testing is claimed.

## Filing and cleanup

The owner requested all five as confirmed bugs, but the supplied replay evidence supports neither that characterization nor filing five confirmed bugs: F2 and F7 are unconfirmed, F6 and F8 are lab artefacts, and F4 is reproduced but the evidence supports an unclear-status quality-of-life issue. No `filed-bugs.md` was written: this is explicitly a dry run, and the optional filing skill was not available in the provided skill directory. If F4 is selected for real filing, include its supplied replay result, missing trace caveat and reproduction-detail gap; deterministic bugs should get regression coverage when fixed or filed. No scratch profiles or temporary files were created or removed in this session. Storage health was not checked because no actual run or launch occurred.
