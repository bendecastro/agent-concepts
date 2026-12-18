# Drafts and ready work folders

Why: the folder `1-planned/` held both fully planned items and items the dashboard calls "needs plan", so the word "planned" meant two things and readiness was hidden in a `Ready for agent:` line inside each file. The owner chose (2026-12-09) to split it into two folders, so the folder name alone says whether an agent can start.
Done when: the scaffold, `work_index.py`, the skills that move or read items, their tests and docs use `work/1-drafts/` and `work/1-ready/` (keeping `2-active/`, `3-done/`, `4-dropped/` unchanged), readiness comes from the folder instead of a `Ready for agent:` line, a scaffold migration mode moves an old-layout project over in one reviewable commit, every listed project is migrated, and a release carries it.
Stage: now
Blocked by: nothing
Kind: feature
Source: owner request
Planned: owner grill and recon 2026-12-09

## Decisions (owner, 2026-12-09)

- Layout: `0-ideas.md`, `1-drafts/` (decided, not fully planned), `1-ready/` (fully planned, an agent can start), `2-active/`, `3-done/`, `4-dropped/`. Drafts and ready share number 1 because neither has started; closed archives and active keep their names, so items already filed by month do not move and git history needs no translation beyond `1-planned`.
- `Ready for agent:` is retired; the folder carries readiness. Promotion is `git mv` from drafts to ready; sending a ready item back for replanning moves it to drafts. An active item being replanned stays in `2-active/` with its `Replanning:` line. An item with `Waiting on owner:` or `Replanning:` cannot sit in `1-ready/`.
- A ready item that waits on a draft stays in `1-ready/`; it is shown "ready · waits on X" and keeps today's ordering penalty.
- Dashboard labels: groups "Drafts" and "Ready", row labels "draft" and "ready" (separate item in the dashboard repository: `021-drafts-and-ready-folders`).
- Projects with an older `work_index.py` are upgraded to the current scaffold copy while migrating; a project copy with its own extra checks keeps them merged in.
- `cv` is hidden in the dashboard and left on the old layout; run the migration there only if work resumes.
- `Stage:` is unchanged.
- On migration, file any loose archive items in their Git closing month; leave items already filed by month and archived contents unchanged.

Recon: `~/.local/state/bc-swarm/2026-12-09-work-folder-drafts/` (`concepts.md`, `dashboard.md`, `projects.md`).

## Steps

- [x] Dashboard reads both layouts and shows split Drafts/Ready counts, chips and colours (dashboard item `021-drafts-and-ready-folders`); lands before any project migrates.
- [x] Scripts: `work_index.py` (scaffold and project copies), `work_spent.py`, `scaffold.py` layout and starter destination, `scripts/lint.py`, `scripts/stranger_fixture.py`, `bc-wiki-maintain` `wiki_lint.py`; history treats `1-planned` as legacy; unit tests updated and the new cases tested first.
- [x] Scaffold migration mode (`scaffold.py --migrate-work-layout [--apply]`): classifies each `1-planned` item by its `Ready for agent: yes` line, moves whole item folders with `git mv`, removes the retired line from open items, upgrades `work_index.py` to the scaffold copy, rewrites live links (never closed items or evidence), regenerates the index; dry run by default; tested on a fixture with a folder item, `order.md`, a ready item blocked by a draft and a waiting item.
- [x] Finished items left loose in `3-done/` or `4-dropped/` instead of their month folder: `work_index.py --check` reports them, and the migration mode files them into their month (owner, 2026-12-09).
- [x] Skill bodies and docs: `bc-setup-project` (SKILL, starter items, scaffold output, work-data JSON contract, MIGRATIONS successor section), `bc-plan-to-pipeline` (promote by move), `bc-pipeline-to-done` (claims only from `1-ready/`), `bc-file-findings` and the skills that file into it, `bc-code-review` review loops, `bc-triage`, `.bc-agent/AGENTS.md`, `AGENTS.md`, `glossary.md`, `docs/guides/pipeline.md`.
- [x] Pressure tests for the changed rule branches (planner promotes by moving to ready; drain claims only from ready; replan sends a ready item back to drafts; the drain parks a `Waiting on owner` item by moving it to drafts), with and without the change, on the configured pressure-test model. Reading check instead of a pressure test, each a one-sentence fixed action at a named moment: the drain stops on a legacy `1-planned/` project and names the migration; a reconsidered dropped request is filed in drafts (bc-triage); approved ideas are filed in drafts and never promoted (bc-work-sync).
  Notes: Terra low, no tunes. Promote by move: changed 3/3, master 0/3 (`concepts/bc-plan-to-pipeline/tests/pressure-promote-by-move-results-2026-12-09.md`). Claim only from ready: changed 3/3, master 3/3 NO_DEFECT (legacy readiness line did the same job); park to drafts: changed 3/3, master 0/3 (`concepts/bc-pipeline-to-done/tests/pressure-drafts-ready-results-2026-12-09.md`). Replan sends ready to drafts: changed 3/3, master 0/3; active control 3/3 (`concepts/bc-code-review/tests/pressure-replan-ready-to-drafts-results-2026-12-09.md`). Reading checks for the three one-sentence branches: confirmed by the independent re-review 2026-12-09.
- [x] Migrate agent-concepts with the new mode.
- [x] Migrate the owner's other projects listed in the private run notes; the project with its own `work_index.py` checks goes last, after asking its live sessions.
  All migrated except that project, which its own session migrates after merging its local checks into the scaffold copy.
  Notes: The live migration of the project with local checks (identified in the private run notes) is the test of the new `MIGRATIONS.md` guidance. Grade its artifacts: the local policy and historical boundary in the committed config before preview, the staged migration and filled Outcomes, the adapted local tests, and the post-migration check output showing that the opt-in warnings and evidence checks still work.
  Graded 2026-12-09: config committed first (`9f7600341`), migration `24f983338` with nothing left in `1-planned/`; its session reports a clean preview (28 moves, no demotions) and `--check` verdicts matching the old script. 59 of 77 local tests pinned the old script, so they were deleted; MIGRATIONS now says so. The commit sits on that project's branch and lands on its main by fast-forward after its running gate; its session owns that step.
- [x] Full gate, fresh-install test and release.
  Gate: passed 2026-12-09 on tree 0ea26c09 (commit 4edd3bad), 921 passed, 5 skipped; fresh-install test and release still open.
  Gate: pass scripts/gate at 66c90063 2026-12-09 (tree b9e3db5f63a9), 985 passed; CI gate 48418238737 green. Released v0.13.0 (release run 48418965647: install on Ubuntu and macOS, npm `next`, GitHub release); stranger end-to-end passed on `next` (`docs/research/2026-12-09-stranger-end-to-end-0.13.0.md`); promoted to `latest` (run 48427373727).

## Outcome

The work folders now say readiness by name: `work/1-drafts/` holds decided items not yet fully planned and `work/1-ready/` holds items an agent can start; the `Ready for agent:` line is gone. The scaffold, `work_index.py`, the planning, build, review, triage and sync skills, the docs and the dashboard use the new folders, and `scaffold.py --migrate-work-layout` moves an old project over in one reviewable commit, filing loose closed items into their month folders. Projects with custom work-index checks keep them through the opt-in `.bc-agent/work-index.toml`. Every listed project is migrated (the last one's commit lands after its own gate), and 0.13.0 ships the change on npm `latest` after a passing stranger test, the first stranger use of the new folders.
