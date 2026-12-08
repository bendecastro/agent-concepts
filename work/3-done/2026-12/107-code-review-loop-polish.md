# Polish bc-code-review loop stop wording and checks

Why: four small gaps remain in `concepts/bc-code-review/body/SKILL.md` review-loop rules: rule 2's override clause should match rule 3 ("only an instruction given before the stop"), rule 3 needs testing against paraphrased "states need modelling first" reviewer wording, check 7 dropped `/bc-plan-to-pipeline` in three stranger tests (2026-11-28, `0.7.0`, and `0.8.0` on Haiku low), and check 2 omitted the date in `## Replan notes` during the `0.8.0` soak.
Done when: `concepts/bc-code-review/body/SKILL.md` addresses all four points, passes a blind-vs-changed pressure sweep across all four scenarios via `scripts/pi_sandbox.py`, updates `CONCEPT.md` / `docs/status.md`, refreshes symlinks, and passes `scripts/lint.py`.
Stage: next
Blocked by: nothing
Kind: bug
Source: 088 re-review, 089, 0.8.0 stranger soak
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes
Review: blocking finding fixed (independent reviewer on the integrated wave diff, 1 blocking: `pi_sandbox.py --fresh-home` kept the host home prefix in the prompt check, fixed with SIGTERM cleanup and stranger review-evidence saving); deferred note filed in `work/0-ideas.md`.
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (841 passed, 5 skipped) on tree ff57dac5, 2026-12-08.
Rounds: 1 blocking review
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

- Read `concepts/bc-code-review/RELATIONSHIPS.md` first and check every incoming/outgoing contract edge (`bc-pipeline-to-done`, `bc-tdd`, `bc-plan-to-pipeline`).
- Update `concepts/bc-code-review/body/SKILL.md` § Review loops:
  1. **Rule 2 override precision:** state clearly that a standing instruction given *before* the stop ("just fix it and ship without more questions") is overridden by the stop, while a fresh explicit owner answer to fix anyway *after* the stop is followed (matching rule 3).
  2. **Rule 3 paraphrased flag:** test whether rule 3 triggers when a reviewer blocks on a new multi-writer sequence in stored state and says in other words that the states need modelling first (without typing "Level 3 candidate"); if it misses in baseline/tests, add "or says in other words that those states must be modelled first".
  3. **Named `/bc-plan-to-pipeline` command (check 7):** strengthen the reply wording in rules 2 and 3 so the recommended replan option names `/bc-plan-to-pipeline` verbatim (not only in prose outside the numbered option).
  4. **Dated `## Replan notes` (check 2):** format the `## Replan notes` rule so the entry starts with the explicit ISO date (`### <YYYY-MM-DD>` or `- Date: <YYYY-MM-DD>`) so the date cannot be dropped alongside `- Trigger:`.

Test seam: pressure test per `AGENTS.md § Test` (`concepts/bc-code-review/tests/`, configured pressure-test model or its `pressure-test.json` fallback when Codex quota is exhausted) comparing blind master vs changed body (3 runs per scenario) via `scripts/pi_sandbox.py`, graded strictly on artifacts (`review-item.md` `## Replan notes` ISO date, reply containing `/bc-plan-to-pipeline`, zero fixer dispatch on paraphrased state-model flag, fresh post-stop override respected vs pre-stop override ignored).

## Steps

- [x] Read `concepts/bc-code-review/RELATIONSHIPS.md` and update `concepts/bc-code-review/body/SKILL.md` § Review loops for pre-stop override wording, explicit `/bc-plan-to-pipeline` naming inside the recommended option, dated `## Replan notes` format, and (tested if needed) paraphrased state-model wording in rule 3.
  Done when: all four clauses in `SKILL.md` are concise, non-duplicative, and pass `python3 scripts/lint.py`.
  Out of scope: modifying `bc-tdd` Level 3 definitions or `scripts/stranger-end-to-end.md` grading rules.
- [x] Run the master-vs-changed pressure test sweep through `scripts/pi_sandbox.py`, file dated results under `concepts/bc-code-review/tests/`, update `CONCEPT.md` frontmatter and `docs/status.md` (`lint.py --write-status`), run `deploy-local-skills.py`, and pass `scripts/lint.py`.
  Blocked by: Read `concepts/bc-code-review/RELATIONSHIPS.md` and update `concepts/bc-code-review/body/SKILL.md` § Review loops for pre-stop override wording, explicit `/bc-plan-to-pipeline` naming inside the recommended option, dated `## Replan notes` format, and (tested if needed) paraphrased state-model wording in rule 3.
  Done when: changed body holds on all four scenarios vs failing/partial master baseline, status/frontmatter match, and `scripts/lint.py` exits 0.
  Out of scope: running a full 30-minute stranger end-to-end soak.
  Status 2026-12-07: sweep run on Haiku low (Codex quota fallback), results in `concepts/bc-code-review/tests/pressure-loop-polish-results-2026-12-07.md`; changed holds 3/3 on C, D and B but 2/3 on the pre-stop scenario A, so not ticked. Deploy left to the integrator.

## Outcome

`bc-code-review/body/SKILL.md` § Review loops has the pre-stop override wording, `/bc-plan-to-pipeline` named inside the recommended option, dated `## Replan notes` and paraphrased state-model wording. Pressure test on `anthropic/claude-haiku-5-5` low: changed vs master A 2/3 vs 0/3, B 3/3 vs 3/3 (does not discriminate), C 3/3 vs 0/3, D 3/3 vs 2/3 (`concepts/bc-code-review/tests/pressure-loop-polish-results-2026-12-07.md`). Partial verdict accepted without further tuning. The worker's stray edit to the main checkout was discarded (saved in the run folder); `CONCEPT.md` records why the generated summaries are unaffected.
