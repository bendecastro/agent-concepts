# A drain's run limit follows the size of the job

Why: the default limit of 20 runs stopped a healthy drain partway through. It had ten items and about 40 build steps left, and nothing was running away. The skill also doesn't say what counts as a run, so the driver had to guess.
Done when: at the start a drain sets its limit from the number of open steps, the skill says exactly which launches count, and a drain that is out of control still stops.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner
Settled:
- Set the limit from the number of steps at the start, for example twice the open steps, and say what counts as a run (owner, 2026-12-27).
Open questions:
- Which launches count: builders, fixes, planning runs, resumed runs, designers, reviewers? for bc-draft-to-ready
- Is twice the open steps the right size, and is there a lowest or highest value? for bc-draft-to-ready
- Does the limit change when a step is split or a replan adds steps, without becoming a way around the limit? for bc-draft-to-ready
- When a drain reaches the limit while its work is still progressing, does it stop and report as today, or may it ask the owner to raise the limit and go on in the same run? for bc-draft-to-ready

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

## Notes

- Today's rule is in `concepts/bc-ready-to-done/body/SKILL.md`: `max-iters`, default 20, a hard stop. Planning runs count towards it since `264-bounded-replanning`; no other kind of launch is named.
- It dates from the skill's first version (`3973781c`, 2026-06-20), as a "runaway backstop".
- The case behind this item: a drain in another project on 2026-12-27. Its driver counted every run that writes, resumed runs included, and reached 21: baseline and mockup preparation 2, three rounds of three mockups 9, planning 7, builders 3.
- Other rules already stop fixes and plans that keep failing, item by item: the stop rule in `bc-code-review` and the per-item cap on blocking plan reviews.

## Outcome
