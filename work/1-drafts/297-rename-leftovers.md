# Rename leftovers: deploy links through an old checkout path, rename-only stale tests, broken record links

Why: Landing 286 (rename stations) on 2026-12-18 exposed three gaps a stranger or the next release would hit.
- **Deploy links.** `scripts/deploy-local-skills.py` does not recognize its own links when they point through another path to the same checkout (here the old synced path, which is a symlink to this repo). Its `is_own_link` uses `normpath` without resolving. It therefore skipped them as foreign, and 12 alias links dangled until the driver fixed them by hand. A dry run still reports 306 such links as "skip … this script did not create".
- **Stale tests.** `release_check.py` reports 11 concepts as stale tests, because the rename commit `4a881b2e` changed only skill names in their bodies after their `tested:` dates.
- **Record links.** Test records kept links into the old folders. Lint misses them because a link whose text is entirely in backticks is stripped before matching.

Done when: the deploy script treats a link into any path that resolves to this checkout (or the private concepts folder) as its own, repoints those links, and prunes its own links whose name is neither a concept nor an alias. Each of the 11 concepts has a dated reading check naming `4a881b2e` as rename-only, so `python3 scripts/release_check.py --no-personal-terms` reports no stale test. Lint checks links with backticked text, and the old-folder links it then finds are fixed. Tests cover the script changes.
Stage: next
Blocked by: nothing
Kind: chore
Source: 286-rename-stations landing (drain 2026-12-18, Spec review adjacent notes); driver
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: a release blocked by 11 stale records, plus links the deploy script cannot manage → resolve-before-compare in one function, a prune of own orphan links, one reading-check file per concept (the 287 pattern), one lint fix; no rename-aware freshness logic
State model: none, the deploy script manages symlinks idempotently from the current tree; no stored state beyond the links themselves
Plan review: pending

## Requirements

1. **Deploy ownership.** In `scripts/deploy-local-skills.py` `is_own_link`, resolve the target's existing part (`os.path.realpath` on the link target), then compare its concept root with `CONCEPTS.resolve()` and `PRIVATE_CONCEPTS.resolve()`.
   - A link into a different checkout stays foreign and is skipped, as today.
   - Running the script repoints the 306 old-path links to this checkout's relative path.
2. **Prune.** An own link whose name is neither a deployable concept nor a `DEPLOY_ALIASES` key is removed, with a printed line naming it. Foreign links are never touched.
3. **Tests.** In `scripts/tests/test_deploy_local_skills.py`, next to `test_own_stale_link_into_this_repo_is_replaced`, add:
   - (a) a link through a symlinked path to the same checkout counts as own and is repointed;
   - (b) a link into a different checkout stays skipped;
   - (c) an own orphan alias is pruned;
   - (d) a `--dry-run` reports, never writes.

   Watch each new test fail first.
4. **Reading checks.** For each of the 11 concepts (bc-audit-tests-and-ci, bc-council-audit-security, bc-dispatching-parallel-agents, bc-file-findings, bc-find-bugs, bc-grilling, bc-improve-codebase-architecture, bc-plan-slicing, bc-prd-drafting, bc-prototype, bc-self-improve), write `concepts/<name>/tests/reading-check-rename-stations-2026-12-18.md` (or with the build date). Each file:
   - confirms from `git show 4a881b2e -- concepts/<name>/body` that the diff changes only skill names;
   - lists any other body commits since `tested:`.

   For each concept, set `tested:` and append to `test_status`, following item 287's pattern (`work/3-done/2026-12/287-clear-stale-test-hits.md`). A concept whose post-test commits add a rule branch is not cleared: list it in the handoff instead.
5. **Lint.** In `scripts/lint.py`, make `markdown_links` check a link whose text is entirely backticked (match links before stripping inline code, or strip only code outside link brackets). Add a test.
6. **Fix the links** lint then reports, plus the two found by the scout:
   - `concepts/bc-file-findings/tests/pressure-file-findings.md` → `bc-draft-to-ready/tests/…`;
   - the contested-gate-b fixture's inline `$AGENT_CONCEPTS/concepts/bc-pipeline-to-done/…` paths → `bc-ready-to-done`.

   `concepts/bc-code-review/tests/pressure-results-claims.md` is a results record, and lint exempts it. Fix its link target anyway: it is a path, not evidence.

## Steps

- [ ] Fix deploy ownership and pruning, write the reading checks, fix the lint gap and the links. Blocked by: nothing. Stories: 1–6.
  Done when:
  - `python3 -m pytest scripts/tests/test_deploy_local_skills.py scripts/tests/test_lint*.py` passes.
  - `python3 scripts/deploy-local-skills.py --dry-run` on this machine reports no "did not create" skips for links into this checkout. The builder does not run the real deploy; the driver runs it after landing and records the result.
  - `python3 scripts/release_check.py --no-personal-terms` reports no stale-test problem, except concepts listed under requirement 4.
  - `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR.
  - `.bc-agent/log.md` has one entry.

  Out of scope: making freshness rename-aware; editing body text; immutable `docs/research/raw/` files.

## Schedule: no slow steps

## Notes

- The alias links named in the draft resolve correctly now (the driver's hand fix held). The remaining defect is the ownership check, so the draft's "replaces its own alias symlinks whose target moved" became requirements 1–2.
- Shares `scripts/deploy-local-skills.py` with 300. Build them one after the other, never as parallel writers.
- After landing, the driver runs `python3 scripts/deploy-local-skills.py` once and checks that lint reports no dangling deploy link.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-c.md` § 297.

## Outcome

<Filled when the item is finished or dropped.>
