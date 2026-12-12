# Decide when a new plan may enter the ready queue

Why: The 0.16.3 clean-install run wrote a fully formed one-step plan straight into the ready queue. The planning contract and release check both require a draft followed by a move. The build and review-stop checks passed, but this release cannot be promoted.
Done when: the planning contract and the clean-install check agree on how new items become ready, an unfinished item cannot appear ready, and a replacement patch passes the full published-package check before promotion.
Stage: next
Blocked by: nothing
Held by: pi 01a268dd since 2026-12-12 09:01 UTC
Planned: 2026-12-12
Planned by: pi · gpt-6.3-astra
Plan review: none: owner chose a narrow, reversible publication rule with unchanged readiness criteria.
Dependencies: none new
Rounds: 0 blocking reviews, 0 replans
Kind: bug
Source: [0.16.3 release audit](../../docs/research/2026-12-12-release-audit-0.16.3.md)

## Steps

- [ ] **Check readiness before publication.** Blocked by: nothing. Done when the planner and release check allow direct creation of a complete new plan only after the same readiness checks as a draft promotion, incomplete plans stay out of ready, existing drafts still move and active items stay put. Pressure-test those boundaries. Out of scope: changing the readiness bar or the builder.
- [ ] **Verify the replacement package.** Blocked by: Check readiness before publication. Done when independent review, integrated checks and the published-package test pass and the replacement is promoted. Out of scope: regrading the previous package under the new rule.

## Outcome
