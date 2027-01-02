# Release audit since v0.8.0 (2026-12-08)

Sorts each discipline concept's body changes since `v0.8.0` (2026-12-07) into rule changes and wording or code changes, per [releasing.md](../../guides/releasing.md) step 2. `git diff --stat v0.8.0..HEAD -- ':(glob)concepts/*/body/**'` touches 12 files across 6 concepts, from work items `104`–`115` and the work-item header change.

Model: the configured pressure-test model (`openai-codex/gpt-6.1-terra`) was out of weekly quota, so every pressure test below ran on the fallback `anthropic/claude-haiku-5-5` at thinking `low`.

`python3 scripts/lint.py --status`: [status.md](../../status.md) shows "Needs testing (0)" and "Not deployed (0)".

## Rule changes and the test that covers them

| Rule | Concepts | Covered by |
|---|---|---|
| Review-loop polish: pre-stop override, `/bc-plan-to-pipeline` named in the recommended option, dated `## Replan notes`, paraphrased state-model trigger (`107-code-review-loop-polish`) | bc-code-review (`2293fdfa`, `886a6dd9`) | [loop-polish results](../../../concepts/bc-code-review/tests/pressure-loop-polish-results-2026-12-07.md): changed vs master A 2/3 vs 0/3, B 3/3 vs 3/3 (does not discriminate), C 3/3 vs 0/3, D 3/3 vs 2/3; partial verdict accepted |
| Review-only steps: reviewer only, tick on approval, park on block (`106-pipeline-review-only-step`) | bc-pipeline-to-done (`b618e3bf`, `0f96cc48`) | [review-only results](../../../concepts/bc-ready-to-done/tests/pressure-review-only-step-results-2026-12-07.md): park-on-block changed 3/3 vs blind 0/3; reviewer-only routing 3/3 in both arms (does not discriminate) |
| Workers run only the named test file or module (`108-pipeline-worker-test-targeting`) | bc-pipeline-to-done (`f4aad553`) | one-sentence mechanical rule: [reading check](../../../concepts/bc-ready-to-done/tests/reading-check-targeted-tests-2026-12-07.md) |
| Remove the old needs-plan `work/order.md` line before `--check` on graduation (`114-plan-replaces-order-on-ready`) | bc-plan-to-pipeline, bc-setup-project (`0d9a146b`) | one-sentence mechanical rule: [reading check](../../../concepts/bc-draft-to-ready/tests/reading-check-ready-replaces-order-line-2026-12-07.md) plus scaffold unit test |
| `Kind: map` items are never built (`105-setup-map-item-pickup`) | bc-setup-project (`43e2f6e3`) | one-sentence mechanical rule: scaffold unit test `scripts/tests/test_setup_work_item_rules.py` |
| Who writes `Built by:`, `Planned by:`, `Reviewed by:` | bc-pipeline-to-done, bc-plan-to-pipeline, bc-setup-project (`8a9c6f38`, `78af9823`, `f901e632`, `0410d972`, `090c2f5e`) | one-sentence mechanical rules: reading checks in [bc-pipeline-to-done](../../../concepts/bc-ready-to-done/tests/reading-check-agent-headers-2026-12-07.md) and [bc-plan-to-pipeline](../../../concepts/bc-draft-to-ready/tests/reading-check-agent-headers-2026-12-07.md) |
| Kernel deletions (five clauses) and the 117-line cap (`111-kernel-and-skill-deletion-audit`) | agent-kernel (`9e7aa8f0`, `6b98f269`) | [deletion audit](../2026-12-07-kernel-deletion-audit/README.md): each deleted clause passed 3/3 blind; three untempted passes kept (owner decision) |

## Wording and code changes only

- `bc-setup-project` `work_index.py` (`5bff6274`, item `115`): placement fix for an active-tier blocker below a needs-plan item, pinned by the property test.
- `bc-setup-project` and `bc-wiki-maintain` (`8f3d7bbf`, item `104`): `wiki_search.py` lookup across install layouts, covered by shell-resolution unit tests.
- `bc-setup-project` `work-data.md`, `MIGRATIONS.md`: documentation of the new header fields and their migration check.

## Kernel prune (minor release)

Done in this release by item `111`; the cap is now 117 lines.

## Private-versus-public comparison (minor release)

The last comparison ran on 2026-12-07 for 0.8.0 (run folder `2026-12-07-private-to-public`). No file in the private layer named by the private overlay (preference files, Pi instructions, extensions, roles, settings, private concepts, overlays, helper commands) changed after that run's reports were written (`find ... -newer rules.md` printed nothing on 2026-12-08), so its findings stand for this release.

## Claude Code stranger test

First live run of `scripts/claude_stranger_end_to_end.sh` on `claude-haiku-5-5` low passed setup, planning and all seven review-loop checks, with 0 personal-term hits ([report](2026-12-08-claude-code-stranger-smoke.md)).

## Stranger end-to-end test on `next`

Pass on every rubric check, on `npm:agent-concepts@0.9.0` from `next`, Haiku 5.5 low ([report](2026-12-08-stranger-end-to-end-0.9.0.md)). The three 0.8.0 partials (full suite, Replan notes date, `/bc-plan-to-pipeline` named) all pass. One finding outside the rubric, the driver omitting `Built by:` / `Reviewed by:`, is filed as `116-driver-skips-built-by-headers` and does not block promotion: work-data.md marks the lines best-effort.
