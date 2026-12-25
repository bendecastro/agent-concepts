# The plan council shows which answers the owner wrote

Why: in a plan council the owner can answer a question by accepting an advisor's recommendation. The advisors then can't tell that answer from one the owner worked out alone, and the owner wants them to weigh the two differently.
Done when: the questions-and-answers log in `bc-council-create-plan` labels every answer as either the owner's own words or an accepted recommendation, says once what the labels mean, still names no seat, and the changed rule has a held pressure test.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner request
Who else runs this: a developer planning a feature for a mobile app: they accept two recommendations and write one answer, and each advisor sees which is which. A developer who answers every question in their own words: every answer carries the same label, and nothing else changes.

## Evidence

- **What the owner asked (2026-12-25, during a plan council):** "and do they know that when there is a replacement i am actually choosing a recommendation (like is it labeled)? this could be of weight because sometimes i get influenced by the llm, which is a distinction from when i use my own brain. just a label would suffice certainly". The owner then chose to have this filed for every future council.
- **The rule today:** `concepts/bc-council-create-plan/body/references/pass-contracts.md`, "Shared log", replaces an accepted recommendation with `Owner chose: "<exact lean text>"`. The words "Owner chose" do not say that an advisor wrote the text, and no line explains it.
- **Wording used in that council from the drafting pass on:** `Owner, in their own words: "..."` and `Owner accepted a recommendation (an advisor wrote this text): "..."`, with a short note at the top quoting the owner's reason.

## For planning

- The labels must not show which seat made the recommendation, so the blind passes stay blind.
- Decide how to label a mixed answer, where the owner accepts a recommendation and adds a condition.
- Check whether owner decisions at the second owner touch need the same labels in the drafting packet.
- `concepts/bc-council-create-plan/tests/scenarios.md` H5d expects `Owner chose:` and changes with the rule.

## Steps

- [ ] needs planning

## Outcome
