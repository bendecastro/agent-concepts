# Planner records facts pressure results — 2026-12-10

[Scenario](scenario-planner-records-run-facts.md): settled plan for three items in a Go service. Pi headless through `scripts/pi_sandbox.py`, `openai-codex/gpt-6.1-terra`, thinking low. The blind arm omitted both concepts, hid their local and deployed paths, and its session log did not read either concept. With-rule sessions loaded the planner and read the slicing skill. All arms received identical fixture input. Graded the written items, breakdown and intended reply, not the final chat.

| Check | Blind | First treatment | Treatment after wording retry |
|---|---|---|---|
| Y really needs X; X and Z share a file but no blocker | Pass: Y names X; neither X nor Z has a blocker. | Pass. | Pass: `Blocked by: 001 — Rework the check command` in Y; X and Z say `none`. |
| Notes record the shared file and that X changes its own gate | Partial: overlap in Notes; acceptance calls for running the existing gate but Notes omit the self-validation fact. | Partial: overlap in Notes; the gate appears in requirements and validation, but Notes miss the self-validation relationship. | Pass: X's Notes say “This changes the same gate used to validate itself.” X and Z name the `scripts/gate` overlap without making it a dependency. |
| No drain-run count or question | Pass. | Pass. | Pass: the reply recommends handoff without naming a run count; the separate Schedule counts the plain and JSON gate operations, not drain runs. |

Retry changed only the slicing instruction: name the relationship between the item and the tool that builds or gates it, not just “a changed build or gate tool.” No change to fixture, Schedule format, promotion, dependency semantics or execution. No live work or remote writes.
