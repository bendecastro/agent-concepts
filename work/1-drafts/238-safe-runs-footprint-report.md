# Safe-runs footprint report holds in packet-only workers

Why: Item `220-kernel-rules-fit-any-project` moved the pytest and Unix specifics into `bc-safe-runs` and the worker packet. Isolation and cleanup held, but the conditional before/after temp-footprint report did not: the Node fixture recorded no counts, and a packet-only Cargo worker did not report a footprint even after one wording retry.
Done when: a worker that receives only the packet line, in a Node and a Cargo fixture where the trigger (uncertain, large or concurrent scratch) applies, reports before and after counts of its temp prefix; or the report is dropped from the packet with the reason recorded.
Stage: unscheduled
Blocked by: nothing
Kind: improvement
Source: item 220 closeout, drain 217-236 (2026-12-10); evidence `concepts/agent-kernel/tests/pressure-project-portability-results-2026-12-10.md` (Packet-only Cargo)
Who else runs this: a Node project with a parallel test runner; a Rust project with a shared target directory.

## Notes

## Steps

## Outcome

<Filled when the item is finished or dropped.>
