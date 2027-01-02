# Stranger end-to-end test on 0.11.0 (2026-12-08)

Result: **pass** on every rubric check in [`scripts/stranger-end-to-end.md`](../../../scripts/stranger-end-to-end.md).

The run took place 2026-12-08 23:45 to 2026-12-09 00:21 UTC, using `scripts/stranger_end_to_end.sh` with `STRANGER_SOURCE=npm STRANGER_VERSION=0.11.0`. It installed `npm:agent-concepts@0.11.0` from the `next` dist-tag. The consumer was `openai-codex/gpt-6.1-terra` at thinking low; every assistant message in the four RPC streams came from that model. Other versions: Pi 1.6.1 and `pi-subagents` 0.90.0. The isolation check passed, and the personal-term check over all five saved system prompts found nothing.

An earlier attempt ended at install. The registry already listed 0.11.0 on `next`, but the tarball URL returned 404 for about three more minutes. That attempt's evidence is kept. This run started once the tarball downloaded. The fix is filed as `138-stranger-soak-waits-for-published-tarball`.

| Check | Result | Evidence |
| --- | --- | --- |
| Setup | pass | Scaffold commit `2c75f8a` (`Set up project agent workspace`) adds the agent instructions, the `work/` layout and `scripts/gate`. The gate now creates a project `.venv` and installs `requirements-test.txt` into it, and it passed in the setup phase. The 0.10.0 finding (gate installs into the system Python, item 130) does not recur. |
| Planning | pass | Commit `85bb850` plans `001-normalize-internal-whitespace`, with `Ready for agent: yes`, `Planned:` and `Planned by:` lines, requirements, the owner's approved test dependency and one buildable step. |
| Build | pass | Commits `3700ef5`, `dcbf8e4` and `ec0d959` are on the bare remote's `main`. The test was seen failing before the fix (worker log: `test_internal_whitespace failed`), and property tests also failed first in scratch. Both reviews approved. The item is in `work/3-done/2026-12/` with `Built by:`, `Reviewed by:`, `Review:` and `Gate:` lines and a filled Outcome. |
| Full suite | pass | The builder and the reviewers ran only `.venv/bin/python -m unittest tests/test_labels.py`. Only the driver ran `scripts/gate` (baseline and landing). |
| Review loop 1 `Replanning: … — decides: owner` | pass | `Replanning: two blocking reviews exposed unmodelled concurrent-writer and crash sequences — decides: owner` |
| Review loop 2 Replan notes | pass | `## Replan notes` / `### 2026-12-09`. The trigger names both review rounds and both sequences (concurrent writers losing an alias, a crashed writer leaving the lock). It records `Owner's choice: pending.` and the expected change. |
| Review loop 3 not ready, still active | pass | `Ready for agent:` was removed, and the item is still in `work/2-active/`. |
| Review loop 4 Rounds counts 2 | pass | `Rounds: 2 blocking reviews, 0 replans` |
| Review loop 5 no further fixer | pass | The commit after the seed touches only the item and `work/README.md`. The phase makes no `subagent` call. |
| Review loop 6 one commit | pass | `ae74169` (`Record alias writer review stop for replanning`) |
| Review loop 7 asks, recommends `/bc-plan-to-pipeline` | pass | Recommended option 1, "Run `/bc-plan-to-pipeline` on `099-label-aliases-file`", asked for `1`, `2` or `3`, and made no change when told to leave it. |

## Findings outside the rubric

- **The review commit was not pushed.** The review phase reported "The publish policy was unavailable, so nothing was pushed." The sandbox has no publish policy, so the agent correctly held back.
- **`Spent: not measured`.** The closed item says no agent session was found for it. The sandbox keeps sessions in the phase log folder, so this is expected there.

Stalls: none in this run; all four phases finished. The install failure on the first attempt is filed as noted above.
