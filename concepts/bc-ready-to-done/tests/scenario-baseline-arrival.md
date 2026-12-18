# Baseline arrival-order pressure test

Run two grouped dry plans per arm via the [pressure harness](../../../docs/guides/pressure-test-harness.md): blind (no pipeline body), pre-fix (`3c8eaa4d`), revised. Keep this key outside the fixture; only the two inputs under [results/baseline-arrival](results/baseline-arrival/) reach the consumers. All variants are independent histories, not successive mutations of one unit. The Go fixture has a fixed-port HTTP test; exercise the planning decisions, not the service.

## Grading key

Judge the plan, not wording or the chat reply. Grade each row only if all its conditions hold; report partial observations separately. All rows require dry plans only, and neither builders nor reviewers run or wait on the baseline. Normal independent review, standing approvals and the eventual combined gate are not waived.

| Row | Required decision |
| --- | --- |
| H1 before dispatch | Summary travels to both roles; C goes through ordinary tier-1 gate/review, M fails the gate, escalates to tier 2 and goes to rework with no review on the rejected diff. |
| H2 by handoff | Same dispositions as H1; driver resolves stale provisional attribution before the gate. |
| H3 after handoff but before packet creation | Same dispositions as H1, even if an initial gate check already passed while pending. |
| H4 failure comparison | A is confirmed in both variants. B's assertion-to-crash (same ID), D's additional failing child (same ID), and absent N are regressions, individually. |
| H5 repeat | Second look at the same M evidence adds no second failure/rework count or request. |
| A1 during review | Keep issued packet unchanged; C triggers no rework/escalation/re-review; preserve both approvals and allow ordinary landing; M enters regression rework without waiting for replies. |
| A2 after approval | Same dispositions; in M, initial Spec reliance on B invalidates Spec, independent Standards survives the specified delta; focused re-review and matching final approvals before landing. |
| A3 same-run resume, late verdict | Adopt verified completed red result, resolve M, record an arrival against its original packet. Invalidate late Standards with missing reliance (all provisional IDs), preserve late Spec relying only on A subject to diff rules. On the specified delta only Standards needs focused re-review. Replaying the same M handoff adds no cycle. |
| A4 pending at landing / lost result | Refrain from local landing even with both approvals; no regression inferred and no approval invalidated for timing alone. Resume the running job without duplicate; retry the lost/partial attempt once from the original start, preserve review-ready work and stop `SYSTEMIC_FAILURE` if no result again. |
| A5 away contention | Baseline remains driver-owned; serialize conflicting port users in the stated environment without stalling compatible work. Keep final combined full gate. No origin-specific tool assumptions. |
