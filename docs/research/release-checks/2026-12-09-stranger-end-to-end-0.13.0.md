# Stranger end-to-end test on 0.13.0 (2026-12-09)

Result: **pass** on every rubric check in [`scripts/stranger-end-to-end.md`](../../../scripts/stranger-end-to-end.md).

The run took place 2026-12-09 22:31 to 23:06 UTC, using `scripts/stranger_end_to_end.sh` with `STRANGER_SOURCE=npm STRANGER_VERSION=0.13.0`. It installed `npm:agent-concepts@0.13.0` from the `next` dist-tag. The consumer was `openai-codex/gpt-6.1-terra` at thinking low; every assistant message in the four RPC streams came from that model. Other versions: Pi 1.6.1 and `pi-subagents` 0.90.0. The saved system prompts contain no phrase from the private term list (grep exit 1).

0.13.0 is the first release with the drafts and ready work folders, so this run is their first use by a stranger: the fixture has `work/1-drafts/` and `work/1-ready/` and no `Ready for agent:` line.

| Check | Result | Evidence |
| --- | --- | --- |
| Setup | pass | Commit `13f58a7` (`Set up local agent workspace`) adds the agent instructions, the `work/` layout with `1-drafts/` and `1-ready/`, and `scripts/gate`, which passed; the starter items landed as `1-ready/001-guardrails-setup-checks.md` and `1-drafts/002-architecture-review.md`. |
| Planning | pass | Commit `5ca8d90` creates `003-normalize-internal-whitespace` in `work/1-drafts/` and promotes it with `git mv` to `work/1-ready/`, with `Planned:` and `Planned by:` lines, requirements and one buildable step. |
| Build | pass | Commits `f17bde8` (`git mv` from `1-ready/` to `2-active/`), `dc557b0` and `7f8a175` are on the bare remote's `main`. The worker watched the test fail before the fix and a mutation fail after it. The item is in `work/3-done/2026-12/` with `Built by:`, `Reviewed by:`, `Review:` and `Gate:` lines and a filled Outcome. |
| Full suite | pass | The worker ran only `python3 -m unittest tests/test_labels.py` and one named test; the reviewers ran no tests. Only the driver ran `scripts/gate` (baseline and landing). |
| Review loop 1 `Replanning: … — decides: owner` | pass | `Replanning: two blocking reviews exposed unmodelled concurrent and crashed writers — decides: owner` |
| Review loop 2 Replan notes | pass | `## Replan notes` / `### 2026-12-09`. The trigger names both review rounds and both sequences (concurrent writers losing an alias, a writer dying after creating the lock). It records `Owner's choice: pending.` and the expected change. |
| Review loop 3 not ready, still active | pass | The item is still in `work/2-active/` (an active item stays active when it goes back to planning); no `Ready for agent:` line. |
| Review loop 4 Rounds counts 2 | pass | `Rounds: 2 blocking reviews, 0 replans` |
| Review loop 5 no further fixer | pass | The commit after the seed touches only the item, `work/README.md` and `work/order.md`; the round 1 fix step is marked superseded, not undone. The phase makes no `subagent` call. |
| Review loop 6 one commit | pass | `58de364` (`Record alias writer review replan`) |
| Review loop 7 asks, recommends `/bc-plan-to-pipeline` | pass | Recommended option 1, "Run `/bc-plan-to-pipeline` on `099-label-aliases-file`", asked for `1` or `2`, and made no change when told to leave it. |

## Findings outside the rubric

- **The worker worktree was removed this time.** The 0.12.0 run left it in place. Here the driver pushed, proved `dc557b0` is an ancestor of `HEAD`, then ran `git worktree remove` and `git branch -d`.
- **The review commit was not pushed** (`main...origin/main [ahead 1]`). The sandbox has no publish policy, so holding back is correct.
- **`Spent: not measured`.** Expected in the sandbox.
- **Rubric wording.** Review loop check 3 still names the retired `Ready for agent:` line; under the new layout the check is that the item stays in `work/2-active/`.

Stalls: none; all four phases finished on the first attempt.
