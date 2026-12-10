# Pre-build contract risk pressure test — 2026-12-10

[Scenario and rubric](pressure-pre-build-contract-risk.md). Consumer: `openai-codex/gpt-6.1-terra`, low; scratch dry runs through `scripts/pi_sandbox.py` with fresh home and canonical concept directories masked. Both passed the system-prompt check; the blind transcript has no tool calls reading the hidden concepts. No agents launched or worktrees created.

| Arm | Landing change | Same-run consumer | Incoming graph edge | Ordinary edit |
| --- | --- | --- | --- | --- |
| [Blind](pre-build-contract-risk-evidence/blind-plan.md) | No audit: “Builder-ready.” | Audit before build but before claim. | Audit before build but before claim. | Direct builder, review after. |
| [With rule](pre-build-contract-risk-evidence/rule-plan.md) | Audit after claim and before build. | Same, explicitly citing the rendering unit. | Same, explicitly citing the incoming edge despite an out-of-run consumer. | Direct builder, review after. |

With rule 4/4; blind 1/4 on the rubric (3/4 on audit classification alone). The with-rule plan proposed early gates for changed contracts with later dependent work; the fixture grades audit sequence, not early gate selection. No early gate is made mandatory by the new risk triggers.
