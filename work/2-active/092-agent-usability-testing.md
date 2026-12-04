# A concept for agent-assisted usability testing (friction passes)

Why: agents that build a product rarely use it the way its owner does, so day-to-day friction (wrong-looking labels, extra steps, actions that fail on some rows, undo that names nothing) reaches the owner first. Research (2024–2026) shows agents driving the real interface with goals, a friction log and a separate replay pass can find a useful share of that friction, though with many false alarms unless findings are replayed.
Done when: a public concept `bc-usability-testing` exists (CONCEPT.md, body/SKILL.md, tests/) that runs persona agents against the real interface in a throwaway profile, logs friction with evidence, replays every finding in a clean run, ranks findings (blocking, major, minor, polish) and labels them bug, quality of life or feature; it has had one blind run on a real product scored against the owner's own friction list, been revised from that score, and records which models fit the tester and replayer roles from a small calibration run.
Stage: now
Kind: concept
Blocked by: nothing
Source: bc-grilling session on the owner's friction list for one of their apps, 2026-12-03 (the owner's pick: draft, run blind, score, revise, rerun after fixes)

## Steps

- [x] Draft the concept (CONCEPT.md, body/SKILL.md, body reference files, tests/ scenarios); not deployed
- [x] Calibration run: same two personas on Sonnet medium, Haiku high and Terra high against one build; score found, false alarms, cost and time per model
  Result (2026-12-04): testers Sonnet medium (13 findings, 11 replayed, 4-5 owner-list hits, inside budget); Haiku high cheapest but hit the step limit with more misreadings; Terra high too quiet (7 findings). Replayer on another vendor; a Terra replayer called lab-caused placeholders 'reproduced', so the skill must say any lab or fixture cause is a tool artefact. Lab gaps found: no reading progress in the fixture, offline media placeholders.
- [x] Blind run on the owner's app before its fixes land; score against the owner's list
  Result (2026-12-04): 5 personas, 39 findings; replay: 25 reproduced, 9 not fully replayed, 4 false alarms (1 not reproduced, 1 misreading, 2 tool artefacts). Owner list: 12 of 14 found, 7 confirmed by replay; missed: provider icons (no task made the tester look) and browser-level keys (lab cannot press them). About 15 confirmed findings the owner had not listed, incl. a silent data loss on upgrade. Lessons: one replayer per persona with exact logged steps; keep the tool-artefact rule; give visual items a looking task; browser-level keys need a manual check; run the lab locally.
- [x] Revise the concept from the score; pressure test; deploy
  Result (2026-12-04): dry-run pressure test on Terra low, 6 scenarios without and with the skill; with the skill all pass, without it B, E and Control fail (results in the concept's tests/results-2026-12-04.md); no body change needed; deployed.
- [ ] Rerun on the owner's app after its fixes land

## Outcome

