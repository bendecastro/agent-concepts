# Usability lab: assert seeded states, place them where the persona looks, name each tester's tasks

Why: The rerun in 092-agent-usability-testing lost runs to lab faults: reading progress seeded in an old format, no part-read item where the reader looks, a tester that read its workflow label as its task number; browser permission prompts and browser-wide keys were out of the lab's reach.
Done when: `bc-usability-testing` (lab.md and SKILL.md) says the smoke check asserts each seeded state is visible in the app, the fixture places each state where each persona looks, briefs list the tester's task numbers apart from run labels, browser prompts and global keys go to a manual check, and step 5 outputs a self-contained dark-theme HTML report (`report.html`) embedding/linking screenshots alongside the Markdown report (owner request 2026-12-07); a pressure test shows the change and the updated skill is deployed.
Stage: next
Kind: concept
Blocked by: nothing
Source: self-improve, the owner's reflection on a long app-QA session (2026-12-05), proposal 10
Planned: bc-plan-to-pipeline 2026-12-05
Ready for agent: yes
Dependencies: none new

## Requirements

1. As a tester, I want my fixture to contain every promised state where my persona naturally looks. Before dispatch, the lab smoke check must assert each seeded state through the running app at its intended surface, not merely check that fixture records exist. A bad seed or misplaced state fails preflight; a product gap is recorded as such rather than hidden by the fixture.
2. As a tester, I want the brief to enumerate my assigned task numbers separately from the workflow or run label, so I run every assigned task without seeing another persona's findings or being told what I should find.
3. As a sorter, I want browser permission prompts and browser-wide keys the lab cannot exercise on the manual checklist, not counted as passed or included as automated tester tasks.
4. As the owner (amended 2026-12-07), I want `bc-usability-testing` to generate a self-contained dark-theme HTML report (`report.html`, no emoji) embedding or linking tester and replayer screenshots with severity, confidence, label, replay verdict, unconfirmed/dropped sections, and the manual checklist — saved in `<research>/<YYYY-MM-DD>-usability-review/report.html` when the project has a "Where things go" table (or in the run folder otherwise), with relative screenshot copies beside it so the report opens cleanly without broken paths.

Planning question (no one available): What should the pressure test observe? Took the recommended option: grade a dry-run lab plan, briefs and manual checklist against synthetic faults, extending the existing scenario suite from 092 rather than rerunning a private app.

## Steps

- [x] Verify persona fixture states before dispatch. Blocked by: nothing. Story: 1. Done when `lab.md` specifies persona-to-surface placement and a smoke assertion in the app for every seeded state, and `SKILL.md` makes that preflight a condition of sending testers. Demonstrate the rule in the worked scenario with both an old-format seed and a valid state absent from the persona's surface. Preserve existing startup, cleanup and upgrade checks and the lab-cause replay distinction. Out of scope: project-specific seed scripts, product changes or assertions over unseeded states.
- [x] Make task assignments, manual coverage, and HTML report explicit. Blocked by: nothing. Stories: 2–4. Done when `SKILL.md` explicitly enumerates each tester's assigned task numbers independently of run labels, routes inaccessible browser prompts and global keys into the existing manual list, and specifies the self-contained dark-theme HTML report (`report.html`) with screenshots, severity/confidence/label badges, replay verdicts, unconfirmed/dropped sections, and manual checklist. Preserve the tester/replayer separation and existing design, durability, safe-run and filing contracts. Out of scope: automation of browser chrome or changing filing policy.
- [x] Pressure-test the updated skill. Blocked by: Verify persona fixture states before dispatch; Make task assignments, manual coverage, and HTML report explicit. Stories: 1–4. Done when the configured-model blind comparison records baseline and changed dry runs in the concept's `tests/`, with inspectable assertions for app-visible state and placement, a misleading run label with multiple assigned task numbers, manual checks for prompts and global keys, and the HTML report output. Include a reachable app action that stays in the tester brief; update test status only from evidence. Out of scope: live testers on a private app or changes to calibration.
- [x] Deploy the verified lab guidance. Blocked by: Pressure-test the updated skill. Stories: 1–4. Done when the documented skill deployment exposes the verified `SKILL.md` and `lab.md`, and deployment records and generated status agree. Out of scope: deploy before the pressure test passes or change other deployed skills.

## Outcome

Completed 2026-12-07:
- Updated `concepts/bc-usability-testing/body/lab.md` and `concepts/bc-usability-testing/body/SKILL.md` to require persona-to-surface fixture placement, mandatory preflight smoke assertions through the running app before dispatch (recording product gaps instead of hiding them in the fixture), explicit assigned task numbers separate from run labels, manual-checklist routing for browser permission prompts and browser-wide shortcuts while keeping reachable in-app actions in tester briefs, and a self-contained dark-theme `report.html` (no emoji) with relative `screenshots/` copies alongside `report.md`.
- Ran blind-vs-with-skill dry-run pressure tests for Scenarios F, G, and H on `openai-codex/gpt-6.1-terra` (thinking low) across isolated fixtures (`concepts/bc-usability-testing/tests/results-2026-12-07.md`): WITH passed 3/3 with 0 blindness leaks and untouched `profiles/real/`; WITHOUT failed G and H and missed the product-gap rule and tester bounds on F.
- Updated `CONCEPT.md`, `index.md`, `.bc-agent/log.md`, regenerated `docs/status.md` and `concepts/public-skills.json`, ran `scripts/deploy-local-skills.py`, and verified the live symlinks in `~/.agents/skills/`, `~/.pi/agent/skills/`, and `~/.claude/skills/` expose the updated `SKILL.md` and `lab.md`.
