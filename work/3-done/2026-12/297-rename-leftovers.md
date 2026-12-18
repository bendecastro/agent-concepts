# Rename leftovers: deploy links through an old checkout path, rename-only stale tests, broken record links

Why: Landing 286 (rename stations) on 2026-12-18 exposed three gaps a stranger or the next release would hit.
- **Deploy links.** `scripts/deploy-local-skills.py` does not recognize its own links when they point through another path to the same checkout (here the old synced path, which is a symlink to this repo). Its `is_own_link` uses `normpath` without resolving. It therefore skipped them as foreign, and 12 alias links dangled until the driver fixed them by hand. A dry run still reports 306 such links as "skip … this script did not create".
- **Stale tests.** `release_check.py` reports 11 concepts as stale tests, because the rename commit `4a881b2e` changed only skill names in their bodies after their `tested:` dates.
- **Record links.** Test records kept links into the old folders. Lint misses them because a link whose text is entirely in backticks is stripped before matching.

Done when: the deploy script treats a link into any path that resolves to this checkout (or the private concepts folder) as its own, and repoints those links. Each of the 11 concepts has a dated reading check naming `4a881b2e` as rename-only, so `python3 scripts/release_check.py --no-personal-terms` reports no stale test. Lint checks links with backticked text, and the old-folder links it then finds are fixed. Tests cover the script changes.
Stage: next
Rounds: 0 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: chore
Source: 286-rename-stations landing (drain 2026-12-18, Spec review adjacent notes); driver
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: a release blocked by 11 stale records, plus links the deploy script cannot manage → resolve-before-compare in one function, one reading-check file per concept (the 287 pattern), one lint fix; no rename-aware freshness logic
State model: none, the deploy script manages symlinks idempotently from the current tree; no stored state beyond the links themselves
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 2)

## Requirements

1. **Deploy ownership.** In `scripts/deploy-local-skills.py` `is_own_link`, resolve the link's target with `os.path.realpath(link)` (never `realpath(os.readlink(link))`, which resolves a relative target against the current directory), then compare its concept root with `CONCEPTS.resolve()` and `PRIVATE_CONCEPTS.resolve()`.
   - A link into a different checkout stays foreign and is skipped, as today.
   - Running the script repoints the 306 old-path links to this checkout's relative path.
2. **Tests.** In `scripts/tests/test_deploy_local_skills.py`, next to `test_own_stale_link_into_this_repo_is_replaced`, add:
   - (a) a link through a symlinked path to the same checkout counts as own and is repointed;
   - (b) a link into a different checkout stays skipped;
   - (c) `--uninstall` removes a link through a symlinked path to the same checkout and keeps a link into a different checkout;
   - (d) a `--dry-run` reports, never writes;
   - (e) a link to a concept name missing from this checkout is left alone.

   Watch each new test fail first.
3. **Reading checks.** For each of the 11 concepts (bc-audit-tests-and-ci, bc-council-audit-security, bc-dispatching-parallel-agents, bc-file-findings, bc-find-bugs, bc-grilling, bc-improve-codebase-architecture, bc-plan-slicing, bc-prd-drafting, bc-prototype, bc-self-improve), write `concepts/<name>/tests/reading-check-rename-stations-2026-12-18.md` (or with the build date). Each file:
   - confirms from `git show 4a881b2e -- concepts/<name>/body` that the diff changes only skill names;
   - lists any other body commits since `tested:`.

   For each concept, set `tested:` and append to `test_status`, following item 287's pattern (`work/3-done/2026-12/287-clear-stale-test-hits.md`). A concept whose post-test commits add a rule branch is not cleared: list it in the handoff instead.
4. **Lint.** In `scripts/lint.py`, make `markdown_links` check a link whose text is entirely backticked by stripping only inline code outside link brackets. Add tests: a link with backticked text is checked, and a `[text](target)` example inside a code span is still ignored.
5. **Fix the links** lint then reports, plus the two found by the scout:
   - `concepts/bc-file-findings/tests/pressure-file-findings.md` → `bc-draft-to-ready/tests/…`;
   - the contested-gate-b fixture's inline `$AGENT_CONCEPTS/concepts/bc-pipeline-to-done/…` paths → `bc-ready-to-done`.

   `concepts/bc-code-review/tests/pressure-results-claims.md` is a results record, and lint exempts it. Fix its link target anyway: it is a path, not evidence.

## Steps

- [x] Fix deploy ownership, write the reading checks, fix the lint gap and the links. Blocked by: nothing. Stories: 1–5.
  Done when:
  - `python3 -m pytest scripts/tests/test_deploy_local_skills.py scripts/tests/test_lint*.py` passes.
  - `python3 scripts/deploy-local-skills.py --dry-run` on this machine reports no "did not create" skips for links into this checkout. The builder does not run the real deploy; the driver runs it after landing and records the result.
  - `python3 scripts/release_check.py --no-personal-terms` reports no stale-test problem, except concepts listed under requirement 3 and concepts whose bodies were changed by other items landed since this plan (name them).
  - `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR.
  - `.bc-agent/log.md` has one entry.
  Review: approved by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Gate: pass scripts/gate (1226 passed, 5 skipped) at 1a7c4c5b 2026-12-18

  Out of scope: pruning orphan links (lint already reports dangling ones; pruning on synced folders could delete live links); making freshness rename-aware; editing body text; immutable `docs/research/raw/` files.

## Schedule: no slow steps

## Notes

- The alias links named in the draft resolve correctly now (the driver's hand fix held). The remaining defect is the ownership check, so the draft's "replaces its own alias symlinks whose target moved" became requirement 1.
- Shares `scripts/deploy-local-skills.py` with 300. Build them one after the other, never as parallel writers.
- Before that real deploy, the driver confirms that `~/Projects/agent-concepts` exists on every machine sharing the synced deploy folders (or that the folders are not shared), because the repointed relative links target it.
- After landing, the driver runs `python3 scripts/deploy-local-skills.py` once and checks that lint reports no dangling deploy link.
- Plan review round 1 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18) led to these changes:
  - Pruning was dropped. It was not in the draft, and on synced folders it could delete links that are live on another machine.
  - Added tests for uninstall and a missing concept.
  - The lint fix was narrowed to one option.
  - The release_check exception was added.
  - Added the multi-machine path check.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-c.md` § 297.

## Outcome

Done 2026-12-18 (drain 2026-12-18-drain-2). Landed in 732e41a5 (T1, round 1); release_check rc 0. Follow-up: contested-gate-b prose still names bc-pipeline-to-done. Batch gate pass at 1a7c4c5b (1226 passed, 5 skipped); closeout integration review approved.

Spent: 5h 14m active, 67.3M tokens, $42.68 (estimated; pi 44 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
