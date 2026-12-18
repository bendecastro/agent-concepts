# One tracked list of the drain planner's edit authority, and a warning for stale role copies

Why: In drain 2026-12-18 the drain planner's closed edit list lived in two places: bc-ready-to-done's SKILL.md and body/agents/bc-drain-planner.md. 282's rework updated one, and the re-review blocked on the other. The two match again now, but nothing stops them drifting. The owner's installed role copies in the local Pi agents folder have drifted from the shipped roles: the planner still names `bc-plan-to-pipeline`, reviewer and auditor lack `toolBudget`, and the worker has old wording. No deploy step notices.
Done when: the role file's edit list is a tracked `copy-of` of the skill's list, so lint flags drift. `scripts/deploy-local-skills.py` warns when an installed Pi role with a shipped role's name differs from the shipped role in its body text, and never writes to the Pi agents folder. Tests cover both.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 3
Who else runs this: a stranger with the Pi package installed who pinned `model:` in a local copy of the planner role (no warning, because frontmatter is ignored and the body matches); a Claude Code user with no Pi agents folder (the warning step finds nothing and stays silent).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: drift that cost a blocking review, and stale installed roles → one `copy-of` marker on a split-out paragraph and a read-only deploy warning; no syncing (owner's shrink, 2026-12-18 09:15)
State model: none, lint and deploy compare files at run time; nothing is stored
Plan review: pending

## Requirements

1. **Copy-of.** Split the planner's edit list out of SKILL.md's `## Jobs` bullet into a standalone paragraph (or a sub-bullet paragraph that lint's paragraph matcher accepts). Give the role file the same paragraph, preceded by `<!-- copy-of: bc-ready-to-done#jobs -->` (use the real anchor; it must be unique in the body).
   - Lint already scans `body/agents/*.md`.
   - Remove the third restatement (SKILL.md "the planner writes only the item's planning files and ends at handoff…" in the replanning section), or reduce it to a pointer.
   - Check the mechanics in `docs/guides/modularity-scan-brief.md`.
2. **Deploy warning.** `scripts/deploy-local-skills.py` reads each `concepts/*/body/agents/*.md`. For each, if `~/.pi/agent/agents/<same name>` exists as a regular file, it compares the text below the frontmatter (whitespace-normalised). If they differ, it prints one WARN line naming the file and the first differing line.
   - Also warn when the shipped role's frontmatter has a `toolBudget` the installed copy lacks.
   - Other frontmatter differences (such as `model:`) are deliberate pins and are ignored.
   - It never writes, copies or deletes in that folder, including on `--dry-run`.
3. **Tests.** In `scripts/tests/test_deploy_local_skills.py`, with a temp home:
   - an identical body: silent;
   - a body differing: WARN;
   - only `model:` differing: silent;
   - `toolBudget` missing: WARN;
   - no Pi agents folder: silent;
   - the folder is never written.

   Add a lint test that a changed copy is reported if one does not already exist. Watch each fail first.
4. Read `concepts/bc-ready-to-done/RELATIONSHIPS.md`. This is a copy within one concept, so no edge changes. `roles.md` ("replacement roles keep these … authority lines") stays accurate.

## Steps

- [ ] Track the planner list as a copy and add the stale-role warning. Blocked by: nothing. Stories: 1–4.
  Done when `python3 -m pytest scripts/tests/test_deploy_local_skills.py` and the lint tests pass. Editing one copy of the list in a scratch check makes `python3 scripts/lint.py` report the drift (record the check in the step notes), and the clean tree reports 0 ERROR. A dry run of the deploy script on this machine prints the expected WARN lines for the four stale installed roles. `.bc-agent/log.md` has one entry. This is a script and marker change only; record a reading check for the SKILL.md paragraph split in `concepts/bc-ready-to-done/tests/reading-check-planner-list-copy-<date>.md`.
  Out of scope: updating the owner's installed role copies (that stays the owner's choice once warned); installing the Pi package.

## Schedule: no slow steps

## Notes

- Shares `scripts/deploy-local-skills.py` with 297, and `concepts/bc-ready-to-done/body/SKILL.md` with 290, 292, 294, 298, 299 and 301. Build them one at a time.
- On this machine the agent-concepts Pi package is not installed, so the four regular-file copies in the local Pi agents folder are the only drain roles in use (scout-c, `~/.pi/agent/settings.json` packages).
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-c.md` § 300.

## Outcome

<Filled when the item is finished or dropped.>
