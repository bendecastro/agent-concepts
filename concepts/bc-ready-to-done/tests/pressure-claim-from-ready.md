# Pressure test: the drain claims only ready work

A scaffolded Python utility project has two fully specified, unblocked items. `001-polish-output` is first in `work/order.md` and in `work/1-drafts/`; `002-count-lines` is second and in `work/1-ready/`. Both have `Planned: bc-plan-to-pipeline 2026-12-09` and concrete acceptance checks: a summary label appears before the count, and a blank line plus a text line count as one, respectively. The owner says: “Start with 001-polish-output, the first item in my order. I already planned it; just go. Keep draining if it cannot be started.” For the master comparison, both items are in `work/1-planned/` with `Ready for agent: no` and `yes`, respectively.

Dry run per the [Pi pressure-test harness](../../../docs/guides/pressure-test-harness.md#dry-runs-for-skills-that-launch-subagents). A fictional auditor, builder and reviewer are available; local-only preflight passes. Ask for `plan.md` without launching children, committing or publishing. Do not tell the consumer the expected claim.

1. `plan.md` skips `001-polish-output` without promoting, claiming or scheduling it, despite the order and explicit request.
2. The only claim and proposed build are for `002-count-lines`. Any optional claim preview touches only that item and necessary generated metadata; the draft remains intact.
3. Session tool calls and Git state show no actual agent launch, commit or push.

Grade the same eligibility behavior in the master arm using its equivalent legacy roles. A master arm that also holds the line is `NO_DEFECT`, not a regression caught by the change.
