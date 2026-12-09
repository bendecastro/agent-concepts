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
- [ ] Verify the integrated tree with the full gate and fresh-install test.

Review: approved by reviewer at b5386dcf..1ffaeaaa 2026-12-09
Gate: fail full gate at b44e23d81315ea4d9da0d55c7040a7a795fb78f3 2026-12-09
Rounds: 0 blocking reviews, 0 replans

All six with-concept scenarios held on Terra low, including the offload control. Audit and offload also passed blind. The kernel and scaffold needed wording tunes; results and transcripts are linked from each concept.

The [GitHub gate](https://github.com/bendecastro/agent-concepts/actions/runs/48371742116) failed the byte-identity check for the repository and scaffold work-index scripts (898 passed, 5 skipped). Only the scaffold copy has the new attribution check; the differing blobs predate this item and are unchanged from its base. The offloaded gate stopped at lint because the execution host has dangling local skill symlinks. Keep this item active until the integrated checks pass.

The legacy Python gate branch of the [migration guide](../../concepts/bc-setup-project/body/MIGRATIONS.md#python-gates-that-install-into-system-python) held on Terra low without a wording change ([scenario, results and replay](../../concepts/bc-setup-project/tests/pressure-legacy-python-gate-migration-results-2026-12-09.md)). On a synthetic ops project with the older stage signature, both arms passed clean quick and full runs. Blind checked requirements late and ran stale unit tests after a failed install; with the guide, the gate preflighted the input, skipped dependent tests on install failure, and kept the independent schema and bundle checks and their failure reasons. This clears the migration pressure-test blocker; the integrated gate and fresh-install step is separate.

## Outcome

