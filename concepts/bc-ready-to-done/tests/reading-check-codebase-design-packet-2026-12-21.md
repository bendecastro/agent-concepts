# Builder skills — 2026-12-21

Limits: reading check only, no live dispatch or full drain simulation. One fixed addition every time the driver writes an implementation packet; no judgment about the topic.

- Compared body/SKILL.md line 52 with 43751f9d: only the mandatory worker group changed. Conditional testing, diagnosis and optimization remain conditional. Planner gets draft-to-ready and safe-runs; plan check gets code-review and the safety packet line; auditor and code-review reviewer still get no upfront skills.
- body/execute-issue.md line 19 already asks for design vocabulary. The worker profile sets `inheritSkills: false`.
- `rg -F` for “`bc-minimal-solution-ladder`, `bc-codebase-design` and `bc-safe-runs` on every implementation packet” matched body/SKILL.md:52 and tests/run-pressure.py:648. Scenario 24 and work-item criterion 5 name design too.
- The generated public-skills.json entry for bc-ready-to-done and its install command both include bc-codebase-design.
