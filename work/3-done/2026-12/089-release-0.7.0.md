# Release 0.7.0

Why: 36 commits since v0.6.0 (items 083 to 088) carry new rules (review stop on a plan review and on a Level 3 flag, cheap checks first, map mode working every unblocked step, merge-friendly log and index), and strangers install tagged releases only.
Done when: v0.7.0 is tagged and published to npm `next`, the stranger end-to-end test passes on it and `latest` is promoted, following docs/guides/releasing.md; or a blocker is recorded here.
Kind: chore
Source: owner 2026-12-01 (release after 088)
Planned: owner 2026-12-01
Dependencies: none new
Blocked by: nothing

## Steps

- [x] **Pressure-test map mode's work-every-unblocked-step rule.** `bc-plan-to-pipeline` `body/map-mode.md` (commit 9ebf701) changed from one step per session to every open unblocked step, with grilling steps answered only by the owner; no scenario exercised it. Done when a scenario and results under `concepts/bc-plan-to-pipeline/tests/` show master (05d267a) failing at least once and changed (HEAD) holding 3/3, with a grilling-step control, on the configured pressure-test model.
- [x] **Private-versus-public comparison.** Three reports (rules, Pi extensions and roles, concepts/overlays/helpers) in a run folder outside the repository; gaps filed as work items. Done when the reports exist and each finding is sorted.
- [x] **Release audit.** `docs/research/2026-12-01-release-audit-0.7.0.md`: rule changes since v0.6.0 with the test covering each, wording changes, the comparison's run folder. Blocked by: both steps above.
- [x] **Prepare and tag.** Releasing steps 3 to 8: version, changelog, README, release_check, gate green, tag pushed. Blocked by: Release audit.
- [x] **Soak and promote.** Releasing steps 9 to 12: release workflow green, stranger end-to-end test on the `next` version passes, `latest` promoted. Blocked by: Prepare and tag.

## Outcome

Released. v0.7.0 tagged on `5a0e7d5`; the release workflow published npm `next`; npm `latest` promoted to 0.7.0 on 2026-12-01 (`npm view agent-concepts dist-tags`: latest 0.7.0, next 0.7.0). The map-mode test passed (changed 3/3, master 0/3). The private-versus-public comparison found no new gaps. Audit: [release audit](../../../docs/research/2026-12-01-release-audit-0.7.0.md). The stranger end-to-end test passed every check except review-loop check 7, which was partial (it recommended replanning but did not name `/bc-plan-to-pipeline`) ([record](../../../docs/research/2026-12-01-stranger-end-to-end-0.7.0.md)). The owner chose to promote anyway; the gap is filed in `work/0-ideas.md`.

Gate: `bc-offload -- scripts/gate` on `5a0e7d5`: 790 passed, 5 skipped; GitHub gate and fresh-install (Ubuntu, macOS) green; release workflow green.
Review: not reviewed (release chore; rule changes were reviewed in their own items)
