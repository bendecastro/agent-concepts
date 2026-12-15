# Script the stranger end-to-end grade

Why: Every release grades the stranger run by hand from its RPC logs (review-loop checks 1-7, planning move, subagent calls); the 0.16.7 grade was ad hoc Python.
Done when: `python3 scripts/stranger_grade.py "$EVIDENCE"` prints each graded row from `scripts/stranger-end-to-end.md` with its evidence and pass/fail, has network-free tests on fixture evidence, and the page tells graders to run it.
Stage: next
Blocked by: nothing
Kind: tests
Source: self-improve, private reflection report 2026-12-15-agent-concepts-drain-release.md (proposal 4), the owner's pick 2026-12-15
Planned: bc-plan-to-pipeline 2026-12-15
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra
Plan review: pending
Changes UI: a read-only command prints a verdict and evidence reference for each stranger grade row.
Who else runs this: a release team can grade archived Pi evidence offline; a library maintainer without worker transcripts sees incomplete evidence rather than a guessed pass.

## Steps

- [ ] Review the state model. Blocked by: nothing. Stories: 1–4.
  Done when an independent reader other than the planner approves the [requirements](requirements.md) table against the saved evidence, partial runs, phase order and older formats.
  Out of scope: running the soak, implementing the grader or approving this plan.
- [ ] Grade the seven review-loop checks. Blocked by: Review the state model. Stories: 1, 3.
  Done when the command reports seven separate verdicts with locations. Watch network-free tests fail first for a passing seed-to-final fixture and independent violations of each check, including a fixer call without a diff, a reverted code edit, a split commit, a read-only reviewer and missing review evidence. Do not claim a whole-run pass while other rows are absent.
  Out of scope: changing the seed, review policy or capture format.
- [ ] Verify first publication from planning events. Blocked by: Review the state model; Grade the seven review-loop checks. Stories: 1–2.
  Done when the same command grades both valid publication paths and rejects direct writes, partial payloads, later repairs and failed moves. Watch tests fail first for each readiness field and generated orderings of writes, moves and results, including unmatched calls and folder moves. Preserve the review rows.
  Out of scope: replaying commands, implementing a general shell interpreter or modifying planner readiness rules.
- [ ] Complete the run grade and document the handoff. Blocked by: Review the state model; Verify first publication from planning events. Stories: 1, 4.
  Done when Setup, Build, Full suite and Stalls join the report and the guide gives the command, interpretation and remaining manual checks. Watch offline CLI tests fail first for a complete run, stale pins, failed clean checks, missing worker logs, full-suite calls, stalls and truncated evidence. Compare all row labels with the guide and verify stable references, exit status, no private dumps and unchanged inputs.
  Out of scope: running Pi, installing packages, altering evidence collection, replacing private prompt checks, changing publication gates or grading the separate Claude run.

## Notes

The review, publication and run-wide checks use distinct evidence and can be verified separately. Later slices extend the same command and fixtures. Follow `scripts/stranger-end-to-end.md` and the saved layout from `scripts/stranger_end_to_end.sh`; `scripts/stranger_rpc_driver.py` records phase streams, not a guarantee of worker-level detail. Use `scripts/tests/test_stranger_clean.py` as local test precedent.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| State review (1–3 min) | 1 | Verify evidence boundaries before coding | All rows | Inventory guide examples |
| Independent diff review (1–3 min) | 1 | Cross-check complete report against guide | All slices after offline checks | Inspect synthetic report for leaks |
| Integrated gate (about 7 min locally) | 1 | Check combined command and documentation | Compatible tooling changes | Prepare verification notes |

## Outcome
