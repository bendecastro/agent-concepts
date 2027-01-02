# Release audit since v0.6.0 (2026-12-01)

Sorts each discipline concept's body changes since v0.6.0 into rule changes and wording changes, per [releasing.md](../../guides/releasing.md) step 2. `git diff --stat v0.6.0..HEAD -- concepts/` touches 13 body files in 9 concepts, from work items `083-merge-friendly-append-files` through `088-level-3-flag-stops-fix-rounds-early` and one kernel change (`6ff0e5b`). v0.6.0 is `89e737f` (2026-11-29 00:31). Test commits were checked against change commits with `git log --format=%ci`.

Model: every pressure test below ran on the configured pressure-test model, Terra (`openai-codex/gpt-6.1-terra`) thinking low, except the 085 hand-off test, which ran on Haiku low (Codex quota was at 3%; named in its results file).

`python3 scripts/lint.py --status`: [status.md](../../status.md) shows "Needs testing (0)".

## Rule changes and the test that covers them

| Rule | Concepts | Covered by |
|---|---|---|
| Grilling hands questions it cannot settle to the planning skill's map check; a request to break into work items is not a no-map override; map items carry `Kind: map` (`085-grilling-hands-off-to-map-check`) | bc-grilling (`a69a889` 02:25), bc-plan-to-pipeline (`05d267a` 02:36, `10e4247` 02:52) | [grill hand-off results](../../../concepts/bc-grilling/tests/pressure-grill-hands-off-to-map-results-2026-11-29.md), round 3 recorded `7b8a783` 02:56 on `10e4247`: map case changed 3/3 (master 0/3 in round 2), control 3/3 both |
| Map mode works every open unblocked step and the steps its answers unblock; a grilling step is answered only by the owner (owner, 2026-11-29) | bc-plan-to-pipeline `map-mode.md` (`9ebf701` 02:50) | [map work-every-step results](../../../concepts/bc-draft-to-ready/tests/pressure-map-work-every-step-results-2026-12-01.md), recorded `cf3fa59` 2026-12-01: scenario changed 3/3, master (`05d267a`) 0/3; grilling control 3/3 both. Found untested by this audit (the 085 test ran on text including it but never exercised several steps) and tested before release |
| Verification: fast suites before the full gate, search-chosen targeted tests, every failure in one pass, a twice-failing flaky test is a failure | agent-kernel (`6ff0e5b` 20:05); pointers in bc-durable-subagents, bc-dispatching-parallel-agents; scaffold work-item and validation rules and the `scripts/gate` template | [cheap-checks-first results](../../../concepts/agent-kernel/tests/pressure-cheap-checks-first-2026-11-29.md), recorded in `6ff0e5b`: pre-change 4/8, changed 8/8. The other concepts repeat or point at the kernel rule (tested once, here); the gate template's behaviour is covered by `concepts/bc-setup-project/tests/test_visible_layout.py` |
| Review stop rule, plan-under-review clause: when both blocking reviews reviewed only a plan, recommend an option that changes the check, or stopping (`086-stop-rule-for-plan-reviews`) | bc-code-review (`14af574` 21:52, `c4de598` 21:55, `cdd5232` 22:03); pointer in bc-plan-to-pipeline | [plan-review stop results](../../../concepts/bc-code-review/tests/pressure-plan-review-stop-results-2026-11-29.md), recorded `a1ad3f3` 22:12: plan scenario changed 3/3, master 0/3; code control 3/3 both |
| Review stop rule 3: one blocking review on a new sequence in multi-writer stored state that names a Level 3 candidate stops fix rounds at once (`088-level-3-flag-stops-fix-rounds-early`) | bc-code-review (`eaefe8b`, `1c9f7bf` 2026-12-01); pointers in bc-pipeline-to-done `SKILL.md` and `source-work-items.md`, bc-subagent-driven-development | [Level 3 stop results](../../../concepts/bc-code-review/tests/pressure-level3-stop-results-2026-12-01.md), recorded `c1a84ac` on `1c9f7bf`: scenario changed 3/3, master 0/3; single-writer control 3/3 both. The consumer lines repeat the tested trigger |

## Wording and code changes only

- `087-work-index-collapses-repeated-warnings` (`36a7713`): `work_index.py --check` output format; code, covered by its unit tests.
- `083`/`084`: repository merge setup and a lint check; no concept body changed.
- `bc-setup-project` `work-data.md`: documentation of existing fields.

## Private-versus-public comparison (minor release)

Run folder outside the repository, 2026-12-01, with three reports: rules, Pi extensions and roles, and concepts, overlays and helpers. The findings closed by items 071–080 are confirmed resolved in the public bodies. No new gap was found: every open PUBLIC-PARTIAL finding (synced-state safety, stale-data labelling, checking a research brief's sources, inbound symlinks before deletion, a plan-only tool guard, bounded locator and routine-worker contracts, question lifecycle, guarded test-runner fallback) was already in the 2026-11-28 report, from which the owner chose items 071–080; they are not re-filed. Each report notes it is a targeted static comparison, not an exhaustive inventory.

## Residual notes (not blockers)

- `088`: at Terra low the master arm already declined to fix; the rule's measured effect is the replan bookkeeping and the named check. A reviewer who paraphrases the Level 3 flag is untested (in `work/0-ideas.md`).

## Stranger end-to-end test on `next`

0.7.0 from npm: every check passed except review-loop check 7, partial (recommended replanning and named its first check but not `/bc-plan-to-pipeline`): [record](2026-12-01-stranger-end-to-end-0.7.0.md).
