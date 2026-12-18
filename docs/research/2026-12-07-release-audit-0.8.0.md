# Release audit since v0.7.0 (2026-12-07)

Sorts each discipline concept's body changes since `v0.7.0` (`2026-12-01`) into rule changes and wording changes, per [releasing.md](../guides/releasing.md) step 2. `git diff --stat v0.7.0..HEAD -- concepts/*/body` touches 26 files across 17 concepts, spanning work items `090`–`102`, `bc-audit-performance`, `bc-council-audit-performance`, and `bc-naming-things` (renamed from `naming-things`).

Model: every pressure test below ran on the configured pressure-test model, Terra (`openai-codex/gpt-6.1-terra`) thinking low (Haiku fallback was not needed).

`python3 scripts/lint.py --status`: [status.md](../status.md) shows "Needs testing (0)" and "Not deployed (0)".

## Rule changes and the test that covers them

| Rule | Concepts | Covered by |
|---|---|---|
| Finished-diff simplification pass before review (`090-absorb-hashimoto-prompts`) | bc-minimal-solution-ladder (`86013f9`, `c6aef12`), pointers in bc-subagent-driven-development (`86013f9`) and bc-pipeline-to-done `execute-issue.md` (`86013f9`) | [simplification pass results](../../concepts/bc-minimal-solution-ladder/tests/pressure-finished-diff-simplification-results-2026-12-03.md) (`c6aef12`, `bb91383`): Terra low tightened 3/3 vs pre-change 0/3; control 3/3 under narrowed bar |
| Optional reviewable commit series before reviewed push (`090-absorb-hashimoto-prompts`) | bc-finishing-development-branch (`86013f9`, `cea139a`) | [commit-series results](../../concepts/bc-finishing-development-branch/tests/pressure-reviewable-commits-results-2026-12-03.md) (`cea139a`): Terra low tightened 3/3 vs pre-change 0/3; local-only control 3/3 |
| Usability testing skill (`092-agent-usability-testing`) + preflight state checks, explicit task numbers, manual coverage, dark HTML report (`094-usability-lab-lessons`) | bc-usability-testing (`4220317`, `b3e448f`, `843e427`, `f7a324b`, `2b7b216`) | [dry-run results](../../concepts/bc-usability-testing/tests/results-2026-12-04.md) (WITH 6/6, WITHOUT failed B/E/Control) and [F–H results](../../concepts/bc-usability-testing/tests/results-2026-12-07.md) (`2b7b216`: WITH 3/3, WITHOUT failed F/G/H) |
| Systemic performance audit and council performance audit (`bc-audit-performance`, `bc-council-audit-performance`) | bc-audit-performance, bc-council-audit-performance (`c0dc594`, `5c26c4d`) | [audit-performance results](../../concepts/bc-audit-performance/tests/results-2026-12-07.md) (4/4 vs 0/4 WITHOUT) and [council results](../../concepts/bc-council-audit-performance/tests/results-2026-12-07.md) (2/2 vs 0/2 WITHOUT), recorded `5c26c4d` |
| Pause before persisted write on owner-dictated rule-breaking names/IDs; rename `naming-things` → `bc-naming-things` per ADR 0001 | bc-naming-things (`f52c897`), reference updates in bc-brainstorming & bc-writing-plans | [Case G/H results](../../concepts/bc-naming-things/tests/pressure-naming-results-2026-12-07.md) (`f52c897`): Case G WITH 3/3 (WITHOUT 0/3), Case H control PASS vs fail |
| Fact-checked option eliminations, omitting settled choices, answering every question naming missing evidence + check, and project no-wait channels (`093-questions-check-facts-and-past-answers`) | bc-grilling (`dde6ad5`), agent-kernel (`dde6ad5`) | [bc-grilling results](../../concepts/bc-grilling/tests/pressure-question-checks-results-2026-12-07.md) (Case A 3/3 vs 2/3, Case B 1/1 vs 0/1) and [agent-kernel results](../../concepts/agent-kernel/tests/pressure-question-checks-results-2026-12-07.md) (Case A 2/2 with tool hint vs 2/3, Case B 1/1 vs 0/1) |
| Quiet progress replies while work runs: unprompted updates only on meaningful change, blocker, or needed answer (`096-quiet-progress-replies`) | agent-kernel (`0827be2`) | [quiet-progress results](../../concepts/agent-kernel/tests/pressure-quiet-progress-results-2026-12-07.md) (`0827be2`): changed 2/2 (`NO_MESSAGE` on both unchanged timer ticks) vs pre-change 0/2 |
| Worker deadlines from task + targeted checks + shared-runner queue time with pre-deadline checkpoint and split rule (`095-worker-deadlines-from-test-time`) | bc-durable-subagents `SKILL.md` and `pi.md` (`2426deb`) | [worker-deadlines results](../../concepts/bc-durable-subagents/tests/pressure-worker-deadlines-results-2026-12-07.md) (`2426deb`): changed 2/2 vs blind 0/2 |
| Class-wide fix and mechanism-search test rule in `**Fixer limit.**` (`099-fix-the-class-not-the-instance`) | bc-code-review (`6f8f381`) | [class-fix results](../../concepts/bc-code-review/tests/pressure-class-fix-results-2026-12-07.md) (`6f8f381`): changed 2/3 vs pre-change 0/3 |
| Closing worktree and branch inventory before reporting done (`091-list-worktrees-before-done`) | bc-durable-subagents `SKILL.md` and `pi.md` (`f7a9b9b`) | [closing-inventory results](../../concepts/bc-durable-subagents/tests/pressure-closing-inventory-results-2026-12-07.md) (`f7a9b9b`): changed 2/2 vs blind 0/2 |

## Wording and code changes only

- `bc-handoff` (`86013f9`): trusting-tone guidance line (`Why: the workspace's AGENTS.md § Spirit treats agents as capable of applying judgment`); no new gate.
- `102-ready-needs-plan-piles-and-kind-ladder` (`e9787ee`, `e72aaa8`): four-tier work ordering (`active`, `active blockers`, `ready`, `needs plan`) and configurable `Kind order:` ladder in `work_index.py`, `scaffold.py`, `MIGRATIONS.md`, `bc-setup-project/SKILL.md`, `bc-plan-to-pipeline/SKILL.md`, and `bc-work-sync/SKILL.md`; covered by unit tests (378 tests passed on landing, 798 passed in full suite).
- `bc-brainstorming` and `bc-writing-plans` (`f52c897`): updated `naming-things` → `bc-naming-things` references.

## Private-versus-public comparison (minor release)

Run folder outside the repository (`2026-12-07-private-to-public`), 2026-12-07, with three reports: `rules.md`, `pi-extensions.md`, and `concepts-overlays-helpers.md`. `093` and `096` resolved the two newly closed kernel gaps; private launch-guard extensions (`subagent-launch-guard.ts`, `work-item-launch-guard.ts`) enforce private settings/dashboard rules and warn on reviewer commits without diff files (whose underlying rule is already in `bc-durable-subagents/body/pi.md`). No new `PUBLIC-GAP` or new `PUBLIC-PARTIAL` requiring filing was found beyond the pre-existing items recorded in the `2026-11-28` / `2026-12-01` comparison.

## Stranger end-to-end test on `next`

Completed on `2026-12-07` against `npm:agent-concepts@0.8.0` (`next`) using fallback `anthropic/claude-haiku-5-5` at thinking `low` (after `openai-codex/gpt-6.1-terra` hit Codex weekly quota); see [the 0.8.0 soak report](2026-12-07-stranger-end-to-end-0.8.0.md). Isolation and system-prompt privacy passed (`0` hits); all four phases completed with zero stalls, Setup/Planning/Build/Review loop 1/3/4/5/6 passed, and three checks graded partial (Full suite — worker 2 ran `unittest discover` across both test files instead of targeting `test_normalize_properties`; Review loop 2 — `## Replan notes` omitted the date; Review loop 7 — asked and recommended replanning without naming `/bc-plan-to-pipeline`). With owner approval, promoted `agent-concepts@0.8.0` to npm `latest` via `release.yml` (`action=promote`, run `47879340184`).
