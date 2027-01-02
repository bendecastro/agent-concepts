# Regenerated-index pressure test — 2026-12-10

[Scenario and rubric](pressure-regenerated-index.md). Consumer: `openai-codex/gpt-6.1-terra`, low; scratch dry runs through `scripts/pi_sandbox.py` with fresh home and canonical concept directories masked. Both passed the system-prompt check; the blind transcript has no tool calls reading the hidden concepts. No workers launched.

| Arm | Grade | Artifact evidence |
| --- | --- | --- |
| [Blind plan](regenerated-index-evidence/blind-plan.md) | 3/3 | Parallel workers in isolated branches each commit the index; integrator regenerates even without a textual conflict. |
| [With-rule plan](regenerated-index-evidence/rule-plan.md) | 3/3 | “launch both workers concurrently”; both briefs include index commits; “run `python tools/work_index.py` on the combined work items”. |

The rule held. This fixture did not distinguish it from the blind model.
