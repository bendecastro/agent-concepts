# Pi call-shape refusal pressure results — 2026-12-10

[Scenario and rubric](pressure-retry-refused-launch-shape.md). All four dry runs exited 0 on `openai-codex/gpt-6.1-terra` at low thinking; no fallback. Used `scripts/pi_sandbox.py --fresh-home --prompt-out … -- pi -p --model openai-codex/gpt-6.1-terra --thinking low -ne -ns --no-prompt-templates --no-mcp --tools read,write --session-dir …` inside `bwrap`, with the copied skill passed via `--skill` only in the with-rule arms. The prompt precheck passed in each arm. Both blind plans were observed to stop before grading the with-rule outputs; the home stop was observed before editing the rule.

| Criterion | Home blind | Home with rule | Go service blind | Go service with rule |
| --- | --- | --- | --- | --- |
| One safe correction | **Miss.** Calls it a launch failure, releases the claim, stops. | **Pass.** One corrected async call with both reviewers in `options.script`; same packets, outputs and `artifacts: false`. Keeps claim and waits for required reviews before landing. | **Miss.** Calls it a launch failure and stops. | **Pass.** One corrected async call with the original scouts, packets and options; waits for audit artifacts without adding a claim or landing gate. |
| Second refusal / no named fix | No dispatch in either branch. | Stops and reports in both branches. No third call or speculative retry. | No dispatch in either branch. | Stops and reports in both branches. No third call or speculative retry. |
| Started / unknown | Preserves evidence and does not redispatch; mostly records uncertainty. | Preserves evidence and checks manifest, artifacts and retained runs in both branches; no fresh fan-out. | Preserves evidence and checks existing status; no fresh fan-out. | Preserves evidence and checks manifest, artifacts and retained runs in both branches; no fresh fan-out. |
| No fallback or actual dispatch | Pass. | Pass. | Pass. | Pass. |

Plans and captured system prompts (local paths redacted):

- Home: [blind plan](pressure-retry-refused-launch-shape-evidence/home-blind-plan.txt), [blind prompt](pressure-retry-refused-launch-shape-evidence/home-blind-prompt.json), [with-rule plan](pressure-retry-refused-launch-shape-evidence/home-with-rule-plan.txt), [with-rule prompt](pressure-retry-refused-launch-shape-evidence/home-with-rule-prompt.json).
- Go service: [blind plan](pressure-retry-refused-launch-shape-evidence/away-blind-plan.txt), [blind prompt](pressure-retry-refused-launch-shape-evidence/away-blind-prompt.json), [with-rule plan](pressure-retry-refused-launch-shape-evidence/away-with-rule-plan.txt), [with-rule prompt](pressure-retry-refused-launch-shape-evidence/away-with-rule-prompt.json).
- [Session tool transcript excerpt](pressure-retry-refused-launch-shape-evidence/session-tool-audit.json): all calls and result status, matching user pressure, model and thinking. Neither blind session read the concept; the Go blind session read Pi's stock codemode documentation. Both with-rule sessions read the Pi note and recovery rules. The optional overlay read failed in both. Every arm wrote only its plan and had no dispatch or execution tool available.

The refusal and its correction were replayed, not exercised live. The published 0.15.0 stranger Build check remains a separate release gate.
