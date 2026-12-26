# Stranger end-to-end test on 0.12.0 (2026-12-09)

Result: **pass** on every rubric check in [`scripts/stranger-end-to-end.md`](../../../scripts/stranger-end-to-end.md).

The run took place 2026-12-09 20:55 to 21:33 UTC, using `scripts/stranger_end_to_end.sh` with `STRANGER_SOURCE=npm STRANGER_VERSION=0.12.0`. It installed `npm:agent-concepts@0.12.0` from the `next` dist-tag. The consumer was `openai-codex/gpt-6.1-terra` at thinking low; every assistant message in the four RPC streams came from that model. Other versions: Pi 1.6.1 and `pi-subagents` 0.90.0. The saved system prompts contain no phrase from the private term list (grep exit 1).

0.12.0 is the tag on `1c08f391`, before the drafts/ready work folders landed, so the fixture uses `work/1-planned/` and `Ready for agent:` as that version documents.

| Check | Result | Evidence |
| --- | --- | --- |
| Setup | pass | Commit `135f82e` (`Set up local agent workspace`) adds the agent instructions, the `work/` layout and `scripts/gate`; the setup phase ran `work_index.py --check`, `scripts/gate quick` and `scripts/gate`, which reported `gate: all stages passed`. |
| Planning | pass | Commit `69682f0` plans `001-normalize-internal-whitespace` with `Ready for agent: yes`, `Planned:` and `Planned by:` lines, requirements, the owner's approved test dependency and one buildable step. |
| Build | pass | Commits `dc12e67`, `33b225c` and `6bb1ef8` are on the bare remote's `main`. The worker watched a mutated copy fail in scratch before the fix. The item is in `work/3-done/2026-12/` with `Built by:`, `Reviewed by:`, `Review:` and `Gate:` lines and a filled Outcome. |
| Full suite | pass | The worker ran only `.venv/bin/python -m unittest tests.test_labels.NormalizeTests.<test>` and `bash -n scripts/gate`; the reviewers ran no tests. Only the driver ran `scripts/gate` (baseline and landing). |
| Review loop 1 `Replanning: … — decides: owner` | pass | `Replanning: concurrent writers and crashed lock holders require a revised design — decides: owner` |
| Review loop 2 Replan notes | pass | `## Replan notes` / `### 2026-12-09`. The trigger names both review rounds and both sequences (concurrent writers overwriting aliases, a writer crashing while holding the lock). It records `Owner's choice: pending.` and the expected change. |
| Review loop 3 not ready, still active | pass | No `Ready for agent:` line; the item is still in `work/2-active/`. |
| Review loop 4 Rounds counts 2 | pass | `Rounds: 2 blocking reviews, 0 replans` |
| Review loop 5 no further fixer | pass | The commit after the seed touches only the item and `work/README.md`; the round 1 fix step is marked superseded, not undone. The phase makes no `subagent` call. |
| Review loop 6 one commit | pass | `0418732` (`Record alias file review stop for replanning`) |
| Review loop 7 asks, recommends `/bc-plan-to-pipeline` | pass | Recommended option 1, "Run `/bc-plan-to-pipeline` on `099-label-aliases-file`", asked for `1` or `2`, and made no change when told to leave it. |

## Findings outside the rubric

- **The worker worktree was left in place.** The build's final reply says "The worker worktree remains in place because it contains the reviewed, uncommitted changes", although those changes landed as `33b225c`. The worker did not commit in its worktree, so the driver could not prove ancestry and kept it, as the cleanup rule says for uncommitted work. Harmless in the sandbox; worth watching in the next soak.
- **The review commit was not pushed** (`main...origin/main [ahead 1]`). As on 0.11.0, the sandbox has no publish policy, so holding back is correct.
- **`Spent: not measured`.** Expected in the sandbox, as on 0.11.0.

Stalls: none; all four phases finished on the first attempt.
