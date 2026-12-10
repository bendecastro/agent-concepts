# Release audit for 0.16.2 (2026-12-10)

Reviewed `git diff v0.16.1..HEAD -- ':(glob)concepts/*/body/**'` at `bd29c1a9` following [the release guide](../guides/releasing.md#before-you-tag). The [status board](../status.md) has **Needs testing (0)**. Body changes come from three work items: 244 (read-only roles return reports in the reply), 247 (pipeline reviewer bounds) and 245 step 1 (closeout evidence checker). Item 243 and 245 step 2 changed no body; their pressure results record why the candidates were not adopted.

Patch, not minor: the release fixes the 0.16.1 stranger-test stall and carries one pressure-tested behaviour change; the private-versus-public comparison and kernel deletion audit ran for 0.16.0 the same day. The kernel is unchanged.

## Rule changes

| Changed rule | Evidence |
|---|---|
| `bc-durable-subagents` rule 3 and `pi.md`: capture by assigned authority; read-only children return the full report in the reply, never write or append it; harness binding or parent saves it; writers keep checkpoints and `Commit:`/`Branch:` records (244). | [Read-only report capture](../../concepts/bc-durable-subagents/tests/pressure-read-only-report-capture-results-2026-12-10.md): Terra low, candidate 6/6, current canon 3/6, blind 1/6; driver live Pi capture smoke passed (both binding shapes). |
| Fallbacks in `bc-dispatching-parallel-agents`, `bc-council-mode` (and pass contracts), `bc-pipeline-to-done` review contract, `bc-security-audit`, `bc-subagent-driven-development`, `bc-work-sync`, `bc-handoff` (244). | Repeated rule tested once in `bc-durable-subagents` (above); pointer wording. |
| `bc-pipeline-to-done`: read-only auditor/reviewer tool bounds set in the shipped profiles; no turn limit; driver passes no budget option (247). | One mechanical sentence, reading check plus headless profile-load check: [reading check](../../concepts/bc-pipeline-to-done/tests/reading-check-reviewer-bounds-2026-12-10.md). Live check: this release's stranger build phase. |
| `bc-setup-project` `work_index.py --check`, `work-data.md`, MIGRATIONS.md: committed archived evidence against the original closeout endpoint (245 step 1). | 65 closeout tests (6 new, Level 2 history table) in `concepts/bc-setup-project/tests/test_work_index_closeout.py`; full gate pass at `25223b45`. |

## Wording changes

`bc-pipeline-to-done/body/review-contract.md` "turn/tool caps" became "tool-call budget" (247).

## Soak

Stranger end-to-end result: pending.
