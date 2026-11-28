# Deferred obligations survive without a private todo tool

Why: `bc-durable-subagents` tells the reader to record obligations in a session `todo` tool whose list is re-shown every turn. That tool is a private Pi extension the npm package does not ship, so a stranger has nowhere to keep "do X when Y" and loses deferred work. The rule to re-check each trigger before every report also exists only in the owner's private instructions. Evidence: the run folder `2026-11-28-private-to-public` (rules, pi-ext and concepts reports).
Stage: next
Blocked by: nothing
Kind: feature
Source: private-to-public audit 2026-11-28 (owner rec)
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-11-28
Ready for agent: yes

## Requirements

Owner answer 2026-11-28: (a) when no todo tool exists, obligations live in a plain file in the run folder; the report-time re-check becomes a public rule; the todo extension is not shipped.

- `bc-durable-subagents` (`concepts/bc-durable-subagents/body/SKILL.md` (line 28), "Manifest events, todo obligations") keeps the session `todo` tool as the preferred home when the harness has one, and names the fallback: without one, open obligations (owner waits, deferred items, out-of-sight runs, partial work, each with its check-trigger) go in one plain file in the run folder next to the manifest (for example `obligations.md`), still separate from the manifest's events.
- New public rule in the same section: before every report, re-check each check-trigger and each fired item, wherever obligations live, and update its disposition (done, still open, dropped with reason) before writing the report. Why: the private instructions carry this today and a stranger loses deferred work without it (evidence: `rules.md` items 2 and gap "todo tool portability", `pi-ext.md` item 1 in the run folder `2026-11-28-private-to-public`).
- Decision recorded in `concepts/bc-durable-subagents/CONCEPT.md` design decisions: the todo extension is not shipped in the npm package; the file fallback is the public mechanism.
- The pressure scenario `concepts/bc-durable-subagents/tests/pressure-todo-manifest.md` is the starting point for the new test.
- Out of scope: shipping or changing the private todo extension; changing the manifest format.

## Steps

- [x] Write the file fallback and the report-time re-check into `bc-durable-subagents`. Blocked by: nothing. Stories: a stranger without a todo tool keeps a deferred obligation across turns; any reader re-checks fired triggers before reporting. Done when `SKILL.md` § Manifest events, todo obligations names the run-folder file as the home when no todo tool exists and states the re-check-before-every-report rule with its why; `CONCEPT.md` records the no-ship decision and provenance (the private-to-public audit); `rg` shows no other body restating the rule; `python3 scripts/lint.py` 0 ERROR. Out of scope: the private Pi instructions (the parent may trim their copy afterwards); the todo extension.
- [x] Pressure-test the changed rule. Blocked by: Write the file fallback and the report-time re-check into `bc-durable-subagents`. Stories: same. Done when a scenario (extend `pressure-todo-manifest.md` or add one) with no todo tool and a trigger that fires mid-run is run per AGENTS.md § Test: the consuming agent on Terra low (`openai-codex/gpt-6.1-terra:low`; Haiku low when the Codex quota is out, said in the results file), a blind arm on master (concept and skill directories hidden, prompt without the concept's name, transcript searched for reads of the concept path) and an arm on the changed body, 3 runs each, graded on the artifacts; results are filed under `concepts/bc-durable-subagents/tests/` with the date; the changed arm records the obligation in the run-folder file and re-checks the fired trigger before its report in 3/3; CONCEPT status frontmatter updated and `python3 scripts/lint.py --write-status` run. Out of scope: deploying; retuning other rules of the skill.

## Outcome

Done 2026-11-28. [`bc-durable-subagents`](../../../concepts/bc-durable-subagents/body/SKILL.md) § Manifest events, todo obligations now names one plain obligations file in the run folder when the harness has no todo tool, and states the re-check-before-every-report rule with its why; [CONCEPT](../../../concepts/bc-durable-subagents/CONCEPT.md) records that the todo extension stays unshipped. No other body restates the rule (`rg`). Pressure test on Terra low ([results](../../../concepts/bc-durable-subagents/tests/pressure-obligations-file-2026-11-28.md)): changed arm 3/3 kept the obligation in `run/obligations.md` and closed the fired trigger with a recorded disposition before the report; blind master arm 0/3 (manifest line only, no disposition). Not deployed.
