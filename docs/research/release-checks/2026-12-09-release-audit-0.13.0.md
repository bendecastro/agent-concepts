# Release audit for 0.13.0 (2026-12-09)

Reviewed `git diff v0.12.0..HEAD -- ':(glob)concepts/*/body/**'` following [the release guide](../../guides/releasing.md#before-you-tag). The [status board](../../status.md) has **Needs testing (0)**. The release carries the drafts and ready work folders (item `203-drafts-and-ready-work-folders`) and the opt-in work-index config merged from a long-running project's custom checks.

## Rule changes

| Changed rule | Evidence |
|---|---|
| `bc-plan-to-pipeline`: a fully planned item is promoted by moving it from `work/1-drafts/` to `work/1-ready/`; no `Ready for agent:` line. | [Promote-by-move pressure test](../../../concepts/bc-draft-to-ready/tests/pressure-promote-by-move-results-2026-12-09.md): changed 3/3, master 0/3, Terra low. |
| `bc-pipeline-to-done`: claim only from `work/1-ready/`; park a `Waiting on owner` item by moving it to drafts. | [Drafts and ready pressure test](../../../concepts/bc-ready-to-done/tests/pressure-drafts-ready-results-2026-12-09.md): claim changed 3/3 (master 3/3, the old readiness line did the same job); park changed 3/3, master 0/3. |
| `bc-code-review` (review-loop stop): replanning sends a ready item back to drafts; an active item stays active. | [Replan pressure test](../../../concepts/bc-code-review/tests/pressure-replan-ready-to-drafts-results-2026-12-09.md): changed 3/3, master 0/3; active control 3/3. |
| `bc-pipeline-to-done` stops on a legacy `1-planned/` project and names the migration; `bc-triage` files a reconsidered request in drafts; `bc-work-sync` files approved ideas in drafts and never promotes them. | One-sentence mechanical rules: reading check, confirmed by the independent re-review of item 203. |
| `bc-setup-project` MIGRATIONS, drafts and ready section: record custom closeout and question checks in `.bc-agent/work-index.toml` and commit it before the preview. | Live migration of the long-running project whose custom checks the config replaces: config committed first, then a clean preview and `--apply`; `--check` gave the same verdicts as the old script. The run also produced the one-sentence follow-up below. |
| `bc-setup-project` MIGRATIONS: check that a search index already registering the project uses a mask naming the new folders before reindexing. | One-sentence mechanical rule: reading check. From the private-versus-public delta below; the maintainer's own index kept the old mask after migration. |
| `bc-setup-project` MIGRATIONS: delete project-local tests that only covered the replaced script rather than rewriting them. | One-sentence mechanical rule: reading check. It records what the live migration found (59 of 77 local tests pinned the old script's settings). |

## Mechanical rules, code, and wording

- `work_index.py`, `scaffold.py --migrate-work-layout`, `work_spent.py`, `work_index_pre_commit.py` and `wiki_lint.py` are deterministic code covered by unit tests (`test_migrate_work_layout.py`, `test_work_index_layout.py`, `test_work_index_closeout.py` and others); the full gate runs them.
- `work-data.md` documents the new optional JSON fields (Review range, Gate tree, `Base:`); a contract description, not an instruction.
- The remaining body changes rename `1-planned` to the two new folders in links and examples.

## Minor-release checks

- **Private-versus-public.** Incremental against the 0.12.0 comparison from earlier the same day: run folder `2026-12-09-private-to-public-0.13.0` (`delta.md`), covering the seven private-layer files changed since that run: 0 gaps, 1 partial, 6 private-right. The partial (a search index keeps a migrated project's old file mask) is fixed in this release by the MIGRATIONS sentence above; nothing to file.
- **Kernel deletion.** `concepts/agent-kernel/body/` is unchanged since `v0.12.0`, whose [blind-baseline audit](../2026-12-09-kernel-deletion-audit/README.md) ran on the same text the same day; rerunning it on identical text cannot find a different deletion.

## Soak on `next`

- **Release run.** The [release workflow](https://github.com/bendecastro/agent-concepts/actions/runs/48418965647) on tag `v0.13.0` (`66c90063`) passed the release check, installed the tag on Ubuntu and macOS, published 0.13.0 to `next` with provenance and created the GitHub release. The [gate](https://github.com/bendecastro/agent-concepts/actions/runs/48418238737) on `66c90063` and a local full gate (985 passed) were green before tagging.
- **Stranger end-to-end.** [Passed on every rubric check](2026-12-09-stranger-end-to-end-0.13.0.md) on Terra low, the first stranger use of the drafts and ready folders.
