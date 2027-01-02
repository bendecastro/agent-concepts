# Wait for pressure-test arms

## Problem and solution

Long sleep loops waste worker time and hide which arm failed. Use one bounded, read-only wait for an explicit, nonempty list of expected arms in a fresh run directory. Discovering arms from existing markers would miss the slowest ones.

## User stories

1. As a worker, I want one call to wait for all arms, including slower siblings of a failed arm, so I can resume once or see exactly what timed out.
2. As a grader, I want arm IDs, exit codes and paths to the saved prompt, session transcript and fixture outputs so I can inspect the artifacts, not a model's summary.

## Implementation decisions

Agent judgment (2026-12-15): document a fresh scratch directory per run, unique arm IDs, and one numeric exit marker per arm published by rename after outputs close. Preserve the sandbox's status, including prompt-check failures. Reject duplicate IDs, empty sets and invalid timeouts. Use one positive monotonic timeout across all arms. Check the whole set at the deadline before declaring timeout. Report missing evidence explicitly; command success means all markers report zero, not that the concept passed. Never dump prompts or logs.

### State model

Each row describes a requested arm. Apply to all arms on every observation; unrelated markers never count. Published markers are final for this run.

| State at start | Arm finishes first | Sibling finishes first or simultaneous | Deadline observation |
| --- | --- | --- | --- |
| Absent, temporary write only, or old launcher without a marker | Record published status, wait for siblings | Keep waiting for this arm unless also published | Read final marker if visible; otherwise name pending arm and time out |
| Valid zero already present | Count immediately | Retain zero | Success only if every arm is zero |
| Nonzero or malformed final marker | Record failure, still wait for siblings | Retain failure | Nonzero; report failure and any pending siblings |

## Testing decisions

Use existing Python tests with temporary files and controlled time. Cover both orders, ties, all already complete, ignored foreign markers, zero/nonzero/malformed/absent pairs, invalid arguments and an arm arriving after timeout. Assert no early success, no timeout reset, one status per requested arm, nonzero on failure or timeout and no evidence mutation. Include one real subprocess smoke check with no Pi, credentials or long sleeps.
