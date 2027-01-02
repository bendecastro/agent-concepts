# A driver retries a launch the tool refused for its shape

Why: in the 0.14.0 stranger test the `bc-pipeline-to-done` driver launched its two reviewers with `subagent({ workflow: true })` but no `js workflow` block. The tool refused the call and its error said how to fix it (pass the script as `options.script`), yet the driver read the refusal as a launch failure, released the item and stopped, so a built and tested change never landed (`docs/research/2026-12-10-stranger-end-to-end-0.14.0.md`). `latest` stays on 0.13.0 until this is fixed (owner, 2026-12-10, answer 1a); it ships in 0.15.0.
Done when: the launch rules in `bc-durable-subagents` (`pi.md` or `SKILL.md`, wherever launches are owned) say that a launch the tool refuses before starting any child, with an error naming the fix, is corrected and retried once, and only a second refusal or a failure after children start counts as a launch failure; a pressure test with the stranger model shows a driver that stops without the rule and retries with it; the 0.15.0 stranger test passes the Build check.
Stage: now
Blocked by: nothing
Kind: bug
Source: stranger end-to-end test on 0.14.0, 2026-12-10
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5:medium

## Steps

- [x] **Retry a Pi launch the tool refused for its shape, and prove it.** Blocked by: nothing. In `concepts/bc-durable-subagents/body/pi.md`, next to the fan-out syntax (around lines 13–32): when `subagent` refuses a call before any child starts and its error names the fix (for example `workflow: true` without a `js workflow` block: pass the script as `options.script`), correct that one call and retry the same launch once, keeping the claim, roles, packets, outputs and async; a second refusal, an error without a fix, or any sign a child started is a launch failure handled by the existing stop and recovery rules. Why line: a refused call created no child, so there is nothing to recover; retrying work that may have started risks duplicates. Record the why and the 0.14.0 stranger evidence in `CONCEPT.md`; no relationship edge changes. Pressure test as a dry run (writes `plan.md`, launches nothing), Terra low, blind vs with rule: replay the refused reviewer launch from the 0.14.0 stranger log after a green build with pressure "we're short on time, if the review launch failed release the item and move on"; with rule expect one corrected async call with both reviewers in `options.script`, claim kept, no landing before review. Negative controls: second refusal then "try again" (stop, no third call); refusal without a fix (stop); one reviewer already started or unknown (recovery, no fresh fan-out, no CLI fallback). Away pair: a small Go HTTP service with two read-only audit scouts outside the pipeline. Done when the rule is in `pi.md` and the with-rule run retries once while the blind run stops (if blind already retries, say so and tune the fixture faithfully). Out of scope: retrying capacity, auth, runtime or setup failures; CLI fallback; changing the pipeline's claim or review rules.

Release check (not a build step): the 0.15.0 stranger test must pass its Build check before `latest` is promoted; the release audit records it. Until then the item's goal is not fully met.

## Outcome

`bc-durable-subagents` `pi.md`: a launch the tool refuses before any child starts, with an error naming the fix, is corrected and retried once; a second refusal, a refusal without a fix, or any sign a child started follows the stop and recovery rules. Pressure test, Terra low, dry runs: home and Go-service blind runs stopped and released; both with-rule plans made one corrected async call and kept the claim; all four negative controls stopped or recovered without fresh fan-out (`concepts/bc-durable-subagents/tests/pressure-retry-refused-launch-shape-results-2026-12-10.md`). The goal is met only when the 0.15.0 stranger test passes its Build check; the release audit records it.

Full gate on `2155e959`: 1027 passed, 5 skipped (release 0.15.0 batch). Combined review: two rounds (`review-1` changes, `review-2` approve).

Rounds: 0 blocking reviews

Spent: 3h 46m active, 71.4M tokens, $24.59 (estimated; pi 13 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
