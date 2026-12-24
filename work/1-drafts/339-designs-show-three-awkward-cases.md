# A design that costs money or waiting time is shown with three awkward cases

Why: an agent showed designs for paid, shared machines that worked for the usual job. The owner found the weak spots with their own examples, one question at a time, and each led to a change.
Done when: before `bc-brainstorming` first shows a design that costs the owner money or waiting time, the agent has worked through one very large job, many tiny ones, and one that hangs, and shows the cost and total time of each. A paired pressure test shows the new text produces them where the old text does not, and that a design without such costs stays as short as before.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve
Who else runs this: a team choosing hosted build machines (the cases show what one stuck build costs); a web shop designing nightly image processing (the cases show one huge catalogue, thousands of single images, and a job that never ends).

## Evidence

Observed 2026-12-23 in one session about renting machines for test runs (private reflection report of 2026-12-24, proposal 5).

| Time (UTC) | The owner's words | What changed |
| --- | --- | --- |
| 16:40 | "what would happen if a process got stuck" and "a machine ends up being used for a long time but as a waste" | a time limit for each rented run |
| 17:47 | "how much agents wait before starting is not the only thing i care about. i also care about how much time the whole thing takes" | one run is split over several machines |
| 18:47 | "if a test bundle with 10 test has a test that takes 15 minutes and 9 that take 10 seconds each, so we still run it in 10 machines?" | the fewest pieces that do not lengthen the run |
| 18:50 | "doing it that way would make me waste money for nothing" | machines sleep after one idle minute |
| 19:04 | "we made many changes so far, and they all came after i nudged you. do we have more blindspots?" | a search that found five more |

- **How often:** five times in this session; other sessions were not searched. It recurs if another design changes after the owner supplies such a case.
- **What it would not have prevented:** the second row is a goal the agent did not ask about, not a missing case.
- **Existing cover:** a text search of `bc-brainstorming`, `bc-draft-to-ready`, `bc-grilling`, `bc-codebase-design` and `bc-minimal-solution-ladder` for worst cases, extremes and total time found nothing. The skills were not read in full.
- **Cost (the filing agent's estimate):** a few lines of text and one paired pressure test, about two hours.
- **Overlaps:** 336-plans-mark-unproven-assumptions is about guesses in plans; this is about examples shown before a design is approved.

## Steps

- [ ] needs planning

## Outcome
