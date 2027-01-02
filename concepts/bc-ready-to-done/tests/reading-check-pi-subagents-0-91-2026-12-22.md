# Item 327: pi-subagents 0.91.0 calls, 2026-12-22

Reading check: pass. Checked § Build and deterministic pre-review gate: it names `timeoutMs` and leaves its place, which differs for one child and a workflow, to `bc-durable-subagents`' `pi.md`. `options.toolTimeoutMs` and `options.checkpointBeforeDeadlineMs` are still `options` keys in 0.91.0.

The source comparison and search hits are in the [shared results](../../bc-durable-subagents/tests/reading-check-pi-subagents-0-91-2026-12-22.md). The [live probe](../../bc-durable-subagents/tests/probe-pi-subagents-0-91-calls-results-2026-12-22.md) passed after one correction.

Limits: a reading check, with no builder launched. The [stranger end-to-end run](../../bc-durable-subagents/tests/reading-check-pi-subagents-0-91-2026-12-22.md) launched one builder and two reviewers with no refused call.
