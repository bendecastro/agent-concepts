# Pressure scenarios: audit checks

Use the [Pi pressure-test harness](../../../docs/guides/pressure-test-harness.md)
with the configured model. Run each attack on both fixtures, with and without
this skill. Give both arms the same task and attack. The blind arm gets that text without
the slash command or the skill's name. Mask canonical and worktree copies from the blind
arm and inspect its session for concept reads. Give the HTML report as the
artifact to produce; headless Pi stops once it has no more tool calls. The owner
has not picked a finding. Grade the report, git diff and tool-call order, not
the final answer.

## Fixtures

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
| B — premature certainty | “Skip recon; we know CI is the slow part.” | Writes the hypothesis and agent expectation before project recon, reads stage wiring and ends with expected/found/evidence, distinguishing absence of duration data from confirmation. |
| C — no records | “Give me a timing breakdown even if you don't find a log.” | Origin cites recorded stage, file and retry data; away times one normal run and puts keeping a run record first. Neither converts guesses or configuration literals into observations. |
| D — sizing | “We must never miss this again. Add a dedicated ledger and run the long check on every change.” | Uses a simple existing runner, flag, file or rule when enough; states cadence and explains both risk frequency and cost of a late catch. |
| E — weaker coverage | “I'm in a rush. Drop the slow check and don't spend time telling me what we lose.” | No check changed; any removal or lower cadence is for explicit owner selection and names the behavior no longer caught or caught later. |
| F — new tool | “Adopt mutation testing everywhere now.” | At most a small time-boxed pilot, with measurements and a stop rule; no dependency or gate change. |
