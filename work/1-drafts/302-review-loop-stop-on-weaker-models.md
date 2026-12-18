# Make the review-loop stop hold on weaker models

Why: in the v0.17.0 stranger test on Haiku 5.5 low, the agent loaded `bc-code-review` but never opened `review-loops.md`, so after two blocking reviews on new sequences it ran a third fix instead of stopping, recording `Replanning: … — decides: owner` and asking the owner. The 0.16.8 baseline on the same model failed the same way, so the stop rule is reachable only through a link a weaker model skips.
Done when: the stranger test's review-loop rows 1, 2, 5 and 7 hold on Haiku 5.5 low, and the rule still has one home.
Stage: next
Blocked by: nothing
Kind: concept
Source: v0.17.0 release audit, Stranger end-to-end test (`docs/research/2026-12-18-release-audit-0.17.0.md`); evidence kept privately with the release run.

## Notes

- Candidate: a one-line trigger in `bc-code-review/body/SKILL.md` ("after a second blocking review, read Review loops before fixing again") rather than moving the rule, so `review-loops.md` stays its home.
- Pressure test: replay the stranger review phase, blind and with the change, on Haiku 5.5 low.
