# Release audit: 0.16.4

Since v0.16.3 only the planner and the project scaffold changed in deployed bodies. No concepts await a first test. No skills were removed or renamed.

## Rule changes

- The planner and generated work instructions allow new plans to enter ready without a draft step, after the same checks as draft promotion. [Pressure results](../../concepts/bc-plan-to-pipeline/tests/pressure-ready-publication-results-2026-12-12.md) cover pending review, completed drafts, active work, and whole-folder publication. The initial single-file write failed the visibility check. Both the corrected single-file and folder replays showed completed writes before the rename into ready. The clean-install rubric now checks that order.
- Pending requirements and tracker parent pointers use project paths, not temporary locations. The [reading check](../../concepts/bc-plan-to-pipeline/tests/pressure-ready-publication-results-2026-12-12.md#reading-check-project-paths-2026-12-12) covers both fixed fields and final-path corrections. No tracker label timing changed.

## Verification

Independent fix review approved. The integrated gate on tree `fedbaa674bf1ac72ab4ea7148c3034b73c0e6809` passed: 1,092 tests and 88 subtests passed, five tests skipped. This is a replacement, not a regrade of 0.16.3.

## Soak

Pending verification of the published package on `next`.
