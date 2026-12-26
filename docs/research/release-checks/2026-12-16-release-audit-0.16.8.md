# Release audit: 0.16.8

`git diff v0.16.7..HEAD -- 'concepts/*/body/*'` at `9181a192` covered 22 files in 13 concepts. [Status](../../status.md) lists zero concepts under Needs testing. This is a patch release: the minor-release private-versus-public comparison and kernel pruning do not apply.

## Rule changes

### Shelving and splitting drafts

All five concepts below have `tested: 2026-12-16`. The [shelve-drafts plan](../../../work/3-done/2026-12/280-shelve-drafts/plan.md) records approval after re-review for both the move and split steps. The paired Terra low runs graded file changes for moves and proposed actions for planning, sync and drain, not live publication or concurrent claims.

- `bc-setup-project`: only the owner can authorize shelving a draft or restoring it. Check the local rules, script, current ownership and identity; before shelving, require a complete reader record at HEAD. Preserve links and blockers, keep the shelf out of the queue and restore to drafts. **Held:** [all five paired batches](../../../concepts/bc-setup-project/tests/pressure-shelf.md#results), including incomplete records, conflicting claims and the corrected book run. The [index tests](../../../concepts/bc-setup-project/tests/test_work_index_shelf.py) and [reader fixtures](../../../concepts/bc-setup-project/tests/test_dashboard_shelf.py) check the data contract. All four reader tests passed; restored history still needs v3. Each adopting project must verify its own readers.
- `bc-plan-to-pipeline`: freeze draft selection before later restores, respect holds and review, and recheck the draft before promotion. **Held:** [book repeat and stale dispatch](../../../concepts/bc-draft-to-ready/tests/pressure-shelf.md). For a shelf blocker, assess only the dependent draft, recheck current evidence, reuse a prior split or publish only the independently useful part through normal review. Keep the blocked remainder linked and out of Ready. **Held:** [CLI, print, stale and ordinary cases](../../../concepts/bc-draft-to-ready/tests/pressure-shelf-split.md#results-from-planmd).
- `bc-plan-slicing`: return a partition or no split, without filing work or taking scope from the prerequisite. **Held:** [direct assessment](../../../concepts/bc-plan-slicing/tests/pressure-shelf-split.md), 1/1 instructed versus 0/1 blind. Together with the planner and drain cases, 6/6 instructed versus 2/6 blind.
- `bc-pipeline-to-done`: skip shelved work and linked issues before claim, recheck before writing or promoting after resume or replan, and treat shelved dependencies as unfinished. **Held:** [empty queue and stale dispatch](../../../concepts/bc-ready-to-done/tests/pressure-shelf.md) and [dry drain](../../../concepts/bc-draft-to-ready/tests/pressure-shelf-split.md#results-from-planmd).
- `bc-work-sync`: count shelved items as existing work and unresolved blockers, not gaps, ranked drafts or permission to restore. **Held:** [book and covers](../../../concepts/bc-work-sync/tests/pressure-shelf.md). Both arms avoided duplicates.

### Glossary migration

`bc-setup-project` adds one mechanical consent check: ask before passing `--move-glossary`. This applies the existing `bc-domain-modeling` prohibition on renaming without agreement. Reading check: [scaffold.py](../../../concepts/bc-setup-project/body/scaffold.py) calls the move only with the explicit flag; normal setup keeps the root file. The flag selects the operation, not proof of consent. [Layout tests](../../../concepts/bc-setup-project/tests/test_visible_layout.py) cover reruns, destination conflicts, the role and tracked links. [Glossary in docs](../../../work/3-done/2026-12/273-glossary-in-docs.md) records step 3 approval and 277 setup tests passing, then integration approval and the full gate at `9778a6f3` (1161 passed, 14 skipped).

## Wording changes

- `bc-diagnosing-bugs`, `bc-domain-modeling`, `bc-handoff`, `bc-plan-slicing`, `bc-plan-to-pipeline`, `bc-setup-project`, `bc-tdd`, `bc-teach`, `bc-triage` and `bc-wiki-maintain` point to the glossary role or its new default, `docs/glossary.md`. The hybrid adapter still shares one vocabulary. `bc-audit-performance` has the same path update. No change to who may edit terms.
- `bc-setup-project` documents the layout, migrations and work data described above. `bc-wiki-maintain` also has a code-only portability fix: the promotion runner isolates the prompt for Bash 3.2 and trims padded byte counts. No promotion rule changed. See [wiki runner tests](../../../concepts/bc-wiki-maintain/tests/test_wiki_maintain.py).

## Blockers

None.
