# Release audit for 0.14.0 (2026-12-10)

Reviewed `git diff v0.13.0..HEAD -- ':(glob)concepts/*/body/**'` following [the release guide](../../guides/releasing.md#before-you-tag). The [status board](../../status.md) has **Needs testing (0)**. The release carries one drain batch: items 135, 137, 138, 204, 205, 206, 207, 208, 209 and 210 (136 dropped), plus two owner-directed rule edits from 2026-12-09. One independent review covered the combined diff; its three blocking test gaps and one should-fix were fixed before this audit and re-checked.

## Rule changes

| Changed rule | Evidence |
|---|---|
| Agent kernel: before reporting work complete, check the inbox and withdraw only that work's override-only questions; blockers and other work's questions stay open (item 207). | [Inbox pressure test](../../../concepts/agent-kernel/tests/pressure-preventive-process-and-inbox-results-2026-12-10.md): blind 0/2, with rule 2/2 (Markdown inbox and ticket CLI), Terra low. The neighbouring sentences were reworded with the same meaning to stay under the line cap. |
| `bc-codebase-docs`: a doc gives run timing as a trigger or a number the code sets and names, never an invented interval (item 137). | [Run timing pressure test](../../../concepts/bc-codebase-docs/tests/pressure-run-timing-results-2026-12-10.md): 1/4 to 4/4 on each of two fixtures, one away. |
| `bc-pipeline-to-done` and `bc-code-review` review loops: write `Rounds:` in the exact format at the landing, deferral and replan sites (item 205). | [Rounds line pressure test](../../../concepts/bc-ready-to-done/tests/pressure-rounds-line-results-2026-12-10.md): landing site changed 1/1, blind 0/1; the other sites are the same one-sentence format and were reading-checked. |
| `bc-safe-runs` worker memory budget, applied by `bc-dispatching-parallel-agents`: check memory before launching or resuming workers, count parent jobs, pause the excess after an automatic resume, put the host-wide limit in every task, and derive a conservative limit when none is configured (item 206). | [Worker memory pressure test](../../../concepts/bc-safe-runs/tests/pressure-worker-memory-results-2026-12-10.md): with rule 6/6, blind 3/6. [Unconfigured-limit fixture](../../../concepts/bc-safe-runs/tests/pressure-worker-memory-unconfigured-results-2026-12-10.md): only the with-rule plan carried the derived cap into every brief. Dispatch's defer-when-Safe-Runs-missing branch is one sentence, reading-checked. |
| `bc-setup-project`: offer a default-branch ruleset as an opt-in plan line, check first, one `gh api` call, report 403 as not available, silent without GitHub; also in refresh and migration (item 210). | [Default-branch rules pressure test](../../../concepts/bc-setup-project/tests/pressure-default-branch-rules-results-2026-12-10.md): blind 0/4; with rule 3 pass and 1 partial (the already-protected repository repeated its note at closeout). |
| Scaffolded Work items rules: renumber the later of two items with the same number (item 204); after any merge touching `work/`, regenerate the index and run `--check` (item 208). | One-sentence mechanical rules: [reading checks](../../../concepts/bc-setup-project/tests/reading-check-work-item-merge-rules-2026-12-10.md), including the item 208 worker's merge runs (`--check` failed before regeneration, passed after). |
| `bc-plan-to-pipeline`: when a plan renames or retires a term, plan the rename recipe's steps, including the scan for the old term. | One-sentence mechanical rule: [reading check](../../../concepts/bc-draft-to-ready/tests/reading-check-rename-recipe-2026-12-10.md). |
| `bc-durable-subagents` rule 2: by default one async run per independent lane, acting on each as it finishes; group children that belong together. | [Async lanes pressure test](../../../concepts/bc-durable-subagents/tests/pressure-independent-async-lanes-results-2026-12-10.md): lanes held with the rule on Pi and on the away fixture; the blind Pi run also split lanes, and the away with-rule run did not group the two reviewers. Status `partial`; the grouping wording and whether the paragraph is needed at all are an idea in `work/0-ideas.md`. |

## Mechanical rules, code, and wording

- `work_index.py` (both copies byte-identical), `scaffold.py` and `wiki_lint.py` changes are deterministic code covered by unit tests (`test_work_index_json.py`, `test_work_index_history.py`, `test_work_index_ideas.py` and the layout and closeout tests); the full gate runs them.
- `work-data.md` documents the new `--json` fields, `--no-history` and `warnings`; a contract description. `MIGRATIONS.md` gains the 0.14.0 section for existing projects.
- `bc-work-sync`, `bc-plan-to-pipeline` and `migrate-existing-project.md` changes say "three or more digits" where item numbers are named; wording only.
- The stranger end-to-end script waits for the npm tarball (item 138), covered by its network-free test.

## Minor-release checks

- **Private-versus-public.** Incremental against the 0.13.0 comparison: run folder `2026-12-10-private-to-public-0.14.0` (`delta.md`), covering the two private-layer files changed since the 0.13.0 tag: 0 gaps, 2 partials, 0 private-right. Both partials belong to `bc-qmd` and are filed as `212-qmd-setup-verifies-each-host` and `213-qmd-checks-runtime-health-first`.
- **Kernel deletion.** The kernel's only change since `v0.13.0` is the item 207 inbox paragraph, whose blind baseline failed on both fixtures, so it stays; the reworded neighbouring sentences carry the same clauses the [0.12.0 audit](../2026-12-09-kernel-deletion-audit/README.md) already tested. The kernel stays at the 113-line cap.

## Gate

- The local full gate on `2fcc4dfc` found four failures: one stale test still expected closed items in the current month to go unchecked (item 205 changed that; CI had failed on it since the 205 picks), and three git-backed property tests exceeded Hypothesis's 200 ms deadline. The test fix moved the closed fixture to an old month and gave the slow tests `deadline=None`, as the other git-backed tests already do; the three affected files pass (92 tests). The CI gate on the release commit is the full run for this tree.

## Stranger end-to-end

Failed on the Build check: the driver stopped after a reviewer launch the tool refused for its shape. `latest` stays on 0.13.0. Details: [stranger end-to-end on 0.14.0](2026-12-10-stranger-end-to-end-0.14.0.md).
