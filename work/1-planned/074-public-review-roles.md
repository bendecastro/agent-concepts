# The review loop's limits are public, without new roles

Why: the owner's review loops use private roles: `re-reviewer` (the first re-review covers the whole change plus fixes), `post-review-patcher` (fixes only cited findings, asks before redesign), `fix-verifier` (fix-only checks, only after a full re-review), plus `routine-worker` and `locator`. Public ships only the three pipeline roles and a narrower re-review, so a stranger's review loops behave differently from the owner's. Evidence: the run folder `2026-11-28-private-to-public` (rules, pi-ext and concepts reports).
Stage: next
Blocked by: nothing
Kind: feature
Source: private-to-public audit 2026-11-28 (owner rec)
Dependencies: none new

## Requirements (not planned yet: run bc-plan-to-pipeline)

- **No new roles.** Strangers keep the roles stock pi-subagents and the pipeline already give them; the owner judged his extra roles too fine-grained for others (2026-11-28). Port behaviour as contracts any reviewer or fixer follows, not as role profiles.
- Decide, with evidence, whether the first re-review covers the whole change (private) or the changed hunks (public pipeline); the two conflict on purpose today.
- The fixer's limit (fix only the cited findings; ask before any redesign) and the later-rounds-only fix check become contracts in `bc-code-review` or the pipeline rework contract.
- Blocked by `068-replan-protocol` (done) because both edit the review-loop home.
