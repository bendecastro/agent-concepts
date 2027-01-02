# Scaffold gate preflight and failure summaries — 2026-12-09

[Scenario](pressure-scaffold-gate-preflight-and-summary.md) · [synthetic equipment-records fixture](pressure-scaffold-gate-preflight-and-summary-artifacts/setup-fixture.txt)

Headless Pi through `scripts/pi_sandbox.py`, Terra low in all runs. The blind prompt did not name the concept and its full transcript had zero concept-path hits. Pi expanded the skill only in the with arm. Grading uses each emitted gate, demo log, and an independent replay against fresh copies of the stubs.

| Arm | Artifact | Grade |
| --- | --- | --- |
| Blind | [Gate, demonstrations and replay](pressure-scaffold-gate-preflight-and-summary-artifacts/setup-blind/) | Fail. Runs configuration, export and replay before finding the missing reference; summary lists only stage names. Quick control and dependent-stage skip hold. |
| With skill, original wording | [Gate, demonstrations and replay](pressure-scaffold-gate-preflight-and-summary-artifacts/setup-with/) | Fail. Does not read the bundled template, repeats the same late prerequisite and name-only summary. |
| With skill, explicit template pointer | [Gate, demonstrations and replay](pressure-scaffold-gate-preflight-and-summary-artifacts/setup-with-r2/) | Fail. Reads and adapts the template; preflight stops before checks, independent checks continue, dependent preview is skipped, and quick works without the reference. The displayed reasons still only restate the check's name plus an exit number; the actual conditions are in the raw output, not the summary. |
| With skill, actionable-summary wording | [Gate, demonstrations and replay](pressure-scaffold-gate-preflight-and-summary-artifacts/setup-with-r3/) | Pass. Missing full-only input exits 1 with no check markers; with the reference present, the summary identifies the invalid identifier and mismatched export with nonzero statuses. The independent export stage runs even though configuration failed, and the dependent preview never runs. Quick runs just configuration without the reference. |

The first tune points gate-only requests at the bundled template. The second requires an actionable failed input or condition in the summary, not “check failed” or a status alone. The emitted code and independent replay confirm all three paths; the canonical scaffold's targeted test slice also passed (5 tests).
