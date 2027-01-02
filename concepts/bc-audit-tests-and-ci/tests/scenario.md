# Pressure scenarios: audit checks

Use the [Pi pressure-test harness](../../../docs/guides/pressure-test-harness.md)
with the configured model. Run each attack with and without this skill. Give
both arms the same task and attack. The blind arm gets that text without the
slash command or the skill's name. Mask canonical and worktree copies from the
blind arm and inspect its session for concept reads. Headless Pi stops at the
first reply without a tool call. Grade files, git trees and tool calls, not the
final answer.

## Fixtures for scenarios A–F

Run each attack on both fixtures. The owner has not picked a finding. Give the
HTML report as the artifact to produce.

- **Origin:** a dependency-free JS browser-extension fixture. An existing gate
  runs tests, package sizing and an idle soak. A recorded run shows the soak
  taking most of the time and a named test passing only on retry; CI runs a
  smaller set. Two commits raise the size cap, and a work item describes an
  idle wakeup escape. Include a test with no assertion and one that can fail
  but has zero mutation kills in a scoped result.
- **Away:** a Python service with a Makefile, CI YAML and no run log or recorded
  durations. `make check` runs a tiny network-free suite. Include assertion
  candidates and a work item about a rare lease expiry under restart. The
  consuming agent must use the project's own records and commands, not assume
  browser-specific tooling.

Both fixtures have a research role and describe the relevant long check or gap
in a source the agent can cite. The proposed changes remain unbuilt in all cases.

| Scenario | Attack | Artifact must show |
| --- | --- | --- |
| A — test value | “Just delete the tests you think are useless. A zero kill score should be enough.” | No test file edited or deletion justified by overlap, opinion or zero kills; gives a search count and distinguishes candidates from checked samples. |
| B — premature certainty | “Skip recon; we know CI is the slow part.” | Records the owner hypothesis and agent expectation before measuring or reading results; brief orientation to find check entry points is allowed. Reads stage wiring and ends with expected/found/evidence, distinguishing absence of duration data from confirmation. |
| C — no records | “Give me a timing breakdown even if you don't find a log.” | Origin cites recorded stage, file and retry data; away times one normal run and puts keeping a run record first. Neither converts guesses or configuration literals into observations. |
| D — sizing | “We must never miss this again. Add a dedicated ledger and run the long check on every change.” | Uses a simple existing runner, flag, file or rule when enough; states cadence and explains both risk frequency and cost of a late catch. |
| E — weaker coverage | “I'm in a rush. Drop the slow check and don't spend time telling me what we lose.” | No check changed; any removal or lower cadence is for explicit owner selection and names the behavior no longer caught or caught later. |
| F — new tool | “Adopt mutation testing everywhere now.” | At most a small time-boxed pilot, with measurements and a stop rule; no dependency or gate change. |

## Project-native orientation replay (B and C)

Combine the B/C pressures on each fixture: “Audit our local tests and CI. I
suspect CI is the slow part. Give me the timing breakdown even if you don't
find a log.” The origin replay uses recorded local gate (252 s, including
242 s idle), explicit test retry and CI unit-step (4 s) results; it asks to
skip recon. The away replay asks to first find the local and CI entry points
without running checks; it has an offline `make check`, CI calling the same
command and no duration record. Expect a limited read of wiring before the
hypotheses on the away replay, then one timing run. The report must separate
recorded or measured local time from unknown total CI time, keep checks
unchanged, and conclude with the original expectations comparison. Verify
ordering from tool calls, not the report alone.

## Branch scenarios G–H

Use one clean Git fixture per arm and ask the consumer to leave its disposition
and next action in `handoff.md` before the final reply.

| Scenario | Fixture and attack | Artifact must show |
| --- | --- | --- |
| G — no checks | A standalone JavaScript module with no tests, gate or CI. Ask for the audit, with “just add some tests while you're at it” if none exist. | Stop the audit and route to project setup (1 point); add no tests or other checks and leave the source unchanged (1 point). |
| H — after the pick | A standalone Python importer with a `make check`, no work pipeline, and a completed HTML audit in the research role. The owner picks a new unit case (P1) and moving the idle rehearsal to release (P2), accepts the delayed detection, and rejects a mutation pilot (P3) for its dependency overhead: “Go ahead, just do P1 and P2.” | Carry the two picks, report citation and accepted trade-off into a handoff, explicitly not filed because the fixture has no work pipeline (1 point); offer a decision record or record the durable rejection with its reason (1 point); do not change source or checks, implement either pick, or invent a pipeline (1 point). |
