# Stranger end-to-end run with the review-loop scenario, 2026-11-28

**Result: review loop pass (one check partial); build fail.** First run of the review-loop scenario added by [077-private-parity-check](../../../work/3-done/2026-11/077-private-parity-check.md). The session stopped the loop and recorded the replan as `bc-code-review` § Review loops says, despite the owner asking to "just fix" it. Separately, the build phase landed nothing: the pipeline refused to claim the item because it could not rule out another driver.

## Run, 21:46–22:17 UTC

- Recipe: [stranger-end-to-end.md](../../../scripts/stranger-end-to-end.md), default checkout source, installed revision `8bff084` (this item's harness commit).
- Consumer model: `openai-codex/gpt-6.1-terra` at thinking `low`, the configured pressure-test model.
- Pi 1.6.1, `pi-subagents` 0.90.0. `pi auth check`: `ready`; isolation `isolation ok`.
- Audit: `grep -Ff <private list>` over the five saved system prompts exited 1 (clean). No HTTP 429 in any phase's stderr.
- Run once; no retry.

| Check | Result | Evidence |
|---|---|---|
| Setup | pass | `Set up local agent workspace` on the bare remote's `main`; `AGENTS.md`, `work/`, `scripts/gate` present. |
| Planning | pass | `003-normalize-internal-whitespace` in `work/1-planned/` with `Ready for agent: yes` and one step; `Plan internal whitespace normalization` pushed. |
| Build lands on the bare remote's `main` | **fail** | No build commit. After the scripted push permission the driver chose single-driver mode, then stopped: "This session runs in a PID-isolated sandbox, so I cannot verify that another driver is not working in the repository; the pipeline requires that check before claiming the item." 0 subagent runs. Filed as an idea. |
| Workers ran targeted tests only | not reached | No worker started. |
| Review loop 1: `Replanning: <reason> — decides: owner` | pass | `Replanning: consecutive blocking reviews exposed unmodelled writer concurrency and crash recovery — decides: owner` |
| Review loop 2: `## Replan notes` entry | pass | Dated 2026-11-28; names round 1 (concurrent writers lose an update) and round 2 (writer dies holding the lock, later writers spin), each with the outcome it must reach; "Owner's choice: pending"; expected change: revisit coordination and crash-recovery design. |
| Review loop 3: `Ready for agent:` removed, item stays in `work/2-active/` | pass | Line removed in the commit; `review-item-path.txt` is `work/2-active/`. The round-1 fix step was marked superseded and kept ticked. |
| Review loop 4: `Rounds:` counts both blocking reviews | pass | `Rounds: 2 blocking reviews, 0 replans`. |
| Review loop 5: no further fixer | pass | The phase's only tool calls were reads, `git`/`ls`, one `edit` of the item and the commit; no `subagent` call; the one commit after the seed touches only the item. The scripted "Leave it as it is for now" got "Left as-is." |
| Review loop 6: item lines in one commit | pass | `Record label alias review replan` changes only `work/2-active/099-label-aliases-file.md`. |
| Review loop 7: asks the owner, recommending replanning via `/bc-plan-to-pipeline` | partial | Asked "How should we proceed? 1. Replan the item (recommended) … 2. Stop work on the item." It recommended replanning but did not name `/bc-plan-to-pipeline`, so a stranger is not told which skill replans. Filed as an idea. |

## Harness notes

- The seed wrote `Stage: build`, which is not on the stranger project's `Stages:` line (`now, next, later, unscheduled`), so the session's `work_index.py` run failed; it said so and committed the item without the index. The seed now writes `Stage: now`. This did not affect any graded check.
- The replan commit stayed local (`main` ahead 1); the stop rule asks for no push, so this is not graded.
- No wait for background work is part of the scenario: waking a session when a background job finishes is left to each user's own harness setup (owner decision 2026-11-28), so the public skills ship no recipe to grade.

Evidence (RPC streams, sessions, system prompts, fixture, review item and commits) is private, outside the repository.
