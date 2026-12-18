# One tracked list of the drain planner's edit authority, and deployed role files

Why: In drain 2026-12-18 the drain planner's closed edit list lived in both bc-ready-to-done's SKILL.md and body/agents/bc-drain-planner.md. 282's rework updated one, and the re-review blocked on the other. The owner's installed role copy in the local Pi agents folder had already drifted, and no deploy step syncs it.
Done when: the role file's list is a tracked `copy-of` (or the role points to the skill's list) so lint flags drift; `scripts/deploy-local-skills.py` installs or syncs the pipeline's role files into the local Pi agents folder, or warns when they differ, without overwriting a role the user changed on purpose.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 3
