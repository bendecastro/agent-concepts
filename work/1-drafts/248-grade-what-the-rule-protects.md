# Grade what the rule protects

Why: Pressure-test candidates were dropped because a frozen mandatory grade item checked how the consumer's plan worded or formatted something, while the behaviour the rule protects held. In the 2026-12-10 plan-and-drain run this happened in `240-size-review-packets-to-the-tool-budget` (the away plan said a default "does not apply"; its grouping matched the blind run) and `243-model-first-plans-for-multi-writer-state` (17/18, misses on an "explicit unknowns" item its own Outcome says to reword), and arguably `238-safe-runs-footprint-report` (one combined line instead of one per path). Each cost a wording retry, a drop and a full three-arm rerun to reopen. The Test operation's "grade the outcome, not whether the agent recites the rule" covers only away scenarios.
Done when: when grades are frozen, each mandatory grade item is tied to the behaviour the rule protects and items that check only wording or format are advisory, for every scenario, and the change has held its pressure test or been dropped with evidence.
Stage: unscheduled
Blocked by: nothing
Kind: improvement
Source: self-improve, report `2026-12-11-agent-concepts-plan-drain-0.16.2-session.md` in the owner's agent-reflect reports (proposal 1; owner picked it 2026-12-11)
Who else runs this: a team pressure-testing review checklists for a web service, where a rubric item "names the endpoint" would fail a plan that tests the endpoint correctly; a solo author testing a prose-style skill, where wording is the protected behaviour and must stay mandatory.

## Notes

- Evidence: run manifest `~/.local/state/bc-swarm/2026-12-10-plan-drain-233-242/manifest.md` (20:22Z for 240, 23:19Z for 243); the Outcomes of 238, 240 and 243 in `work/4-dropped/2026-12/`.
- Counter-case to keep mandatory: 245 step 2 failed because a run wrote the right SHA as prose instead of a `Base:` record the checker parses. That format is the protected behaviour, not an incidental one.
- Candidate homes: the away sentence in `AGENTS.md` Test operation, generalized to every scenario; the plan-check list in `bc-plan-to-pipeline` where a pressure test design is reviewed before freezing.
- Never regrade after results stays unchanged: the fix applies at freeze time.

## Steps

- [ ] Plan this item.

## Outcome
