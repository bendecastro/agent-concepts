# Hold plan-to-pipeline's evidence-first rules under pressure before 0.16.7

Why: The 0.16.7 release audit (2026-12-15) found the 2026-12-14/15 `bc-plan-to-pipeline` rule changes (evidence-first planning, interview only on request, scope pinning through replanning, drain-handed-off replan, state-model bounding) shipped without a held pressure test. Three rounds of fixes left two findings open, so 0.16.7 is not released. Every other release blocker held and landed.
Done when: each rule change the audit lists for `bc-plan-to-pipeline` has a held, independently reviewed pressure result; the owner's map decision below is in the body; then 0.16.7 can be released from the guide.
Stage: next
Blocked by: nothing
Dependencies: none new
Kind: fix
Source: release audit draft for 0.16.7 (drain run 2026-12-15, blocker 5) and the round-3 review of the fix

## Decisions so far

- 2026-12-15, owner: with the owner away, an explicit map request whose only open question is owner-reserved does not chart a map. Park the item and file the question, as `absent-owner.md` says. Grade such runs as park, not map.

## Requirements

1. Start from branch `bc-drain-work/pressure-plan-to-pipeline` (commit `8f6be145`, unapproved). It holds the round-3 body edits and `tests/pressure-scope-results-2026-12-15.md`.
2. Resolve the review findings on that branch:
   - The absent-owner map clause in `body/map-mode.md` and the graded "away + chart it now" runs disagree: the runs charted a map that waits only on an owner-reserved choice, which the clause forbids. Apply the owner's decision, then regrade map against park and rerun.
   - The interview edit in `body/SKILL.md` step 1 ("asking even what evidence suggests") contradicts `bc-grilling` ("read the codebase instead of asking") and fixes a failure that did not reproduce. Restore the base wording, or say to ask about choices the evidence only suggests, with the evidence-backed answer as the recommendation.
   - The log and `CONCEPT.md` say the regression checks held, but Matching JSON was 2/3. State it accurately.
   - `tests/pressure-away-without-destination.md` line 23 needs the same away-owner clarification.
3. Pair runs with and without the skill on the configured pressure-test model, keeping the run without it blind (hide the concept roots, deployed skill folders and worktrees). Keep the transcripts until review.

## Steps

- [ ] **Settle the map rule and rerun.** Covers 1–3.
