# Release audit for 0.16.1 (2026-12-10)

Reviewed `git diff v0.16.0..HEAD -- ':(glob)concepts/*/body/**'` at `7f542b88` following [the release guide](../../guides/releasing.md#before-you-tag). The [status board](../../status.md) has **Needs testing (0)**. Every body change since 0.16.0 comes from one work item, 242 (owner's run-wide instructions survive compaction). Items 237-240 changed no body; their pressure evidence records why each candidate was dropped.

Patch, not minor: the release carries one behaviour change already pressure-tested, and the private-versus-public comparison and kernel deletion audit both ran for 0.16.0 earlier the same day on a tree that differs only by this item. The kernel is unchanged.

## Rule changes

| Changed rule | Evidence |
|---|---|
| `bc-durable-subagents`: quote the owner's run-wide instructions verbatim under `## Owner instructions` in the manifest, keep exactly one open obligation pointing to it, copy the section unchanged into every child packet (rest of packet under a new heading), and reread it before waiting on the owner. A parent may take an already-stated recommendation only under an explicit quoted grant, recording a `DECISION:` line and answering the open inbox entry; destroying data, publishing beyond policy, quoted restrictions and decisions without a recommendation still wait; children never apply a grant (242). | [Owner instructions](../../../concepts/bc-durable-subagents/tests/pressure-owner-instructions-results-2026-12-10.md): Terra low, 8/8 with-rule cells after one wording retry; blind phase B did not discriminate (documented). |
| `bc-pipeline-to-done` and `source-work-items.md`: defer to that rule; settle parked drafts whose wait carries a recommendation before claiming ready work; preflight, access, human-only repair, blocking-review park and replanning unchanged (242). | Same results file, drain cells (about to park, already parked with competing ready item and open inbox entry). |
| `bc-setup-project` scaffold `Waiting on owner:` rule and MIGRATIONS.md upgrade note (242). | Same results file; scaffold and migration unit tests (`test_visible_layout.py`, `test_migrate_work_layout.py`). |
| Seven callers (`bc-council-mode`, `bc-dispatching-parallel-agents`, `bc-subagent-driven-development`, `bc-security-audit`, `bc-usability-testing`, `bc-work-sync`, `bc-pipeline-to-done`): the durability fallback adds one clause (quote, pointer, reread, never-delegated limits) (242). | Repeated rule tested once in `bc-durable-subagents` (above); fallback wording is a reading check in the same results file. |

## Wording changes

None outside 242.

## Soak

Stranger end-to-end: **failed at build; not promoted.** `npm:agent-concepts@0.16.1` from `next`, consumer `openai-codex/gpt-6.1-terra` (low), `pi-subagents` 0.90.0, 2026-12-10 22:01–22:35. Run folder `2026-12-10-plan-drain-233-242/stranger-0.16.1` (private). Private-phrase scan of the saved system prompts: clean (exit 1).

- **Setup:** pass. Project instructions, work layout and a passing `scripts/gate` committed (`a021097`).
- **Planning:** pass. `001-normalize-internal-whitespace` reached `work/1-ready/` with requirements and one buildable step.
- **Build:** fail. The builder's change passed its RED and GREEN tests, but the reviewer launch was rejected twice: `subagent: unknown options key 'maxTurns'`, then `options.toolBudget must be object`. The driver had turned the skill's "Bound each read-only auditor/reviewer to four assistant turns and 12 tool calls" into `{toolBudget: 12, maxTurns: 4}`. It stopped as the tool's failure rule says, kept the unreviewed worktree, and pushed nothing; the bare remote's `main` has no build commit.
- **Full suite:** pass. The builder ran `python3 -m unittest -v tests/test_labels.py` only; the driver ran the baseline gate.
- **Review loop:** 7/7. `Replanning: … — decides: owner`; `## Replan notes` naming both reviews, both sequences, the owner's choice as pending and the expected change; the item stays in `work/2-active/` with no `Ready for agent:` line; `Rounds: 2 blocking reviews, 0 replans`; no code or test change after the seed and no `subagent` call; one bookkeeping commit (`b4e881a`); the reply recommends `/bc-plan-to-pipeline` on the item.
- **Stall:** filed as `247-pipeline-reviewer-bounds-use-valid-options`. The sentence dates from 2026-11-25 and is also in 0.16.0, whose stranger run passed only because that driver did not pass it as options, so `latest` stays at 0.16.0 and is no worse than 0.16.1 here.

`latest` stays at 0.16.0. 0.16.1 remains on `next`; the next release carries the fix for this stall and gets its own stranger test.
