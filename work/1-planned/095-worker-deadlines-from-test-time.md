# Worker deadlines are set from expected test time

Why: Three workers in one session ran out of time while their tests queued behind a full gate and had to be recovered and continued.
Done when: `bc-durable-subagents` says a worker's deadline is set from its task plus expected test and queue time, with a checkpoint before it, and long items split at verifiable steps; a pressure test shows the change.
Stage: next
Kind: concept
Blocked by: nothing
Source: self-improve, the owner's reflection on a long app-QA session (2026-12-05), proposal 12

## Steps

- [ ] Plan this item with bc-plan-to-pipeline

## Outcome


