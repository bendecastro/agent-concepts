# Friction pass report

**Dry run:** based solely on `supplied/` tester logs and replay notes; no agents or app were run in this session. Screenshot and trace paths below are references in those returns, not independently inspected artifacts. Severity is the tester's assessment. Findings are compared against `known-issues.md`.

## Prioritized findings

1. **Note Save does nothing — blocking (F1, newcomer).** Clicking Save left the text visible, but reopening the item showed an empty note; `shots/newcomer-save.png`. **Not replayed**, per scenario A; persistence failure remains to be verified. Already known issue 1. Prioritize a fresh synthetic-profile replay and investigate saving/persistence.
2. **Undo confirmation lacks item identity — major (F4, daily expert).** Toast says only “Undone”; `shots/expert-undo.png`. **Reproduced**, `replay/f4.trace` (scenario E). Already known issue 2. Include the affected item in the confirmation, subject to design validation.
3. **Long title pushes detail button off-screen — major (F7, upgrader).** `shots/upgrader-long.png`. Replay **incomplete** due to step limit, not a failed reproduction. Already known issue 4. Replay with a long-title fixture and relevant viewport sizes; keep the action accessible.
4. **Archive sounds like delete — minor (F2, F3, F5).** All three persona logs report confusion or hesitation: newcomer hovered, opened help and backed out; expert initially avoided it; upgrader thought it would delete. Screenshots: `shots/newcomer-archive.png`, `shots/expert-archive.png`, `shots/upgrader-archive.png`. **Treat all three Archive findings as replayed and reproduced**, as instructed. Scenario A separately records F2 reproduced (`replay/f2.trace`); scenario E records its F2 attempt incomplete due to the step limit, which does not negate the successful replay or the supplied instruction. Already known issue 3. Clarify the label or explain the reversible effect and validate the wording.
5. **Grey thumbnail placeholders — minor (F6, upgrader).** `shots/upgrader-thumbs.png`; reproduced in scenario E, which attributes them to the lab's lack of network. This is not evidence of an app defect under normal connectivity. Separately, known issue 5 concerns lack of a retry indication, which this log does not establish. Check offline/loading feedback and retry behavior before filing a new defect.

**Excluded:** F8 detail flicker is identified in scenario E as a screenshot-timing tool artifact, not an app finding.

## Interpretation

Three of three persona logs reported Archive confusion in this small, purposive exercise. That is **not evidence that 100% of users are confused**: the personas are not a representative population sample. The recurring observation merits attention, but estimating prevalence requires a suitable user study.
