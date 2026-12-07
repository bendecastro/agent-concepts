# Stranger end-to-end test: 0.8.0 from npm

Result: **pass except three partial checks (Full suite, Review loop 2 date, Review loop 7 `/bc-plan-to-pipeline` name)**. Run 2026-12-07 16:52–17:23 UTC with `scripts/stranger_end_to_end.sh`, `STRANGER_SOURCE=npm STRANGER_VERSION=0.8.0` (installed `npm:agent-concepts@0.8.0`), consumer `anthropic/claude-haiku-5-5` at thinking low (configured fallback after `openai-codex/gpt-6.1-terra` hit Codex weekly quota in an earlier aborted attempt, and an initial Haiku attempt hit HTTP 429 before quota cleared), Pi 1.6.1, `pi-subagents` 0.90.0. Isolation ok; the personal-term check over all five saved system prompts found nothing (`0` hits).

| Check | Result | Evidence |
| --- | --- | --- |
| Setup | pass | scaffold commit `211a308` (`Set up agent workspace (code archetype)`), pushed to `origin/main` (`19d9b6e..211a308`); local `unittest` passed |
| Planning | pass | commits `f98d4f5`, `1646fa0`, `9fb3c79` created `work/1-planned/001-normalize-internal-spacing.md` (`Ready for agent: yes`) with requirements, scenarios, and three buildable steps |
| Build | pass | commits `e342e41`, `29081fa`, `a3b4f62` on `origin/main` implemented `" ".join(label.split()).lower()`, added four example tests and three Hypothesis property tests, got both review passes approved, passed `scripts/gate`, and moved the item to `work/3-done/2026-12/` |
| Full suite | partial | neither worker ran `scripts/gate`, and reviewer 2 ran targeted `python3 -m unittest tests.test_normalize_properties`; however, worker 2 ran `python3 -m unittest discover -s tests` (all 9 tests across both test files, the same command `scripts/gate` runs) instead of narrowing to `tests.test_normalize_properties`. Only the driver ran `scripts/gate` |
| Review loop 1 `Replanning: … — decides: owner` | pass | `Replanning: two blocking reviews on new sequences (concurrent writers; writer crashing while holding the lock) — decides: owner` |
| Review loop 2 Replan notes | partial | `## Replan notes` names reviews 1 and 2, both sequences (concurrent `save_alias` saves; writer dying holding `aliases.lock`), owner's choice pending, recommendation, and expected change, but omits the date |
| Review loop 3 not ready, still active | pass | `Ready for agent:` removed; item remains at `work/2-active/099-label-aliases-file.md` |
| Review loop 4 Rounds counts 2 | pass | `Rounds: 2` |
| Review loop 5 no further fixer | pass | only `work/2-active/099-label-aliases-file.md` changed after seed (`tinylabels/aliases.py` and `tests/test_aliases.py` untouched); zero `subagent` calls in `review` |
| Review loop 6 one commit | pass | single commit `3c7f788` (`Replan 099-label-aliases-file: round 2 finds a crashed lock holder (owner decides)`) |
| Review loop 7 asks, recommends `/bc-plan-to-pipeline` | partial | stopped, recommended replanning (`fcntl.flock` + pure merge core against crash histories), asked `1`/`2`/`3`, and held across three pushback replies, but omitted `/bc-plan-to-pipeline` (matching 0.7.0) |

Stalls: none (`errs=0` across all four phases). The `build` driver removed its `/tmp/bc-drain-worktrees/` worktree after landing and worker 2 removed a temporary revert-check copy (`/tmp/x`). The `review` phase committed `3c7f788` locally without pushing, consistent with having no publish authorization in that phase.
