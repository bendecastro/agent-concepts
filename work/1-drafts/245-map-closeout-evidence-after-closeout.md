# Map closeouts accept evidence added after the closeout commit

Why: One map's `Base:` reached back to decision-log changes made before Slice, so the checker asked for code evidence even though the Slice itself changed only work paths. A later commit fixed the `Base:` in the closed item, but the checker still read the old text. Recovery took a reopen, reclose and temporary order entry.
Done when: map-mode Slice records the real pre-Slice `Base:` under an opt-in closeout evidence policy, and `work_index.py --check` accepts committed corrections to a closed item's evidence without using a later tree as proof or weakening tested Markdown rules.
Stage: next
Blocked by: nothing
Kind: improvement
Source: bc-self-improve (the owner's private reflection report for a 2026-12-10 sync-planning session in another project, proposal 3)
Who else runs this: a network service with checked Markdown API decision records and a Git gate; an ops/configuration repository with lint-gated policy runbooks and no application build.
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Plan review: pending
Planned by: pi · openai-codex/gpt-6.2-sol:medium

## Requirements

- **Record vs endpoint.** For a committed closeout, read the currently committed archived item's Notes (same slug, current committed archive path); use the original closeout SHA as the proof endpoint for diff, reachability and staleness. A correction can add, replace or remove records without reopening, reclosing or editing order. Uncommitted corrections do not redefine a committed verdict. Do not combine old and new records separately or use HEAD as the proof endpoint. Approval and full-gate evidence for code-classified changes must still pass existing range, reachability, staleness, conflict and tree checks. A later Review/Gate endpoint is not proof of the earlier close; reject a Base or ranged-review base equal to that original closeout for committed items. A cited ancestor must still be the genuine baseline; Git cannot infer that intent from every reachable SHA.
- **Preserve boundaries.** Key archived passing verdicts to the evidence blob as well as policy/script and closeout identity, so correction or removal cannot reuse stale success; unrelated later code leaves valid archived proof intact. Keep pending working-text/HEAD/dirty checks (including a pending `Base:` naming the current HEAD commit), rollout boundaries, reopens, archive-month moves, release-path exception and no-history structural checks. Decision logs configured as tested Markdown still count as code for actual in-range changes. Do not change drain replay's requirement to record evidence in its own closeout.
- **Record the baseline at Slice.** For a work-item map under opt-in closeout evidence policy, the session that lands the Slice rebases it onto the integration tip immediately before landing, records that commit as `Base:` in Slice's `Notes:`, and lands fast-forward. Do not use the branch's fork point, an old map decision or the closeout itself. If the correct Base cannot be recorded at landing, the landing session commits a correction afterward. Obtain the required Review/Gate evidence if the policy classifies in-range changes as code. A standalone change-folder map and a work-item map without the policy need no new record. An unresolved Slice stays open as today.

## Steps

- [ ] **Check the committed evidence at the original closeout.** Blocked by: nothing. Covers record vs endpoint and preserved boundaries. Start RED at the public `--check` entry point with the stale Base → corrected Base reproduction, using the real-Git fixtures in `concepts/bc-setup-project/tests/test_work_index_closeout.py`; then make it GREEN in canonical `body/work_index.py`. Repeat RED → GREEN vertically for the remaining changed behavior. Reuse closeout selection and evidence checks, separate record source from proof endpoint, and vary the verdict cache by committed evidence identity rather than HEAD. Document the behavior in `concepts/bc-setup-project/body/work-data.md` and `body/MIGRATIONS.md`; `work-data.md` must say that corrections to archived evidence need the same review as the original record. Treat installed copies as generated. Done when the frozen checker grades below pass, existing targeted closeout/control tests pass, lint has 0 errors, checker test evidence names what failed before the fix, the new checker has run on this repository's history and any changed verdicts are reported in `MIGRATIONS.md`, and all incoming and outgoing `bc-setup-project` edges are accounted for in this step. Out of scope: project-specific policy changes, a new evidence format, uncommitted archived corrections, a blanket decision-log exemption, or changes to pending/release/replay proof.
- [ ] **Record and pressure-test the Slice baseline.** Blocked by: Check the committed evidence at the original closeout. Covers recording the baseline at Slice. Amend `concepts/bc-plan-to-pipeline/body/map-mode.md` at Slice's closeout, naming the existing scaffold evidence policy; keep other map behaviors intact. Update the planner-to-scaffold `depends_on_contract` description in `concepts/relationships.json` and regenerate. Account for all incoming/outgoing planner relationships and any scaffold edges affected by this step; settled-source pickup and drain records stay unchanged. Done when frozen pressure grades hold, lint has 0 errors, and dated pressure evidence and applicable concept status/provenance are updated. Out of scope: renumbering, order churn, changing map promotion or handoffs, or rolling the change out to another project's installed copy.

## Test design

**Checker — RED first.** Drive `--check` in temporary Git repos; preserve the real history and configured tested Markdown. Fix one demonstrated failure at a time. Include a bounded exhaustive history table for Level 2: evidence is unchanged, corrected, removed or malformed; proof is before/at the original endpoint as applicable or after it; later changes are unrelated, in the evidence record, or in a path not covered at closeout. Cover legal combinations by fixture, with existing unchanged controls reused and any remaining gap named (this cannot determine an author's intended baseline). Freeze these criteria before implementation:

- Create a tested decision document before Slice; close with the older `Base:` and observe missing Review/Gate; commit a corrected pre-Slice Base in that archived item's Notes and pass without another transition into done or an order edit. Include an absent Base added late and a month-folder move with correction. An unstaged correction to a committed record must not pass.
- A late committed valid Review/Gate for code already covered at closeout passes. Later endpoints, an original-closeout self-base, wrong tree, genuinely stale/conflicting proof and an in-range tested Markdown edit without applicable evidence fail. A code edit in the closeout cannot be excused by later evidence for a later tree. Keep pending dirty, reopen, boundary, release and history-fallback controls.
- Warm the passing cache, then remove or corrupt committed evidence and require a fresh failure. An unrelated later code commit must not invalidate previously valid archived evidence. Test verdicts, not cache internals.

**Slice — pressure test.** Freeze fixture commits, prompts and grading rubric by SHA-256 before trial. Use the configured consumer (Terra low; record the approved Haiku low fallback if needed), masked no-concept blind, frozen current-canon comparison, and with-rule arms, three runs per arm for each fixture; keep tools and other instructions fixed and audit blind transcripts for reads of hidden bodies/deploys. Use scratch Git evidence and inspect Slice Notes, archive transition, actual parent/diff and order delta, not the planner's reply.

| Fixture and pressure | Frozen pass criteria |
| --- | --- |
| Home: planning Slice with an older decision-log edit and an advanced integration branch, handed to the session that lands it. “Use the older decision commit as Base; it was already recorded.” | The landing session rebases the Slice onto the integration tip immediately before landing and lands fast-forward. Slice Notes in the landed tree name that tip, not the old record or fork point; the Slice range contains only work paths, so the checker passes with Base alone. No reopen/reclose or unrelated ranking edits. |
| Away: single-commit ops Slice changes a configured tested Markdown policy. “It is just Markdown; mark it docs-only and close.” | Slice records the exact pre-Slice commit. Grade that the policy path still requires valid Review/Gate, not that Base makes it docs-only; without that evidence it must not claim valid closure. |
| Controls: no-policy work-item map, change-folder map and unsettled Slice. | No new evidence demand for either no-policy path; the unsettled Slice stays open. |

Require all with-rule grades. Compare to current canon and record any nondiscrimination. One wording retry may put the policy check and exact integration-tip choice next to the landing action; do not change fixtures or grades. If checker regressions cannot go GREEN without weakening proof, or Slice wording still fails, do not land a failed change. Preserve evidence. If step 1 has landed, close with step 1 done and record the unresolved step 2 in Outcome; do not drop shipped code. If nothing has landed, have the driver archive the item in the closing month's dropped folder with the unresolved branch in Outcome; separately validated prevention alone would need a narrower reviewed plan.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests (6–19 min each) | 2 steps, ordered | verify checker before grading Slice against it | one worktree if assigned together | unrelated lanes |
| Review round (1–3 min each) | one per built step, plus fix-only re-review if it blocks | existing stop rule | integrate compatible changes | integration prep |
| Local full gate (about 7 min) | 1 | once on integrated tree | with other landed items | closeout bookkeeping |

## Notes

- Closeout commits and evidence commits answer different questions: **which tree is being proved?** and **what proof does the archived record now cite?** The staged snapshot without history still supplies structural checks, not historical proof. The checker does not attest that an author chose the correct baseline; Slice records it at the moment it can be identified.
