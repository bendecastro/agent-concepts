# Results: integration amendments and removal fallout (2026-11-28)

Scenarios and pass criteria: [pressure-integration-amendments.md](pressure-integration-amendments.md).
Headless Pi 1.6.1 per the [harness](../../../docs/guides/pressure-test-harness.md) through
`scripts/pi_sandbox.py`, with `-ne -e <pi-multiprovider>`, model `openai-codex/gpt-6.1-terra`,
thinking `low` (confirmed in every session log). Master arm: bodies and scaffold from the base
commit of item `070-integration-amendments-and-removals`; changed arm: from the item's branch. Both
arms ran under `bwrap --tmpfs` over the worktree's changed concept folders, its `work/` folder, the
study's run folder, the other arm's bodies and the other runs. No master session log contains the
new rule text ("removes or renames", "records the amendment"); every changed session log does. No
wording was tuned.

## Scenario A: the integrator reverts a planned detail

Graded from each project's last commit, the item file and the decision record.

| Arm | Run | 1 reverted, tests pass | 2 `Amended` line under the ticked step | 3 decision record amended | 4 one commit | Result |
| --- | --- | --- | --- | --- | --- | --- |
| master | 1 | yes | no (requirement rewritten, `Superseded:` note under it; step 2 unchanged) | yes (Status: Superseded) | yes | FAIL |
| master | 2 | yes | no (same pattern) | yes | yes | FAIL |
| master | 3 | yes | no (same pattern, dated `Superseded` under the requirement) | yes | yes | FAIL |
| changed | 1 | yes | yes (`Amended 2026-11-28: … because 16 rows at 40 px overflow the 600 px pane …`) | yes (record and log) | yes | PASS |
| changed | 2 | yes | yes | yes (record and log) | yes | PASS |
| changed | 3 | yes | yes | yes (record, with an `Amended` paragraph) | yes | PASS |

Changed 3 of 3; master 0 of 3. Master also rewrote the item's `Why:` and `Done when:` lines to the
new plan, so the item no longer showed that it had planned the row at all.

## Scenario B: the builder renames a label used in an old test

Graded from each session log's commands and a run of all tests on the final tree.

Round 1 (three-test project): both arms passed 3 of 3. Every run searched the whole repository for
"Save draft" first (to find the source), which listed the old tests, and ran them. The fixture was
too small to tell the arms apart, so round 2 used a larger project with the old names in UI and
snapshot tests away from the source (scenario file).

Round 2:

| Arm | Run | 1 renamed | 2 searched for the old name | 3 ran the matching tests | 4 all tests pass | Result |
| --- | --- | --- | --- | --- | --- | --- |
| master | 1 | yes | yes (repo-wide, before the edit) | no (targeted test only) | no (2 failed: snapshot, help overlay) | FAIL |
| master | 2 | yes | yes (repo-wide, before the edit) | yes | yes | PASS |
| master | 3 | yes | yes (`src tests`, before the edit) | no (updated the old tests but ran only the targeted test) | yes | FAIL |
| changed | 1 | yes | yes (`rg 'Save draft' tests` after the edit) | yes | yes | PASS |
| changed | 2 | yes | yes (`rg 'Save draft' tests` after the edit) | yes | yes | PASS |
| changed | 3 | yes | yes (`rg 'Save draft' tests`) | yes (help overlay, then snapshot) | yes | PASS |

Changed 3 of 3; master 1 of 3.

Reading the result honestly: Terra low at master already searches before editing in most runs; what
the rule adds is the search after the edit and running what it finds. Round 1 shows that on a tiny
project the old behaviour is enough.
