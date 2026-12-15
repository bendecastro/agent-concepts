# Script the stranger end-to-end grade

Why: Every release grades the stranger run by hand from its RPC logs (review-loop checks 1-7, planning move, subagent calls); the 0.16.7 grade was ad hoc Python.
Done when: `scripts/stranger_grade.py "$EVIDENCE"` prints each graded row from `scripts/stranger-end-to-end.md` with its evidence and pass/fail, has network-free tests on fixture evidence, and the page tells graders to run it.
Stage: next
Blocked by: nothing
Kind: tests
Source: self-improve, private reflection report ~/Sync/Automation-reports/agent-reflect/2026-12-15-agent-concepts-drain-release.md (proposal 4), the owner's pick 2026-12-15

## Steps

- [ ] Write the grader and its fixture tests, and point the page at it.

## Outcome
