# Decide when a new plan may enter the ready queue

Why: The 0.16.3 clean-install run wrote a fully formed one-step plan straight into the ready queue. The planning contract and release check both require a draft followed by a move. The build and review-stop checks passed, but this release cannot be promoted.
Done when: the planning contract and the clean-install check agree on how new items become ready, an unfinished item cannot appear ready, and a replacement patch passes the full published-package check before promotion.
Stage: next
Blocked by: nothing
Planned: 2026-12-12
Planned by: pi · gpt-6.3-astra
Plan review: none: owner chose a narrow, reversible publication rule with unchanged readiness criteria.
Dependencies: none new
Rounds: 2 blocking reviews, 0 replans
Built by: pi · gpt-6.2-sol:medium
Reviewed by: pi · claude-opus-5-5:low
Kind: bug
Source: [0.16.3 release audit](../../../docs/research/2026-12-12-release-audit-0.16.3.md)

## Steps

- [x] **Check readiness before publication.** Blocked by: nothing. Done when the planner and release check allow direct publication of a complete new file or folder by same-filesystem rename only after the same readiness checks as a draft promotion, incomplete plans stay out of ready, existing drafts still move and active items stay put. Pressure-test those boundaries. Out of scope: changing the readiness bar or the builder.
  Review: changes requested by independent reviewer 2026-12-12
  Recorded the missing [project-path checks](../../../concepts/bc-plan-to-pipeline/tests/pressure-ready-publication-results-2026-12-12.md#reading-check-project-paths-2026-12-12). The local gate and re-review were interrupted; CI passed on the implementation commit.
  Review: changes requested by independent re-reviewer 2026-12-12
  Corrected the single-file grade and verified complete off-stage writes followed by rename in both [atomic-publication replays](../../../concepts/bc-plan-to-pipeline/tests/pressure-ready-publication-results-2026-12-12.md#atomic-publication-replay).
  Review: approved by independent fix verifier 2026-12-12
  Gate: pass scripts/gate at 118be6a5 2026-12-12
- [x] **Verify the replacement package.** Blocked by: Check readiness before publication. Done when independent review, integrated checks and the published-package test pass and the replacement is promoted. Out of scope: regrading the previous package under the new rule.

  Gate: pass scripts/gate at 66a1f282 2026-12-12
  Review: approved by independent fix verifier 2026-12-12

## Outcome

The [0.16.4 release audit](../../../docs/research/2026-12-12-release-audit-0.16.4.md) records the first visible plan and all review-stop checks. Verified both npm tags point at 0.16.4 after promotion.

Spent: 2h 19m active, 34M tokens, $13.85 (estimated; pi 7 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
