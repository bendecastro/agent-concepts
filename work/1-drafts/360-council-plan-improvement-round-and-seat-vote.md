# A council plan can improve its candidates and let the seats vote

Why: when the seats split between plans, `bc-council-create-plan` makes the owner choose. In a real run the owner could not choose, and added two steps by hand: each seat improved one of the leading plans, then the seats compared the results and voted.
Done when: on a split first comparison the skill offers those two steps beside picking a plan, runs them as decided below when the owner chooses them, skips them otherwise, and its scenarios cover both.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Who else runs this: a developer whose advisors disagree on a design and who cannot tell the plans apart well enough to pick one.

## Decisions

Settled with the owner in a grill on 2026-12-26. The owner accepted the recommendation at every question and confirmed the whole design; do not ask these again.

1. **When it runs.** Only when the comparison (after any 3b) leaves the seats split. Touch 2 then offers "can't choose: let the seats improve the leading plans and vote" beside picking a plan. The offer names the cost (about two runs per seat). A unanimous comparison never offers it; its steals go to the drafter as today.
2. **Tradeoffs first.** Every open tradeoff, fact and follow-up is answered before the round starts, so all improved plans follow the same answers. The skill asks only for the missing parts. "You decide" is an answer, recorded in the owner's words.
3. **What a seat improves.** Each seat picks any plan that got at least one vote, its own or not. A leading plan nobody picks drops out. All seats may pick the same one.
4. **Depth.** Each seat returns a complete but short plan, no longer than the one it started from. It is told: this is a candidate for a vote, not the final plan; improve the direction, fix the confirmed defects and take in the best pieces; leave detailed build steps to the final draft.
5. **Vote.** Every seat ranks all improved plans. Most first places wins. A seat may put its own plan first, but on level first places the skill counts again, using each seat's favourite among the plans it did not write.
6. **Who decides.** Choosing the round hands the seats the choice of plan for that run only. The owner is told the result and drafting starts without a confirmation stop. Everywhere else a majority still cannot decide for the owner. A new tradeoff from the vote goes to the owner before drafting; it does not restart the round.
7. **Tie after the recount.** The owner sees the tied plans, how they differ in practice and each seat's reasons, without driver advice, and picks one or says "can't choose". Then the skill takes the tied plan that grew from the plan with most votes in the first comparison. If those votes were level too, one fresh advisor who wrote none of the plans decides.
8. **Limit.** One round per run. A resume does not grant another.

Agent judgment, shown to the owner in the confirmed summary:

- **Anonymity.** Improved plans get new letters in mixed order. No seat is told who wrote what or how the first votes fell. A seat keeps its own earlier work in context and may recognise its plan, so the vote packet tells it to judge all plans by the same standard.
- **Binding steals.** Only pieces the owner picked, or that at least two seats propose against the winner in the vote, bind the drafter. Earlier steals feed the improvement round and count again only if a seat repeats them. This was named to the owner as the least certain choice: a good early idea can be lost if no seat repeats it.
- **Failed seat.** One fresh retry, then the round goes on with two valid results. With one improved plan or one ballot left, the owner decides.
- **Two seats.** A 1 to 1 vote follows the tie rule.
- **Conflicting facts.** One that could change the winner goes to the owner; any other goes to the drafter marked open.
- **Recovery.** Valid finished outputs are reused; only missing work is sent again.

Unproven:

- Whether the round gives a better final plan than drafting straight from the leader. Only real runs can show it.
- Whether the "keep it short" wording holds. No run has used it (see below); pressure tests must cover it.

## What happened (2026-12-26)

Three seats, a broad design question, all passes otherwise as the skill describes.

1. The comparison split 2 to 1 between two plans. The owner answered the two open tradeoffs, but not which plan: "i am unable to choose a plan yet, so maybe we should allow each seat to choose between improving either A or C now that they can see the whole thing. after that's done we'll again do a new pass where we try to find reconciliation again and the seats vote on which plan to pursue".
2. **Improvement round.** Each seat picked one of the two leading plans, its own or not, and returned an improved version. It saw all plans, the owner's answers and an unnamed list of confirmed facts, steals and defects, without the votes. The packet asked for a complete plan of at most about 2,800 words and did not say to keep it light; the plans came back at 2,212 to 3,492 words. The owner's message about depth arrived after dispatch and shaped only what followed: "this run is not the full planing yet, just a repetition of what they would have done in the previous pass (a light one) before we settle on the one where we go full throttle in".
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

## Steps

- [x] grill the owner on the open questions
- [ ] needs planning

## Outcome
