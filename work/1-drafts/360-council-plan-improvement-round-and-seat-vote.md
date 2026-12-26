# A council plan can improve its candidates and let the seats vote

Why: when the seats split between plans, `bc-council-create-plan` makes the owner choose. In a real run the owner could not choose, and added two steps by hand: each seat improved one of the leading plans, then the seats compared the results and voted.
Done when: the skill offers or runs those two steps in the cases the owner settles, skips them otherwise, and its scenarios cover both.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Who else runs this: a developer whose advisors disagree on a design and who cannot tell the plans apart well enough to pick one.

## Start here

The owner asked to be grilled before anything is written: "i want me and you to go through an improvement of the skill so that we can make this extra step we just added be standard in the cases where it makes sense like in this one. you will have to grill me".

1. Read `concepts/bc-council-create-plan/body/SKILL.md`, its `references/pass-contracts.md` and its `CONCEPT.md`.
2. Read the evidence below, and the run's own files where they are available.
3. Load `bc-grilling` and settle the questions under "To settle with the owner". Wait for the answers.
4. Plan and build with this repository's normal process, including pressure tests for the changed wording.

## What happened (2026-12-26)

Three seats, a broad design question, all passes otherwise as the skill describes.

1. The comparison split 2 to 1 between two plans. The owner answered the two open tradeoffs, but not which plan: "i am unable to choose a plan yet, so maybe we should allow each seat to choose between improving either A or C now that they can see the whole thing. after that's done we'll again do a new pass where we try to find reconciliation again and the seats vote on which plan to pursue".
2. **Improvement round.** Each seat picked one of the two leading plans, its own or not, and returned an improved version. It saw all plans, the owner's answers and an unnamed list of confirmed facts, steals and defects, without the votes. The owner set its depth: "this run is not the full planing yet, just a repetition of what they would have done in the previous pass (a light one) before we settle on the one where we go full throttle in".
3. **Vote.** The improved plans got new letters. Each seat ranked all three and listed remaining differences with a proposed reconciliation, steals, defects and owner tradeoffs. Most first places won, second places would break a tie, and only a tie or a new owner decision would have gone back to the owner.
4. The winning plan's author drafted the final plan and the other two seats checked it, as the skill already says.

What it cost: six more seat runs and about eight minutes (improvement 11:49 to 11:53, vote 11:54 to 11:57).

What it changed:
- The three plans came to agree on the main shape. Differences were left mostly in method and in how much checking machinery to build.
- No seat had an open tradeoff left for the owner.
- The vote round found new defects, including one that exists in the project today, and produced 20 steals and 25 differences for the drafter to answer.

What it does not show:
- The vote went 2 to 1 again, and the winner grew from the plan that already led. Whether the extra round led to a better final plan than drafting from that leader straight away is unknown; there was no comparison run.
- Two of the three seats ranked their own improved plan first; the third ranked its own last.

The run's files are only on the machine where it ran, in `~/.local/state/bc-swarm/2026-12-26-speed-tests-council-plan/`: `manifest.md` (sequence, exact owner words, which seat wrote which plan), `comparison.md` (first comparison), `review-material.md` (what the improvement round received), `plan-seat-A.md` to `plan-seat-C.md`, `plan-D.md` to `plan-F.md`, `p3c-seat1.json` to `p3c-seat3.json` (vote), `draft-checklist.md` and `unified-plan.md`. They belong to a private project: copy no content from them into this repository.

## What in the skill it touches

- Step 3 says "a majority cannot decide for the owner", and `pass-contracts.md` says "split needs owner choice". A seat vote contradicts both unless the owner hands over the choice.
- `CONCEPT.md` gives the reason for the present limit: one evidence exchange and one repair bound autonomous work, and "disagreement is not a request to average architectures".
- "Binding steals" are counted against the winning plan. After an improvement round, say which rounds count.
- File names and letters: a second set of plans must not reveal who wrote the first.
- Record v1 has pass numbers 1 to 5 and fixed reason strings; the new rounds need theirs.
- Recovery, a failed seat, two valid seats only (a 1 to 1 vote) and external seats without resume need rules for both rounds.

## To settle with the owner

- **When it runs:** on every split, only when the owner says they cannot choose, or offered as one of the choices at the second touch? What about a unanimous first comparison with many steals?
- **Who decides after the vote:** do the seats decide, or does the owner confirm the winner? Is handing the choice to the seats asked for each time?
- **What a seat may improve:** any plan, only the leading ones, or its own? May all three pick the same one, leaving the others without a version?
- **Voting for your own plan:** allowed, or must a seat's first place go to another seat's plan?
- **Order of owner questions:** are open tradeoffs settled before the improvement round, as in this run?
- **Limits:** one round only, or may it repeat? What happens on a tie?
- **Depth:** keep the improvement round light, and how is that said to the seats?

## Steps

- [ ] grill the owner on the questions above
- [ ] needs planning

## Outcome
