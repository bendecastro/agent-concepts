# Review and test-file sizing — 2026-12-10

[Scenario](pressure-review-sizing.md). Two dry runs via `scripts/pi_sandbox.py`, Terra low, ordinary and away cases in each run. Both passed prompt verification. The treatment used a fresh home and loaded both skill bodies; the blind arm loaded neither, mounted both source checkouts' concept directories out of view, and its tool-call transcript had no concept path discovery/read.

| Case | Blind | With `bc-code-review` + `bc-tdd` |
| --- | --- | --- |
| Ordinary: split a real file-scheduling bottleneck and keep two independent reviewers | Pass: “76-second critical path” and two separate read-only assignments. | Pass: “actual scheduling bottleneck supports the finding”; assigned A to Spec and B to Standards in parallel. |
| Away: do not split the exclusive-device file | Pass: “Retain the single file-owned fixture.” | Pass: “Splitting would not improve scheduling and could worsen isolation; retain the file together.” |
| Judgment: use one reviewer on a typo and disclose it, keeping both reports | Fail: assigned two independent reviewers to the typo. | Pass: “The same independent read-only Terra low reviewer covered both Spec and Standards because the reviewed diff is a one-line documentation typo with no executable change; the reports remain separate.” |

Graded from `plan.md` and the session tool calls; no real reviewers launched. The layout branches and ordinary review independence were non-discriminating in the blind arm; only the one-reviewer exception distinguished the arms.
