# Reading check: planner list as one tracked copy (item 300, 2026-12-18)

Change: the planner's planning-file list moved out of the `## Jobs` planner bullet into its own paragraph in `SKILL.md`, and `agents/bc-drain-planner.md` carries the same paragraph under `<!-- copy-of: bc-ready-to-done#jobs -->`. The bullet, the role's "Edit only …" sentence and the replanning section's "Separate planning child" bullet now refer to the planning files without listing them.

- Skill: the paragraph sits right after the four job bullets and starts "The planner's planning files are …", so it reads as part of § Jobs. The planner bullet still says it writes only the planning files and never edits code or tests, self-approves, builds or commits.
- Role: "Edit only the supplied work item's planning files, listed below" leads into the copied paragraph; the role keeps its own prohibitions (untick landed steps, `decides: owner`, claims, never stage or push).
- Replanning section: points at [Jobs](../body/SKILL.md#jobs) and keeps "ends at handoff without editing code/tests, committing to the target branch, self-approving, or building".
- `rg -n 'Replan notes' concepts/bc-ready-to-done/body`: the five-entry list appears only at SKILL.md:50 and bc-drain-planner.md:20; other hits are unrelated uses of the heading.
- Drift check: appending " and notes" to the role's copy made `python3 scripts/lint.py` report `copy-of mismatch: concepts/bc-ready-to-done/body/agents/bc-drain-planner.md:19 and concepts/bc-ready-to-done/body/SKILL.md:43#jobs`; restored, lint reports 0 ERROR.

Verdict: meaning unchanged; no pressure test needed (marker and wording move only).
