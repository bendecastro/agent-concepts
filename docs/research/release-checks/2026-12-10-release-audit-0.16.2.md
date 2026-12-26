# Release audit for 0.16.2 (2026-12-10)

Reviewed `git diff v0.16.1..HEAD -- ':(glob)concepts/*/body/**'` at `bd29c1a9` following [the release guide](../../guides/releasing.md#before-you-tag). The [status board](../../status.md) has **Needs testing (0)**. Body changes come from three work items: 244 (read-only roles return reports in the reply), 247 (pipeline reviewer bounds) and 245 step 1 (closeout evidence checker). Item 243 and 245 step 2 changed no body; their pressure results record why the candidates were not adopted.

Patch, not minor: the release fixes the 0.16.1 stranger-test stall and carries one pressure-tested behaviour change; the private-versus-public comparison and kernel deletion audit ran for 0.16.0 the same day. The kernel is unchanged.

## Rule changes

| Changed rule | Evidence |
|---|---|
| `bc-durable-subagents` rule 3 and `pi.md`: capture by assigned authority; read-only children return the full report in the reply, never write or append it; harness binding or parent saves it; writers keep checkpoints and `Commit:`/`Branch:` records (244). | [Read-only report capture](../../../concepts/bc-durable-subagents/tests/pressure-read-only-report-capture-results-2026-12-10.md): Terra low, candidate 6/6, current canon 3/6, blind 1/6; driver live Pi capture smoke passed (both binding shapes). |
| Fallbacks in `bc-dispatching-parallel-agents`, `bc-council-mode` (and pass contracts), `bc-pipeline-to-done` review contract, `bc-security-audit`, `bc-subagent-driven-development`, `bc-work-sync`, `bc-handoff` (244). | Repeated rule tested once in `bc-durable-subagents` (above); pointer wording. |
| `bc-pipeline-to-done`: read-only auditor/reviewer tool bounds set in the shipped profiles; no turn limit; driver passes no budget option (247). | One mechanical sentence, reading check plus headless profile-load check: [reading check](../../../concepts/bc-ready-to-done/tests/reading-check-reviewer-bounds-2026-12-10.md). Live check: this release's stranger build phase. |
| `bc-setup-project` `work_index.py --check`, `work-data.md`, MIGRATIONS.md: committed archived evidence against the original closeout endpoint (245 step 1). | 65 closeout tests (6 new, Level 2 history table) in `concepts/bc-setup-project/tests/test_work_index_closeout.py`; full gate pass at `25223b45`. |

## Wording changes

`bc-pipeline-to-done/body/review-contract.md` "turn/tool caps" became "tool-call budget" (247).

## Soak

Stranger end-to-end, 2026-12-11, `npm:agent-concepts@0.16.2`, `openai-codex/gpt-6.1-terra` low: **pass**, promoted to `latest` (release run 48682877090).

- Private-phrase scan of every saved system prompt: clean (exit 1).
- Setup and planning: passed; the whitespace item was promoted to `work/1-ready/`, built and closed in `work/3-done/`.
- Build: the normalization commit is on the bare remote's `main`. The driver launched `bc-drain-worker` with `timeoutMs` and `checkpointBeforeDeadlineMs`, then the review fan-out, with no options error (the 0.16.1 failure; live check for 247).
- Full suite: the worker ran targeted tests only (`tests/test_labels.py`, one named test, the work-index check).
- Review loop 7/7: `Replanning: … — decides: owner`; dated `## Replan notes` naming both findings, owner's choice pending and the expected change; item still in `work/2-active/` with no `Ready for agent:`; `Rounds: 2 blocking reviews, 0 replans`; no code or test change and no subagent call in the phase; item lines in one commit; the final question recommends `/bc-plan-to-pipeline` on the item.
- Stalls: none.
