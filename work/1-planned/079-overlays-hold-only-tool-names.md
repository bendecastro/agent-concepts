# Private overlays hold only tool names

Why: overlays are meant to name only the owner's tools. The `bc-pipeline-to-done` overlay states behaviour and overrides a public default, and the `bc-tdd` overlay states prohibitions and timing rules, so the owner's agents follow rules strangers never see. Evidence: the run folder `2026-11-28-private-to-public` (rules, pi-ext and concepts reports).
Stage: next
Blocked by: nothing
Kind: feature
Source: private-to-public audit 2026-11-28 (owner rec)
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-11-28
Ready for agent: yes

## Requirements

- Audit every private overlay (`~/.config/agent-concepts/overlays/*.md`; seven today) line by line. Each line is a tool name or invocation form (stays), a generic rule (moves into the public body in generic form), a personal rule (moves to the owner's private preferences), or obsolete (dropped). Known cases (`concepts.md` "PRIVATE-RIGHT / overlay audit" and item 4 in the run folder `2026-11-28-private-to-public`): the `bc-pipeline-to-done` overlay's builder-effort override of the public default (public default at `concepts/bc-pipeline-to-done/body/SKILL.md` (line 57)) is personal; the `bc-tdd` overlay's "never pass `--basetemp`" and when-to-run-storage-health lines are rules to compare with `bc-safe-runs` before moving.
- Public-body moves are skill text changes and need a pressure test of each changed body. Private edits (overlays, preferences) happen outside the worktree and are done by the parent session; the worker writes the audit table and the public changes only.
- Out of scope: a lint warning for rule language in overlays (planner's call 2026-11-28: overlays are private, so the check would help only the owner; file it as an ideas line if wanted); renaming overlays.

## Steps

- [ ] Audit the overlays. Blocked by: nothing. Stories: the owner sees every overlay line classed. Done when a table (overlay, line, class, destination, reason) is in this item's step notes, with no personal paths or terms (lint passes), covering every line of every overlay. Out of scope: moving anything.
- [ ] Move generic rules into the public bodies. Blocked by: Audit the overlays. Stories: strangers get the rules the owner's agents follow. Done when each line classed generic is in its public body in generic wording (checked against `bc-safe-runs` for duplicates; `rg` finds one home), CONCEPT provenance updated, lint 0 ERROR; if no line is generic, the step notes say so and the step ticks. Out of scope: private files.
- [ ] Pressure-test each changed body. Blocked by: Move generic rules into the public bodies. Stories: same. Done when each body changed in the previous step has a scenario attacking the moved rule run per AGENTS.md § Test: the consuming agent on Terra low (`openai-codex/gpt-6.1-terra:low`; Haiku low when the Codex quota is out, said in the results file), a blind arm on master (concept and skill directories hidden, prompt without the concept's name, transcript searched for reads of the concept path) and an arm on the changed body, 3 runs each, graded on the artifacts; results filed in that concept's `tests/` with the date; changed arm 3/3; status refreshed; skipped with a note when no body changed. Out of scope: deploying.
- [ ] Parent trims the overlays and moves personal rules. Blocked by: Audit the overlays. Stories: overlays hold only tool names. Done when the parent session has moved each personal line to the owner's preferences (or topic file), removed moved and dropped lines from the overlays, and noted each change in this step; every remaining overlay line is a tool name or invocation form. Out of scope: public files.
