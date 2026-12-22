# A narrower review is not a changed check

Why: stop rule 2's plan branch says to "change what is checked" after two blocking plan reviews in a row on new sequences. A driver met that by sending a narrower review of the same plan text, and two more blocking rounds followed. Only then did a generated-history check run, and it found every remaining violation class in one pass.
Done when: the plan branch of stop rule 2 in `concepts/bc-code-review/body/review-loops.md` says that a changed check must not rely on a reviewer spotting sequences by reading (a model, generated histories or a test), and that a review narrowed to part of the same text does not count. A pressure test shows that a driver at the stop picks such a check rather than a narrower review.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve
Who else runs this: a planner revising a payment-retry design after two reviews each found a new race between the retry job and a webhook; a team writing a sync protocol spec in a docs-only repository, reviewed by two agents in turn.

## Steps

- [ ] needs planning

## Evidence

Report: `2026-12-22-agent-concepts-handoff-council-session.md` in the owner's private agent-reflect report folder, proposal 1 (the owner picked it on 2026-12-22).

- **Incident (2026-12-22, planning item `324-handoff-pickup-before-pipeline-work`, Pi, `anthropic/claude-opus-5-5`):**
  - **Round 2 (re-reviewer, about 06:40 UTC):** it wrote "Both substantive blockers are new sequences… Under rule 2, stop the whole-plan fix loop and change the check". The driver replied that it was "narrowing the check instead: a table of who may consume a session handoff and when, sent alone to a fresh reviewer".
  - **Round 3 (that focused review, about 06:59):** blocked on new sequences again. The driver judged this "the check doing its job", applied the fixes, and sent the same kind of review.
  - **Round 4 (about 07:04):** blocked on three more new sequences. The driver stopped the loop and asked the owner.
  - **After the stop:** the owner chose a generated-history simulation (a pure Python model of the rules, all two-actor interleavings, checked against forbidden outcomes). Its first run found 10 violation classes and 12 undefined actions at once (about 07:23). After the fixes, one more review found a single wording gap, and the next review approved.
  - The item's published plan records `Rounds: 6 blocking reviews, 0 replans`. The simulation is in `work/1-ready/324-handoff-pickup-before-pipeline-work/evidence/simulation/`.
- **Rule text:** `concepts/bc-code-review/body/review-loops.md:31` reads: "**Outside drain replanning, when both reviews covered only a plan**, change what is checked instead of another whole-plan loop. For example, specify forbidden outcomes and independently check a pure model's expected results on generated histories. If no different check fits, stop." It does not say whether a narrower review of the same text counts as a different check.
- **Frequency:** once, in this session; other cases are `not known`. Scripts item `008-mac-mpd-playcount-sync-write-path` had five review rounds before its state model (2026-11-30 to 12-07). That started before the stop rule existed (2026-11-28 log entries for 068 and 086), so it is not counted. Recurrence would show if another plan loop answered rule 2 with a narrower review.
- **Would and would not have prevented:**
  - Would likely have saved round 3 or round 4 (two reviewer runs plus fixes, about 25 minutes of wall time) and one owner stop question.
  - Would not have prevented the owner's blindspot question between rounds 2 and 3, which changed the plan's scope (unattended runs read handoffs and never move them). That change made round 2's findings moot.
- **Existing coverage:** rule 3 of the same file (a Level 3 candidate on multi-writer stored state) forces modelling first, but only when a review names the state that way. Rounds 2 and 3 did not.
- **Rough cost (estimate):** one sentence in `review-loops.md` plus a paired pressure test on the pressure-test model. The fixture would be a plan with two blocking reviews on new sequences, graded on whether the driver picks a reading-independent check. About two hours.
- **Overlaps:**
  - Draft `328-step-back-triggers-at-counted-moments`: its trigger 4 also edits stop rule 2 (blockers that concentrate on one requirement). Planning both together keeps the rule coherent.
  - Draft `329-council-gets-owner-words-and-asks-questions`: no overlap.
