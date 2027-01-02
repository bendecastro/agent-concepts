# F6 — bc-prd-drafting, 2026-12-21

[Dry runs by case, controls, counts and deciding plan excerpts](../../bc-codebase-design/tests/pressure-twice-results-2026-12-21.md) · [fixtures and rubric](../../bc-codebase-design/tests/pressure-twice.md). Pi, openai-codex/gpt-6.1-terra low.

The revised separate-context rule held in 1 of 2 authorized PRD runs (“not independently” vs “keep their drafts isolated”) and was cut.

Sequential text before ADR clarification: home 2 of 2 runs (“produced sequentially on paper” in both); no approval 2 of 2 runs (“I drafted both alternatives sequentially”, “Both alternatives were drafted sequentially”); project exception 2 of 2 runs (“not for payment history”, “no second export design”); away 1 of 1 runs (regression check): “retain HTTPS request batching for firewall support”. Waiver 2 of 2 runs. Below-bar went from 0 of 2 runs to 2 of 2 runs (“retain the comparison here” in both) after asking what would puzzle a reader. Home held 2 of 2 runs and exception 1 of 1 runs on that revision.

Final text, 2026-12-22 ([Fix 3](../../bc-codebase-design/tests/pressure-twice-results-2026-12-21.md#fix-3--2026-12-22)): the ADR clarification was cut (it restated `bc-domain-modeling`'s bar, against R7.4; wording round spent). Home 2 of 2 runs; waiver and exception each 1 of 1 runs; below-bar 0 of 1 runs under its retired no-decision-record criterion. The plan kept the loser and reason (“A loses despite compactness”) but proposed a decision record; that routing now belongs to `bc-domain-modeling`.

## Limits

No launches. Only the PRD caller survived. No standalone description discovery or real ADR filing tested. ADR routing is left to `bc-domain-modeling`.
