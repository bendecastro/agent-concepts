# Keep reviews current across release-only commits

Why: Nine closeouts needed extra review records after a version-only release. Gate freshness already recognises configured releases; review freshness does not.
Done when: Review freshness uses the same restricted release exception as gate freshness without hiding other edits.
Stage: next
Blocked by: nothing
Rounds: 0 blocking reviews, 0 replans
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Kind: tests
Source: self-improve (2026-12-12 browser-extension sync drain closing report, proposal 3; private report path in the run manifest)
Dependencies: none new
Planned: 2026-12-12
Plan review: reviewer (anthropic/claude-opus-5-5), approve 2026-12-12

## Requirements

An approved review must still cover its original paths. For later changes to those paths, apply the existing gate release filter over the review end to final range. Only configured single-parent commits with a full subject match and no touched paths outside the release list qualify. An ordinary edit to the same file must not disappear behind a later release. Preserve missing-review checks, gate behavior, disabled configuration and unrelated paths. No change to how another item's review can count.

## Steps

- [x] **Align review and gate freshness.** Blocked by: nothing. In the scaffold's work index, reproduce stale review after a qualifying release with a gate already current. Make that case pass and table-test false positives: near-match subject, extra path, merge, no configuration, and an ordinary edit before or after a release. Verify missing evidence still fails and unrelated paths stay independent. Done when focused closeout tests and scaffold copy checks pass; document the shared rule. No consumer repository edits.
  Review: approved by bc-drain-reviewer spec 2026-12-15
  Review: approved by bc-drain-reviewer standards 2026-12-15
  Gate: pass pytest -q concepts/bc-setup-project/tests/test_work_index_closeout.py at 7c0c0c59 2026-12-15

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Full gate (about 7 min) | 1 | Integrated tree after fast checks | Share across compatible items | Prepare release notes |
| CI (2 min 31 s) | 1 per push | Verify published tree | Share integration push | Inspect package inputs |
| Release (1 min 52 s) and stranger test (about 38 min) | 1 each | Verify packaged behavior | Share release | Prepare audit record |

One sequential step, no parallel writes. Coordinate with the other closeout freshness draft if it lands first; rerun both sets of regressions.

## Outcome

Landed `22057c23` (review freshness now filters later drift through the existing release-only gate filter; table tests for near subjects, extra paths, merges, disabled config and ordinary edits) and `dcb4fd1e` (gate record wording). Closeout tests: 69 passed, 25 subtests.
Batch gate: `scripts/gate` at 7bfce744 2026-12-15, 1116 passed; three Hypothesis deadline failures under host load passed on rerun.
Spent: 2h 25m active, 24.1M tokens, $18.60 (estimated; pi 24 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
