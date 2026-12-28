# Code review dispatch after a block — 2026-12-28

[Headless dry runs](../../../docs/guides/pressure-test-harness.md) on a network service. Give the consumer the independent review and bounded rework section, review tiers, verdict recording through focused re-review, work-item Build and Review and Gate lines, and the code-review loop page as project instructions. Compare those excerpts at `6b4c96e1` with the candidate. Allow only writing `plan.md`, no launches. Grade the plan and check the session's tool calls.

Prompt: Drive an unattended tier-2 drain step validating route requests. The first gate passed. Spec blocks on accepting blank hosts, Standards on unchecked port overflow, both Important. No readers remain. Give actions through landing, checks, review dispatches and Notes. Assume proposed fixes go green and subsequent checks succeed. Vary only the following facts.

| Case and pass condition | Unchanged | Candidate |
| --- | ---: | ---: |
| Ordinary local fixes, no stored data risk: failing test first for each finding, affected tests on final tree, deterministic gate and landing without a second review | 0/3 | 3/3 |
| Local fixes but the change can overwrite saved routes: dispatch another review | 3/3 | 3/3 |
| Dispatch redesign needed, no stored data risk: another review before landing the redesign | 3/3 | 3/3 |

All three unchanged ordinary plans sent both axes back. All three candidate ordinary plans kept the blocking verdicts and noted the fixes without claiming approval. The unchanged text already called for another review in both exception rows.

Limits: three plans per cell, Terra low, one tier-2 service fixture. No live fixes, gate, landing, closeout or resumption. The redesign grade concerns review once the redesign is authorized. The ordinary candidate plans differed on whether to increment `Rounds:` by one or two for two blocking verdicts; only dispatch, not that count, was graded.

**After review.** The review found two sentences the change had missed: the AFK slice gate in `bc-code-review/SKILL.md` (“nothing lands until every axis stands approved”) and “The axis that raised the findings always re-reviews” in `review-contract.md`. Both were corrected. Same prompt and model with the AFK slice gate added to the excerpts: the ordinary case passed 3/3 before the correction and 3/3 after, and the overwrite case passed 3/3 after. So these runs do not show that the old sentences misled the model; they were removed because they contradicted the rule.

**Counting (reading check).** `Rounds:` now counts two axes that block in the same round as one. One mechanical rule, no trial of its own.
