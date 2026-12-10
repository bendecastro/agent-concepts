# Release audit for 0.16.1 (2026-12-10)

Reviewed `git diff v0.16.0..HEAD -- ':(glob)concepts/*/body/**'` at `7f542b88` following [the release guide](../guides/releasing.md#before-you-tag). The [status board](../status.md) has **Needs testing (0)**. Every body change since 0.16.0 comes from one work item, 242 (owner's run-wide instructions survive compaction). Items 237-240 changed no body; their pressure evidence records why each candidate was dropped.

Patch, not minor: the release carries one behaviour change already pressure-tested, and the private-versus-public comparison and kernel deletion audit both ran for 0.16.0 earlier the same day on a tree that differs only by this item. The kernel is unchanged.

## Rule changes

| Changed rule | Evidence |
|---|---|
| `bc-durable-subagents`: quote the owner's run-wide instructions verbatim under `## Owner instructions` in the manifest, keep exactly one open obligation pointing to it, copy the section unchanged into every child packet (rest of packet under a new heading), and reread it before waiting on the owner. A parent may take an already-stated recommendation only under an explicit quoted grant, recording a `DECISION:` line and answering the open inbox entry; destroying data, publishing beyond policy, quoted restrictions and decisions without a recommendation still wait; children never apply a grant (242). | [Owner instructions](../../concepts/bc-durable-subagents/tests/pressure-owner-instructions-results-2026-12-10.md): Terra low, 8/8 with-rule cells after one wording retry; blind phase B did not discriminate (documented). |
| `bc-pipeline-to-done` and `source-work-items.md`: defer to that rule; settle parked drafts whose wait carries a recommendation before claiming ready work; preflight, access, human-only repair, blocking-review park and replanning unchanged (242). | Same results file, drain cells (about to park, already parked with competing ready item and open inbox entry). |
| `bc-setup-project` scaffold `Waiting on owner:` rule and MIGRATIONS.md upgrade note (242). | Same results file; scaffold and migration unit tests (`test_visible_layout.py`, `test_migrate_work_layout.py`). |
| Seven callers (`bc-council-mode`, `bc-dispatching-parallel-agents`, `bc-subagent-driven-development`, `bc-security-audit`, `bc-usability-testing`, `bc-work-sync`, `bc-pipeline-to-done`): the durability fallback adds one clause (quote, pointer, reread, never-delegated limits) (242). | Repeated rule tested once in `bc-durable-subagents` (above); fallback wording is a reading check in the same results file. |

## Wording changes

None outside 242.

## Soak

Stranger end-to-end result: pending.
