# Polish bc-code-review loop stop wording and checks

Why: four small gaps remain in `concepts/bc-code-review/body/SKILL.md` review-loop rules: rule 2's override clause should match rule 3 ("only an instruction given before the stop"), rule 3 needs testing against paraphrased "states need modelling first" reviewer wording, check 7 dropped `/bc-plan-to-pipeline` in three stranger tests (2026-11-28, 0.7.0, and 0.8.0 on Haiku low), and check 2 omitted the date in `## Replan notes` during the 0.8.0 soak.
Done when: `concepts/bc-code-review/body/SKILL.md` addresses all four points and holds in a pressure-test pass covering pre-stop override, paraphrased Level 3 wording, dated `## Replan notes`, and naming `/bc-plan-to-pipeline` in the stop recommendation.
Stage: next
Blocked by: nothing
Kind: bug
Source: 088 re-review, 089, 0.8.0 stranger soak

## Steps

- [ ] Clarify in rule 2 of `concepts/bc-code-review/body/SKILL.md` that only instructions given before the stop are overridden, strengthen the `## Replan notes` date requirement and explicit `/bc-plan-to-pipeline` stop-reply wording, and test whether rule 3 fires on paraphrased "states need modelling first" findings (adding "or says in other words" if needed).
- [ ] Run one pressure-test sweep through `scripts/pi_sandbox.py`, update `CONCEPT.md` / `tests/` / `docs/status.md`, deploy symlinks, and pass `scripts/lint.py`.

## Outcome

Pending.
