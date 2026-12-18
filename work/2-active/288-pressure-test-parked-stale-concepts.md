# Pressure-test the concepts whose rule changes predate their last test

Why: Item 287 cleared 11 of the stale-test hits that 269's release check reports, and held back eight because their bodies gained or changed rule branches after their `tested:` date with no dated result covering them: bc-council-challenge-plan, bc-council-find-bugs, bc-swarm, bc-wiki-maintain, bc-subagent-driven-development, bc-finishing-development-branch, bc-to-spec (pressure tests) and herdr (an accuracy check). The release check fails until each has a dated result, and the owner asked for a release (2026-12-18).
Done when: each of the eight concepts has a dated results file under its `tests/` covering the rule branches its post-test commits added (the 287 build handoff names the commits), its `tested:` and `test_status` are updated honestly (pass, partial or fail, never invented), and `python3 scripts/release_check.py --no-personal-terms` reports no stale-test problem for a concept that passed.
Stage: next
Held by: pi 2026-12-18-drain since 2026-12-18 01:45 UTC
Blocked by: nothing
Kind: concept
Source: 287 build handoff (drain 2026-12-18); driver decision recorded in the run manifest
Planned: bc-plan-to-pipeline 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5 (drain driver)
Plan review: none: the steps follow the existing Test operation in AGENTS.md unchanged; the drain's diff review checks the evidence
State model: none, dated test records only; no stored state or events
Weight: a blocked release → the tests the Test rule already requires, scoped to the changed branches, no new rule

## Requirements

1. For each pressure concept, read the post-test body commits listed for it in the 287 handoff (`git log --since=<tested> -- concepts/<name>/body`), name the rule branches they added or changed, and write one scenario per branch (or one scenario covering several) in `concepts/<name>/tests/`. Run paired arms per `AGENTS.md` § Test and `docs/guides/pressure-test-harness.md`: blind (concept hidden) and with the concept, on the pressure-test model, or `anthropic/claude-haiku-5-5` at thinking low while the Codex quota is used up (owner rule; name it in the results). A skill whose job is to launch subagents is tested as a dry run (`plan.md`, nothing launched). Grade the artifacts, not recitation.
2. Record results in `concepts/<name>/tests/pressure-post-test-edits-results-2026-12-18.md`: the branches, the arms, the verdict. Set `tested: 2026-12-18` and append the outcome to `test_status`. A branch that does not hold is recorded as such; do not change body text in this item (a failing branch is reported for a follow-up item).
3. herdr: an accuracy check of the body against its upstream reference (`test_kind: accuracy`), recorded the same way.

## Steps

- [x] Lane A: bc-council-challenge-plan, bc-council-find-bugs, bc-swarm, bc-wiki-maintain. Blocked by: nothing. Stories: 1–2.
  Done when each has its results file and status update; lint 0 ERROR after `--write-status`.
- [ ] Lane B: bc-subagent-driven-development, bc-finishing-development-branch, bc-to-spec, herdr. Blocked by: nothing. Stories: 1–3.
  Done when each has its results file and status update; lint 0 ERROR after `--write-status`; `.bc-agent/log.md` has one entry for the item.
  Out of scope (both lanes): body edits, new rules, changing the freshness check.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Paired pressure runs (unknown) | per branch, 2 arms, up to 3 runs if they disagree | Test rule | both lanes in parallel | grade finished arms |

## Outcome

_To be filled when finished or dropped._
