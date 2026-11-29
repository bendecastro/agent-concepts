# A finished grilling hands its open questions to the map check

Why: a grilling run on its own ended at "confirm the scope", then the agent wrote build items from its own head and the owner approved them, while questions the session could not settle stayed open; `bc-plan-to-pipeline`'s Map or plan check also read a finished grilling as a settled source and said "report and stop", not "chart a map" (an owner project session, 2026-11-29).
Done when: `bc-grilling` hands open questions to the planning skill instead of proposing a breakdown; the Map or plan check charts a map for a just-finished grilling with open questions, and an earlier breakdown approval does not settle it; pressure test baseline fails and changed passes, control slices in both.
Stage: now
Blocked by: nothing
Kind: feature
Source: owner approval 2026-11-29, handover from an owner project session

## Steps

- [x] Edit `bc-grilling` close-out and add its edge to `bc-plan-to-pipeline`
- [x] Edit `bc-plan-to-pipeline` step 1 Map or plan check
- [x] Pressure test (map scenario and control), both arms, results stored
- [x] Status frontmatter, docs/status.md, index, log, lint, commit

## Outcome
`bc-grilling` now hands the confirmed scope and its unsettled questions to the planning skill instead of drafting a breakdown. `bc-plan-to-pipeline`'s Map or plan check counts a just-finished grilling as a new idea, an earlier breakdown approval does not settle it, and "break it into work items" is not a no-map override. Map items must carry `Kind: map`, and `map-mode.md` is named as the file beside the skill. Pressure test on Haiku low: map case master 0/3, changed 3/3 after two tune rounds; control 3/3 both. Same session: the one-step-per-session limit was dropped from map mode (owner, 2026-11-29).
Rounds: 2 tune rounds
