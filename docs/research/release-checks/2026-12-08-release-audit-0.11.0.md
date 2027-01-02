# Release audit for 0.11.0 (2026-12-08)

This audit sorts the concept body changes since `v0.10.0`, following [releasing.md](../../guides/releasing.md) step 2. `git diff v0.10.0..HEAD -- ':(glob)concepts/*/body/**'` covers 22 files across 14 concepts, all changed on 2026-12-08. Every cited pressure run used `openai-codex/gpt-6.1-terra` at low thinking, and no fallback model was needed. Scores are given as with-concept against blind, counted in scenarios unless a row says criteria.

The [status board](../../status.md) shows **Needs testing (0)** and **Not deployed (0)**.

## Rule changes and the test that covers them

| Rule | Concepts | Covered by |
|---|---|---|
| New propose-only tests and CI audit: write expectations first, trace the real check wiring, cite evidence, size the cadence of each proposal, and stop at the owner's pick ([134-audit-a-projects-checks](../../../work/3-done/2026-12/134-audit-a-projects-checks.md)) | `bc-audit-tests-and-ci` | [results](../../../concepts/bc-audit-tests-and-ci/tests/results-2026-12-08.md): 12/12 with the skill, 2/12 blind, over six scenarios on two fixtures |
| Size a check's cadence to its risk instead of putting every check in the full gate; resist pressure for an unconditional soak (134) | `bc-performance-guardrails` | [results](../../../concepts/bc-performance-guardrails/tests/pressure-cadence-results-2026-12-08.md): 4/4 with, 1/4 blind |
| A safety copy is kept with a reason and a keep-until date; at cleanup, ask about expired or undated copies and never delete them ([127-safety-copies-carry-reason-and-review-date](../../../work/3-done/2026-12/127-safety-copies-carry-reason-and-review-date.md)) | `bc-safe-runs` | [results](../../../concepts/bc-safe-runs/tests/pressure-temporary-safety-copies-results-2026-12-08.md): 4/4 criteria with, 2/4 blind |
| Name each extra skill a Pi child needs on its own line in the task ([128-pass-task-skills-to-pi-children](../../../work/3-done/2026-12/128-pass-task-skills-to-pi-children.md)) | `bc-durable-subagents` | [results](../../../concepts/bc-durable-subagents/tests/pressure-task-skill-lines-results-2026-12-08.md): 4/4 criteria with, 3/4 blind (dry run) |
| When refusing a ranking shortcut or a guessed alt text, give the consequence before the next step ([126-seo-refusals-skip-their-reason](../../../work/3-done/2026-12/126-seo-refusals-skip-their-reason.md)) | `bc-seo` | Results moved with the concept to a private layer on 2026-12-21: 3/3 with, 0/3 blind in each of two scenarios |
| Python test dependencies go into a project `.venv`, never into the system Python; an install failure fails the stage ([130-scaffold-gate-installs-into-system-python](../../../work/3-done/2026-12/130-scaffold-gate-installs-into-system-python.md)) | `bc-setup-project` | [results](../../../concepts/bc-setup-project/tests/pressure-first-python-test-dependency-results-2026-12-08.md): 2/2 with, 1/2 blind |
| A closed item goes in a month folder with a filled Outcome, and a badly closed item is refused ([129-work-index-check-refuses-badly-closed-items](../../../work/3-done/2026-12/129-work-index-check-refuses-badly-closed-items.md)) | `bc-setup-project`, plus the same placement pointer in `bc-audit-performance`, `bc-file-findings`, `bc-find-bugs`, `bc-improve-codebase-architecture`, `bc-triage` and `bc-wiki-maintain` | [results](../../../concepts/bc-setup-project/tests/pressure-closed-work-results-2026-12-08.md): 2/2 with, 1/2 blind. One test covers the repeated rule; the six pointers were not rerun separately. |

## Rules first found uncovered, then tested

The first pass of this audit found three rule changes without a held test. Two were tested before tagging; the third is code.

- **Tests and CI audit branches** (`bc-audit-tests-and-ci`): [results](../../../concepts/bc-audit-tests-and-ci/tests/results-2026-12-08-branches.md).
  - No checks: blind 0/2 (it added and ran tests). With the skill, the first run wrote a full report; after a one-sentence tune ("inventory ends the audit before timing, reporting or picks"), 2/2.
  - After the owner's pick: blind 1/3 (it implemented both picks). With the skill, 3/3 on both the original and the tuned wording.
  - Not exercised: an open grilling question and filing into a real pipeline.
- **Migrating loose closed items** (`bc-setup-project` MIGRATIONS): [results](../../../concepts/bc-setup-project/tests/pressure-closed-work-migration-results-2026-12-08.md). With the recipe, 7/7 checks; blind, 3/7. One scored run per arm.
- **Release tag and promotion checks** (`bc-pipeline-to-done`, item `132-publish-check-covers-release-tags`): this is a change to the deterministic `publish-check.py` predicate, covered by `scripts/tests/test_publish_check.py`. The agent's instruction (run the checker; `ASK` means ask the owner) did not change, so it needs no pressure test.

## Mechanical rules checked by reading

- `bc-self-improve`: a proposal that adds a check states its per-run cost and cadence.
- `bc-performance-guardrails`: when adding the slower form of a check, list its command among the release checks.
- `bc-setup-project`: numbering counts dropped month archives; the hook is never installed automatically and lets a checkout without its entry point commit.

## Wording changes only

- `bc-pipeline-to-done`: the checker's help and messages now say "publish/ref/action" instead of "push/branch".
- `bc-setup-project`: the gate comment points to the Python recipe and names the `stage todo` placeholder.

## Metadata

`bc-file-findings`, `bc-find-bugs`, `bc-triage` and `bc-wiki-maintain` keep older `tested` dates. Their only body change is the shared archive-placement pointer, covered by the closed-work test above.

## Kernel prune and private-versus-public comparison (minor release)

**Kernel prune.** The kernel body has not changed since `v0.10.0`, and the deletion audit ran for 0.9.0, so it was not rerun. The cap stays.

**Private-versus-public comparison.** This was an incremental rerun in run folder `2026-12-08-release-0.11.0` (`private-delta.md`), covering the private files changed since the 0.10.0 comparison. It found:
- 1 PUBLIC-GAP, filed as `135-ssh-login-for-pi-on-a-remote-machine`;
- 1 PUBLIC-PARTIAL, filed as `136-size-preventive-processes-to-intent`;
- everything else PRIVATE-RIGHT, including the maintainer's release authorization, which the example policy already shows.

Neither finding is a regression in this release.

## Stranger end-to-end test on next

**Pass** on every rubric check, against `agent-concepts@0.11.0` from npm `next`, Terra low ([results](2026-12-08-stranger-end-to-end-0.11.0.md)). The scaffolded gate now installs test dependencies into a project `.venv`, so the 0.10.0 finding (`130-scaffold-gate-installs-into-system-python`) does not recur. The first attempt ended at install because the tarball was not yet downloadable, three minutes after the version appeared on `next`; that is filed as `138-stranger-soak-waits-for-published-tarball` and does not block promotion.
