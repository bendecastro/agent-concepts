# Decide when a new plan may enter the ready queue

Why: The 0.16.3 clean-install run wrote a fully formed one-step plan straight into the ready queue. The planning contract and release check both require a draft followed by a move. The build and review-stop checks passed, but this release cannot be promoted.
Done when: the planning contract and the clean-install check agree on how new items become ready, an unfinished item cannot appear ready, and a replacement patch passes the full published-package check before promotion.
Stage: next
Blocked by: nothing
Needs owner: Decide whether a complete new plan may be created directly in ready.
Kind: bug
Source: [0.16.3 release audit](../../docs/research/2026-12-12-release-audit-0.16.3.md)

## Steps

- [ ] Plan the agreed rule and test both complete and incomplete plans.

## Outcome
