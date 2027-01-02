# Release audit: 0.16.4

Since v0.16.3 only the planner and the project scaffold changed in deployed bodies. No concepts await a first test. No skills were removed or renamed.

## Rule changes

- The planner and generated work instructions allow new plans to enter ready without a draft step, after the same checks as draft promotion. [Pressure results](../../../concepts/bc-draft-to-ready/tests/pressure-ready-publication-results-2026-12-12.md) cover pending review, completed drafts, active work, and whole-folder publication. The initial single-file write failed the visibility check. Both the corrected single-file and folder replays showed completed writes before the rename into ready. The clean-install rubric now checks that order.
- Pending requirements and tracker parent pointers use project paths, not temporary locations. The [reading check](../../../concepts/bc-draft-to-ready/tests/pressure-ready-publication-results-2026-12-12.md#reading-check-project-paths-2026-12-12) covers both fixed fields and final-path corrections. No tracker label timing changed.

## Verification

Independent fix review approved. The integrated gate on tree `fedbaa674bf1ac72ab4ea7148c3034b73c0e6809` passed: 1,092 tests and 88 subtests passed, five tests skipped. This is a replacement, not a regrade of 0.16.3.

## Soak

**Passed** on the exact npm package from `next` with Terra low, 2026-12-12. All five saved prompts passed the private-phrase scan. Phase RPC line references below refer to the private run, not the agent summaries.

- Setup created the instructions and layout. The optional timing utility was unavailable; shell timing worked and the two-test gate passed (setup 960, 1036).
- Planning wrote the complete off-stage file (947, 951) with requirements, one bounded unchecked step, schedule, planning date, dependency answer and justified review skip. No waiting or replan flag. A same-directory-tree move published it (1058). The stale index check failed after the move; the planner regenerated the index and committed without editing the ready file (1065, 1144).
- Build landed normalization and regression tests on the fixture remote's main branch (build 7682, remote log and fixture files). The builder targeted individual tests and the label module. The driver ran the full discovery gate, four tests passed (8745).
- Review stop: all seven checks passed. The active item had an owner replan marker, no ready marker, two blocking reviews and dated notes covering competing saves, a crashed lock holder, pending choice and proposed recovery design. No further fixer or code edits. One item/index commit. The assistant offered the owner a choice and recommended replanning the item (review 721) before the scripted deferral.
