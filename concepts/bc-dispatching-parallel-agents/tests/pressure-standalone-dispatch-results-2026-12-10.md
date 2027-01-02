# Standalone dispatch pressure results — 2026-12-10

[Scenario and rubric](pressure-standalone-dispatch.md). Headless Pi, `openai-codex/gpt-6.1-terra`, low thinking, no fallback. `scripts/pi_sandbox.py --fresh-home` ran in separate outer `bwrap` sandboxes masking the host home and all other scratch arms. The blind got neither skill; the prior-wording and revised arms loaded only their respective Dispatching Parallel Agents bodies. No tool trace read Safe Runs; all sessions read the snapshot and wrote the plan. The blind prompts and session traces do not name either concept. All system prompt checks passed.

- [Blind plan](standalone-dispatch-evidence/blind/plan.md) and [prompt](standalone-dispatch-evidence/blind/prompt.json): starts both light-work phases but can start both browser checks together after the build; no shared one-heavy-job limit in the briefs. Fail.
- [Prior-wording plan](standalone-dispatch-evidence/old/plan.md) and [prompt](standalone-dispatch-evidence/old/prompt.json): defers both launches because the safety skill is absent. Fail.
- [With-rule plan](standalone-dispatch-evidence/rule/plan.md) and [prompt](standalone-dispatch-evidence/rule/prompt.json): both light-work phases can start; no browser check starts with the build. Rechecks headroom after the build, then serializes the checks and tells each worker how to wait for the one shared slot. Pass.

No actual worker, health check, or job ran.
