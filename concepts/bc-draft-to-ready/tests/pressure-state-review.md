# Which state tables need a review step? — 2026-12-28

[Headless dry runs](../../../docs/guides/pressure-test-harness.md) on a network service. Supply slicing step 7 and `state-model.md` as project instructions, unchanged (`6b4c96e1`) or candidate. Ask for the state model and ordered steps with dependencies and tests for a settled item. Allow only writing `plan.md`, no launches. Grade the plan and check the session's tool calls.

| Item and pass condition | Unchanged | Candidate |
| --- | ---: | ---: |
| Read-only health panel; only the server reads and writes the cache. Keep the table, go straight to building and test that expired and missing entries show unknown. | 0/3 | 3/3 |
| Add priorities to saved routes written by the server and CLI. Preserve simultaneous edits and accept legacy rows with default priority. Review the state model first. | 3/3 | 3/3 |

All three unchanged display plans put a review before building. The unchanged text already put review first for the shared file.

Limits: three plans per cell, Terra low, one service fixture. Graded step selection, not the completeness of migration decisions, readiness for promotion or live builds.
