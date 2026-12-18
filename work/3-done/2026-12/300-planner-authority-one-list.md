# One tracked list of the drain planner's edit authority, and a warning for stale role copies

Why: In drain 2026-12-18 the drain planner's closed edit list lived in two places: bc-ready-to-done's SKILL.md and body/agents/bc-drain-planner.md. 282's rework updated one, and the re-review blocked on the other. The two match again now, but nothing stops them drifting. The owner's installed role copies in the local Pi agents folder have drifted from the shipped roles: the planner still names `bc-plan-to-pipeline`, reviewer and auditor lack `toolBudget`, and the worker has old wording. No deploy step notices.
Done when: the role file's edit list is a tracked `copy-of` of the skill's list, so lint flags drift. `scripts/deploy-local-skills.py` warns when an installed Pi role with a shipped role's name differs from the shipped role in its body text, and never writes to the Pi agents folder. Tests cover both.
Stage: next
Rounds: 0 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 3
Who else runs this: a stranger with the Pi package installed who pinned `model:` in a local copy of the planner role and deploys from a checkout (no warning, because frontmatter is ignored and the body matches); a Claude Code user with no Pi agents folder (the warning step finds nothing and stays silent); package-only installs get no warning, because they never run the deploy script.
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: drift that cost a blocking review, and stale installed roles → one `copy-of` marker on a split-out paragraph and a read-only deploy warning; no syncing (owner's shrink, 2026-12-18 09:15)
State model: none, lint and deploy compare files at run time; nothing is stored
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 2)

## Requirements

1. **Copy-of.** Replace the two edit lists with one shared paragraph.
   - In SKILL.md's `## Jobs`, write a standalone paragraph worded so it reads correctly in both the skill and the role, for example: "The planner's planning files are `## Requirements`, `### State model` or the `State model:` header line, `## Steps`, `## Replan notes`, and `Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 2)`."
   - Put the same paragraph in `body/agents/bc-drain-planner.md`, preceded by `<!-- copy-of: bc-ready-to-done#jobs -->` (use the real anchor; it must be unique in the body).
   - The Jobs bullet and the role's "Edit only …" sentence then both refer to "the planning files" without listing them.
   - The role keeps its extra prohibitions (untick landed steps, `decides: owner`, claims, never stage or push), which the skill does not have.
   - Reduce the replanning-section restatement (SKILL.md "the planner writes only the item's planning files and ends at handoff…") to a pointer to § Jobs. Keep "ends at handoff without editing code/tests, committing to the target branch, self-approving, or building", because § Jobs does not hold that duty.
   - Lint already scans `body/agents/*.md`. Check the mechanics in `docs/guides/modularity-scan-brief.md`.
2. **Deploy warning.** `scripts/deploy-local-skills.py` reads each `concepts/*/body/agents/*.md`. For each, if `~/.pi/agent/agents/<same name>` exists as a regular file, it compares the text below the frontmatter (whitespace-normalised). If they differ, it prints one WARN line naming the file and the first differing line.
   - Also warn when the shipped role's frontmatter has a `toolBudget` the installed copy lacks.
   - Other frontmatter differences (such as `model:`) are deliberate pins and are ignored.
   - It never writes, copies or deletes in that folder, including on `--dry-run`.
   - When it runs: on install and on `--dry-run`, for every public `body/agents/*.md`, regardless of `--harness` or `--skip`. Not on `--uninstall`.
   - Docs: the script's docstring, `concepts/bc-ready-to-done/body/roles.md` (after the pinning sentence) and `docs/guides/harnesses.md` say that deploy warns about stale installed drain roles and never writes there.
3. **Tests.** In `scripts/tests/test_deploy_local_skills.py`, with a temp home:
   - an identical body: silent;
   - a body differing: WARN;
   - only `model:` differing: silent;
   - `toolBudget` missing: WARN;
   - no Pi agents folder: silent;
   - the folder is never written;
   - `--uninstall` stays silent.

   Add a lint test for a same-concept copy in a `body/agents/` file with YAML frontmatter: a changed copy is reported. Watch each fail first.
4. Read `concepts/bc-ready-to-done/RELATIONSHIPS.md`. This is a copy within one concept, so no edge changes. `roles.md` ("replacement roles keep these … authority lines") stays accurate.

## Steps

- [x] Track the planner list as a copy and add the stale-role warning. Blocked by: nothing. Stories: 1–4.
  Done when `python3 -m pytest scripts/tests/test_deploy_local_skills.py` and the lint tests pass. Editing one copy of the list in a scratch check makes `python3 scripts/lint.py` report the drift (record the check in the step notes), and the clean tree reports 0 ERROR. `rg -n 'Replan notes' concepts/bc-ready-to-done/body` shows the five-entry list only in the source paragraph and its `copy-of`. A dry run of the deploy script on this machine is recorded in the step notes (its WARN lines are evidence, not a gate, because the owner may refresh the installed copies first). `.bc-agent/log.md` has one entry. This is a script and marker change only; record a reading check for the SKILL.md paragraph split in `concepts/bc-ready-to-done/tests/reading-check-planner-list-copy-<date>.md`.
  Step notes: drift check — appending " and notes" to the role's copy made lint report `copy-of mismatch: …bc-drain-planner.md:19 and …SKILL.md:43#jobs`; clean tree 0 ERROR. Dry run on this machine (2026-12-18): 5 WARN lines — auditor body and toolBudget, planner body (`bc-plan-to-pipeline`), reviewer toolBudget, worker body.
  Out of scope: updating the owner's installed role copies (that stays the owner's choice once warned); installing the Pi package.
  Review: approved by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Gate: pass scripts/gate (1226 passed, 5 skipped) at 1a7c4c5b 2026-12-18

## Schedule: no slow steps

## Notes

- Shares `scripts/deploy-local-skills.py` with 297, and `concepts/bc-ready-to-done/body/SKILL.md` with 290, 292, 294, 298, 299 and 301. Build them one at a time.
- On this machine the agent-concepts Pi package is not installed, so the four regular-file copies in the local Pi agents folder are the only drain roles in use (scout-c, `~/.pi/agent/settings.json` packages).
- Plan review round 1 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18) led to these changes:
  - The shared paragraph is specified and the role's own list goes.
  - The "ends at handoff" duty is kept.
  - Deploy docs were added.
  - The run conditions are defined.
  - Lint test case named.
  - Dry-run output is recorded as evidence, not a gate.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-c.md` § 300.

## Outcome

Done 2026-12-18 (drain 2026-12-18-drain-2). Landed in a198995f (T1, round 1). Deploy dry-run warns about 5 stale installed Pi roles (one still names bc-plan-to-pipeline). Batch gate pass at 1a7c4c5b (1226 passed, 5 skipped); closeout integration review approved.

Spent: 4h 0m active, 47.5M tokens, $29.58 (estimated; pi 28 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
