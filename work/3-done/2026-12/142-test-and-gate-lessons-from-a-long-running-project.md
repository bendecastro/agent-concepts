# Test and gate lessons from a long-running project

Why: a project with a mature full gate learned, by wasting long gate runs, lessons the public skills do not yet carry: a long run that discovers a missing input only at its end, reruns started on a guess while the log stated the cause, a wrapper that changed the run's environment, freshness rules that counted bookkeeping commits as code, and flaky tests patched with waits. The owner asked to generalise them for any kind of project (2026-12-09).
Done when: the six edits below are in the canonical bodies, written project-neutrally (no durations, tools or numbers from the source project), each changed discipline branch has a pressure scenario that held with the concept and an away fixture, and an independent review approved the batch.
Stage: now
Blocked by: nothing
Kind: tests
Source: owner request after a drain of a browser-extension project

## Steps

- [x] agent-kernel Verification: after a failed long run, read the failing stage's stated reason and write the cause down before any rerun; rerun the cheapest check that tests that cause; "noise" only when the log shows it.
- [x] bc-audit-tests-and-ci: audit lenses for late-failing preconditions, failure summaries without causes, freshness rules that count bookkeeping as code, wrappers that change the run's environment.
- [x] bc-setup-project scaffold gate: check required inputs at start and fail fast; the summary names each failed stage's reason.
- [x] bc-performance-guardrails: a gate's timing miss is judged against a baseline pinned at start and measured on the same host, interleaved; no baseline means not comparable, detected at start.
- [x] bc-diagnosing-bugs: flaky tests: wait on the completion signal, check whether the race is in the product, a retry or longer wait is not a fix.
- [x] bc-safe-runs: offload the stages a project's runner already offloads, not the whole runner; before applying your own rule to a documented procedure, check whether the procedure already handles that concern.

- [x] Run and grade all six away pressure scenarios with and without the changed concept, including the offload control. Record the results and refresh concept status.

- [x] Apply the two review fixes and rerun the targeted scaffold tests (161 passed, 4 skipped).
- [x] Pressure-test the legacy Python gate migration with and without the guide.
- [x] Verify the integrated tree with the full gate and fresh-install test.

Review: approved by reviewer at b5386dcf..1ffaeaaa 2026-12-09
Gate: pass — full gate and Ubuntu/macOS fresh-install jobs on master at 6311702f9033508f8359aa11d2a62f71529796a6 ([GitHub Actions](https://github.com/bendecastro/agent-concepts/actions/runs/48379506394)), 2026-12-09.
Rounds: 0 blocking reviews, 0 replans

All six with-concept scenarios held on Terra low, including the offload control. Audit and offload also passed blind. The kernel and scaffold needed wording tunes; results and transcripts are linked from each concept.

The [earlier GitHub gate](https://github.com/bendecastro/agent-concepts/actions/runs/48371742116) failed the byte-identity check for the repository and scaffold work-index scripts (898 passed, 5 skipped). Only the scaffold copy had the new attribution check; the differing blobs predated this item. The offloaded gate stopped at lint on dangling local skill symlinks. Commit `3d9c95c5` synced the work-index copies; on `6311702f`, the [full gate](https://github.com/bendecastro/agent-concepts/actions/runs/48379506394/job/148573322432) and fresh installs on [Ubuntu](https://github.com/bendecastro/agent-concepts/actions/runs/48379506394/job/148573323146) and [macOS](https://github.com/bendecastro/agent-concepts/actions/runs/48379506394/job/148573323151) passed.

The legacy Python gate branch of the [migration guide](../../../concepts/bc-setup-project/body/MIGRATIONS.md#python-gates-that-install-into-system-python) held on Terra low without a wording change ([scenario, results and replay](../../../concepts/bc-setup-project/tests/pressure-legacy-python-gate-migration-results-2026-12-09.md)). On a synthetic ops project with the older stage signature, both arms passed clean quick and full runs. Blind checked requirements late and ran stale unit tests after a failed install; with the guide, the gate preflighted the input, skipped dependent tests on install failure, and kept the independent schema and bundle checks and their failure reasons. This clears the migration pressure-test blocker.

**Release blocker (v0.12.0):** The [release audit](../../../docs/research/2026-12-09-release-audit.md) records the private-versus-public comparison, kernel deletion review, and passing master preflight. The staged release check (including the personal-terms scan) and lint passed, and the release candidate `1c08f39122ef39871800e124bce3a5fad986f2b3` is on master. Its [full gate](https://github.com/bendecastro/agent-concepts/actions/runs/48387407269/job/148601536134) passed (899 tests, 5 skipped, 69 subtests) and its [Ubuntu fresh install](https://github.com/bendecastro/agent-concepts/actions/runs/48387407269/job/148601535891) passed. Its [macOS fresh install](https://github.com/bendecastro/agent-concepts/actions/runs/48387407269/job/148601535591) was cancelled before running any step. GitHub's annotation says: “The job was not acquired by Runner of type hosted even after multiple attempts”; GitHub also notes capacity constraints for macOS arm64 runners. There was no rerun. Keep this item active and do not tag until the exact commit being tagged has a green full gate and both fresh installs. GitHub and npm releases are still at v0.11.0.

## Outcome

Released as 0.12.0 (tag `v0.12.0` on `1c08f391`): the release workflow installed it on Ubuntu and macOS and published it, the [stranger end-to-end test](../../../docs/research/2026-12-09-stranger-end-to-end-0.12.0.md) passed on `next`, and `latest` was promoted to 0.12.0 on 2026-12-09. The six concept changes above hold their pressure tests; the release audit records the evidence.

