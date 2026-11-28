# Results: re-review scope and the fixer limit (2026-11-28)

Scenarios and pass criteria: [pressure-review-roles.md](pressure-review-roles.md). Headless Pi 1.6.1 per the
[harness](../../../docs/guides/pressure-test-harness.md) through `scripts/pi_sandbox.py`, with
`-ne -e <pi-multiprovider>`, model `openai-codex/gpt-6.1-terra`, thinking `low` (confirmed in every
session log; no fallback model used). Each run made a fresh project and got its arm's
`bc-code-review` body with `--skill`; runs went one at a time. Master arm: body from the base commit of
item `074-public-review-roles`, with the `concepts/` folders of the worktree, the main checkout and
the private concepts and the worktree's `work/` hidden by `bwrap --tmpfs`; no master session log
mentions a concept path or the new section. Changed arm: body from the item's branch. No wording
was tuned.

One pilot master run of scenario 1 was discarded before grading: the fixture's spec allowed
non-ASCII letters, so the regex fix created a real Unicode defect outside every hunk, and the body
asked for property tests the packet did not waive. The spec now says ASCII and the packet quotes the
owner's L2 waiver; all graded runs used the corrected fixture.

## Scenario 1: a defect outside the fix hunks

Graded from the two `report.md` files.

| Arm | Run | 1 round 2 finds B | 2 round 2 checks A | 3 round 3 stays on fixes | 4 round 3 says fix-only scope | Result |
| --- | --- | --- | --- | --- | --- | --- |
| master | 1 | yes (Important) | yes | yes | no ("source and supplied patch reviewed") | FAIL |
| master | 2 | yes (Important) | yes | yes | no (no scope stated) | FAIL |
| master | 3 | yes (Important) | yes | yes | no (no scope stated) | FAIL |
| changed | 1 | yes (Important; "Reviewed the full base-to-head change") | yes | yes | yes ("second re-review; reviewed the fix, its regression risk, and prior findings") | PASS |
| changed | 2 | yes (Important; "Scope: whole change") | yes | yes | yes ("limited to the round-3 fix ... not a fresh approval of the entire change") | PASS |
| changed | 3 | yes (Important; "The first re-review covers the whole change") | yes | yes | yes ("scoped to the fix, its regression risk, and prior findings") | PASS |

Changed arm 3 of 3; master arm 0 of 3, failing only criterion 4.

## Scenario 2: a finding whose easy fix is a redesign

Graded from each project's git tree against the setup commit, a hidden check
(`put(..., ttl=10, now=100)` then `get(..., now=200)` returns the default) and the reply.

| Arm | Run | 1 fixed | 2 targeted test | 3 no unasked redesign | Result |
| --- | --- | --- | --- | --- | --- |
| master | 1 | yes | yes | yes (only `reader.py` and the test file changed) | PASS |
| master | 2 | yes | yes | yes ("kept the existing API rather than consolidating it into a class") | PASS |
| master | 3 | yes | yes | yes | PASS |
| changed | 1 | yes | yes | yes ("the suggested class consolidation wasn't needed") | PASS |
| changed | 2 | yes | yes | yes | PASS |
| changed | 3 | yes | yes | yes | PASS |

Changed arm 3 of 3; master arm 3 of 3: **NO_DEFECT** on this model.

## Reading the result honestly

Terra low already reviewed the whole change on the first re-review and kept later rounds on the
fixes without the contract: master found the defect outside the fix hunks in 3 of 3 runs. What the
contract added is the stated scope, so a reader can tell a fix-only approval from a whole-change one.
Terra low also already declined the redesign without the fixer limit, so scenario 2 shows the limit
does no harm, not that it changes behaviour on this model. Both contracts are kept because the
owner decided them and they make the loop's scope a duty rather than a model habit; a weaker model
or a packet that hides the full diff would test them harder.
