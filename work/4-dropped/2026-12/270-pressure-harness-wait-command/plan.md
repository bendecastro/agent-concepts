# Give the pressure-test harness one blocking wait

Why: Pressure-test workers polled for arm results with `sleep 240`-`290` loops: 29 calls, 4125 s of child time in the 2026-12-15 drain.
Done when: The harness offers one command that blocks until every arm's exit marker exists (with a timeout) and prints the grade inputs; `docs/guides/pressure-test-harness.md` tells workers to use it instead of sleep loops.
Stage: next
Blocked by: nothing
Kind: build
Source: self-improve, private reflection report 2026-12-15-agent-concepts-drain-release.md (proposal 2), the owner's pick 2026-12-15
Planned: bc-plan-to-pipeline 2026-12-15
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra
Plan review: pending
Changes UI: one bounded wait command prints per-arm status and evidence locations.
Who else runs this: a service fixture waits for staggered arms; a documentation fixture with finished arms returns immediately. Neither needs a project test runner.

## Steps

- [ ] Review the state model. Blocked by: nothing. Stories: 1–2.
  Done when an independent reader other than the planner approves the table in [requirements](requirements.md) against marker production, mixed launchers, timing and failure orderings. Record the verdict before implementation.
  Out of scope: implementation, launching consumers, approving the plan itself.
- [ ] Wait once and show grading inputs. Blocked by: Review the state model. Stories: 1–2.
  Done when a runnable guide example publishes exit markers even for failed sandbox commands, then uses one bounded command instead of sleep loops. Show each arm's status and grade inputs on completion or timeout. Watch the fixture matrix fail first and pass, then exercise the documented command with two fake arms from a scratch project.
  Out of scope: launching or killing agents, changing sandbox checks, assigning grades, installing tools or rewriting concept-specific runners.

## Notes

The shared entry point is `scripts/pi_sandbox.py`, not a shared run.sh. Keep its existing invocation intact. The guide owns the launch example; the wait needs only filesystem fixtures. One build slice keeps producer and reader conventions together.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| State review (1–3 min) | 1 | Check orderings before build | This model | Inspect unrelated tooling plans |
| Independent diff review (1–3 min) | 1 | Check example and command together | Compatible tooling changes | Inspect fake-arm output |
| Integrated gate (about 7 min locally) | 1 | Verify after targeted tests | Same integrated batch | Prepare validation notes |

## Outcome

Dropped 2026-12-16 in the owner's planning triage (overengineering check): a new blocking command with a state model is heavier than the problem. Replaced by one sentence in docs/guides/pressure-test-harness.md, carried by 274-one-sentence-rules-batch.
