# Shelve drafts outside routine planning

Why: The owner wants to keep decided work without having to exclude it by name each time an agent plans all drafts.
Done when: Fresh and upgraded projects can shelve and restore drafts safely, routine planning excludes them, dependency splits preserve scope, and the dashboard adoption contract is verified against representative data.
Stage: next
Blocked by: nothing
Kind: feature
Source: bc-grilling (owner interview, 2026-12-16)
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Plan review: independent reviewer approved bounded replans 1 and 2; state-model step approved (2026-12-16).
Changes UI: Downstream dashboard only: separate read-only Shelved count and list between Ideas and Drafts; no shelving controls.
Who else runs this: A network service keeps a deferred protocol change out of planning; a documentation project can plan independent chapters while an appendix stays shelved.
Planned by: pi · openai-codex/gpt-6.3-astra
Rounds: 4 blocking reviews, 2 replans
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Steps

- [x] **Review the state model** (stories 1–5). Blocked by: nothing. A fresh independent reviewer checks requirements.md for missing states, orderings, ownership conflicts and mixed reader versions. Done when the reviewer approves the table and any corrections. Out of scope: implementation or treating plan review as this check.
  Review: changes requested by bc-drain-reviewer 2026-12-16
  Review: changes requested by bc-drain-reviewer 2026-12-16
  Review: approved by bc-drain-reviewer 2026-12-16
  Gate: pass no code gate needed at fa63414c 2026-12-16
- [x] **Index a shelf without queuing it** (stories 1, 4, 5). Blocked by: Review the state model. Start with a file and directory fixture through the shared setup scaffold and work index. Add the role, folder, migration guidance, work-data contract and local generated copies by the supported update path. Check number allocation, link validation, lint, merge and order handling, including --place and --check. Done when legacy, absent and empty shelf fixtures without shelf history retain baseline generated README and --json output for identical inputs (normalize clock and checkout metadata), and new and upgraded populated fixtures expose a separate shelved JSON category and Markdown listing, count each identity once, accept shelved blockers without satisfying them, preserve unknown/cycle errors and unrelated order, and repeat setup without reclassification.
  Verify `state: shelved` and null rank with and without each hold and blocker, including combinations. Commit file and folder round trips in fixtures: one original creation, prior ticks retained, `moved` draft → shelved → draft, restored state from retained headers and blockers, no current shelf listing after last restore. Assert v3 while populated in both JSON modes and after restore with shelf history; restored `--no-history` has empty histories and the baseline layout version. Out of scope: live project migration or selecting work.
  Review: approved by bc-drain-reviewer (spec) 2026-12-16
  Review: approved by bc-drain-reviewer (standards) 2026-12-16
  Gate: pass driver pre-review gate (606 matched tests, lint, index check) at 51ffa877 2026-12-16
- [x] **Move drafts only on owner instruction** (stories 1, 2, 5). Blocked by: Review the state model; Index a shelf without queuing it. Update generated work rules, planning, sync and drain entry points and their contract edges. Done when paired blind baseline and instructed pressure scenarios verify single and bulk moves, discussion versus named planning, plain restore, normal review before promotion, no implicit moves on empty queues, waits or replans, and refusal of non-drafts. Exercise away fixtures with no build wait. Before each move require `grep -qF '1-shelved' .bc-agent/scripts/work_index.py` as in `MIGRATIONS.md`; prove no writes with an old script even with a valid record.
  For shelving, prove no writes with no committed record (even if present locally), each required field missing or empty, or v2 verified against post-move v3; accept complete committed v3 records for tested readers or an inventory finding none, even on first use from v1/v2 without deployment access. Race a shelve against a retained claim, planning worktree without a holder line, and holder line alone. Require refusal until verified release; test the reverse order at both replan and resume promotion so neither promotes a now-shelved item. Verify real paths, content, links and index, not claims. Out of scope: bypassing holds or adding a command dependency.
  Review: approved by bc-drain-reviewer (spec) 2026-12-16
  Review: changes requested by bc-drain-reviewer (standards) 2026-12-16
  Review: approved by bc-drain-reviewer (re-review) 2026-12-16
  Gate: pass driver pre-review gate (rule tests, lint, index check; Terra-low paired pressure runs) at 91598e52 2026-12-16
- [x] **Split a dependent draft without touching its prerequisite** (story 3). Blocked by: Review the state model; Move drafts only on owner instruction. Cover planner and slicer handoff. Done when paired pressure runs demonstrate a useful independent slice taking the ordinary planning path, the original retaining only blocked scope, no split for inseparable work, and idempotent retry; test stale blockers and a ready dependent staying blocked in a dry drain. Out of scope: splitting the shelved item or starting builds.
  Review: approved by bc-drain-reviewer (standards) 2026-12-16
  Review: changes requested by bc-drain-reviewer (spec) 2026-12-16
  Review: approved by bc-drain-reviewer (re-review) 2026-12-16
  Gate: pass driver pre-review gate (lint, index check; Terra-low paired pressure runs 6/6 vs 2/6, evidence retained) at 805a750e 2026-12-16
- [x] **Verify the dashboard handoff and rollout** (stories 4, 5). Blocked by: Review the state model; Split a dependent draft without touching its prerequisite. Supply old and mixed JSON fixtures, explicit presentation order and a downstream acceptance checklist. Done when fixture checks distinguish one idea, one shelf and one draft, exclude the shelf from draft totals and ordering actions, and the checklist walks the maintainer through recording verified reader versions and evidence before activation. Dry-run first use and rollback on fixtures: reject old or unknown readers before moving, accept verified readers, and keep v3 support after the last authorized restore even when only history mentions the shelf. Record separate downstream verification still owed. Refresh affected relationships, concept test records, glossary, catalog and guides; run lint and normal gates before deployment. Out of scope: editing external repositories, moving owner drafts or claiming live dashboard adoption.
  Review: approved by bc-drain-reviewer (spec) 2026-12-16
  Review: approved by bc-drain-reviewer (standards) 2026-12-16
  Gate: pass driver pre-review gate (lint, index check, test_dashboard_shelf.py 4 passed) at 48409bec 2026-12-16
  Gate: pass scripts/gate (1161 passed, 14 skipped) at 9778a6f3 2026-12-16

## Notes

See requirements.md for the owner decisions and agent choices. This changes the planner and drain that execute it: use the starting contract for this run, not partially updated instructions. Shared setup and selection rules overlap; land in order. Check setup work-index dependency, tier and JSON tests, setup-rule and merge-driver tests. Map each changed behavioral branch to pressure evidence before deployment, including setup and sync, with a different project type for each applicable skill.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review (1–3 min each) | 2 minimum | State model before build; integrated change after | All affected contracts together at final review | Prepare fixture inventory; then inspect rollout evidence |
| Pressure tests (under 3 min 23 s for five dry runs) | 2 arms per scenario | Blind baseline and instructed replay | Group compatible home and away scenarios by changed skill | Check untouched fixtures and catalog links |
| Local full gate (about 7 min) | 1 | Integrated tree after fast checks | All slices | Prepare downstream handoff |
| Fresh install (unknown), CI (2 min 31 s), release workflow (1 min 52 s), stranger soak (about 38 min) | 1 each when releasing | Repository release checks in required order | One eligible release batch | Review compatibility notes |

## Replan notes

- 2026-12-16 drain-2026-12-16-ac, dispatch plan-280-r1, input revision HEAD at dispatch: replan the state model for findings in run children/review-280-s1.md (Important: shelved `state` value and precedence; history events across shelve/restore/rollback; reader-compatibility signal and who sets it. Minor: define 'unclaimed' for drafts). Original approved boundary: requirements.md as of 5bfc9bb4.
  Revision plan-280-r1 at 45833d3d: specified shelf precedence, payload versioning, rename history and rollback, project reader evidence and claim conflicts. Added round-trip and refusal checks to distinguish empty snapshots from restored history and missing holders from released claims. Prior Plan review: independent reviewer requested no-shelf compatibility checks; independent re-reviewer approved handoff after fixes (2026-12-16). The state-model review remains open. Adjacent only: ready dependents stay blocked under existing rules; ordering-error documentation versus exception handling is outside this revision.
- 2026-12-16 drain-2026-12-16-ac, dispatch plan-280-r2: replan for children/review-280-s1-r2.md finding A (define stale from the record's own committed fields; maintainer updates the record when a reader changes); adjacent B (script capability check) and C (session-listing fallback) optional.
  Revision plan-280-r2 at ff098b9d: replan 1 passed plan review but state-model re-review found the moving agent could not detect external reader changes. Agent decision: the maintainer invalidates and renews verification; the model and step 3 compare committed fields against post-move v3, so a valid first move from v2 passes but a v2 record fails without deployment access. Added a local script check and the clean Git fallback for unavailable session lists. Owner decisions unchanged.

## Outcome

Drafts can be shelved and restored only on owner instruction, in `work/1-shelved/` with `state: shelved`, `rank: null`, and `format_version: 3` only when shelf data exists. Landed: state model (fa63414c, 521cb015), index support (91598e52), owner-only shelving rules across setup, planning, drain and sync (805a750e), splitting a draft blocked by shelved work (48409bec; Terra low 6/6 vs 2/6 blind, evidence kept in the run folder), dashboard handoff fixtures and checklist (951c0727). Shelving stays blocked in each project until `.bc-agent/shelf-readers.md` records verified readers; the dashboard reader change is separate work in the dashboard project. Minor follow-ups: the glossary still marks shelved item as (proposed) (owner-owned file); the dashboard fixtures are frozen snapshots not regenerated from `work_index.py`.

Spent: 4h 48m active, 63.8M tokens, $43.72 (estimated; pi 38 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
