# Item 327: pi-subagents 0.91.0 calls, 2026-12-22

Reading check: pass. Checked `body/SKILL.md` § Roster (agent search, outdated-install stop) and Protocol step 3 (`subagent_workflow({ script })`), and `council-prompt.md` (two agent searches; the `subagents_enable` and `guide` sentences are gone with those features). Protocol step 6 and the `outputSchema` lines in `references/pass-contracts.md` are workflow-child fields, which 0.91.0 still takes there, so they did not change.

The source comparison and search hits are in the [shared results](../../bc-durable-subagents/tests/reading-check-pi-subagents-0-91-2026-12-22.md). The [live probe](../../bc-durable-subagents/tests/probe-pi-subagents-0-91-calls-results-2026-12-22.md) passed after one correction; rows 21, 23, 25 and 26 cover `phase`, a label, `context: "fork"`, and a `resume` child with `outputSchema` and a path in `output`.

Limits: a reading check, with no council launched. The [stranger end-to-end run](../../bc-durable-subagents/tests/reading-check-pi-subagents-0-91-2026-12-22.md) passed but convenes no council.
