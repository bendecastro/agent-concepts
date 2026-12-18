# A reviewer's Level 3 flag on shared stored state sends code back to planning before more fix rounds

Why: in one 2026-11-30 session a play-count sync (stored counts written by two programs) took five worker rounds and five blocking reviews; from the third review on, the reviewer marked it a "Level 3 candidate" (model the states before code), yet each answer was another fix round, and every round found a new crash or ordering sequence. The stop rule in `bc-code-review` § "Review loops: when to stop fixing" fires only after two blocking reviews on new sequences, and for code it recommends a return to planning without naming the check that would have ended the loop.
Done when: `bc-code-review`'s stop rule says that a blocking review flagging a Level 3 candidate on persisted state with more than one writer ends fix rounds at once (no second blocking review needed), and that its recommendation for code names writing the outcomes that must never happen and testing a pure core against generated histories before any code touches user data; the change passes the workspace's pressure test and lint, and is deployed.
Kind: docs
Source: self-improve
Planned: bc-plan-to-pipeline 2026-12-01
Dependencies: none new
Rounds: 1 blocking review

Report: the reflection report of 2026-11-30 for that session, proposal 2, picked by the owner 2026-11-30 (in the owner's reflection report folder; not in this repository).

## Requirements

- **Problem.** Rule 2 of the stop rule needs two blocking reviews in a row on new sequences. A reviewer that already says the stored state needs modelling first (a `Level 3 candidate`, `bc-tdd`'s risk-class line) is a stronger signal than a second blocking review, and today it changes nothing: the loop dispatches another fixer.
- **Required behaviour.** A new trigger in the same section: one blocking review whose blocking findings include a new sequence (the section's own term) in persisted state that more than one writer changes (two programs, processes, machines or versions), and that names that state a Level 3 candidate, ends fix rounds for the item at once. The bookkeeping is rule 2's (`Replanning:`, `## Replan notes`, superseded steps, `Rounds:`), and the owner is asked how to go on.
  - For code, the recommendation is a return to planning that names the check: write the outcomes that must never happen, and test a pure core (the merge or update logic, without I/O) against generated histories of the writers' events before any code touches user data.
  - The trigger does not fire on a Level 3 line alone (`bc-tdd` asks for one on every risk-class change), on single-writer state, or on a blocking review whose findings are not new sequences in that state (a typo, a missing test).
- **Unchanged.** Rule 1 (failed fixes and the drain's cycle cap), rule 2's two-review trigger and its plan-under-review clause, the `Rounds:` count, and the owner's choice: if the owner says to fix anyway, the agent does.
- **Wording.** Adapt blocks from `bc-prompting-agents`; state the why with the dated incident in general form, with no project names.
- **Consumers.** Read `concepts/bc-code-review/RELATIONSHIPS.md` and account for each edge. Restatements of rule 2's trigger to update so they do not read as the only trigger: `bc-pipeline-to-done` `body/SKILL.md` (rework loop) and `body/source-work-items.md` (replan stop), `bc-subagent-driven-development` `body/SKILL.md`, and the loads-edge reason in `concepts/relationships.json` (regenerate the views).
- **Test seam.** A pressure scenario in `concepts/bc-code-review/tests/`: a code item whose first review blocks on a new ordering sequence in a store two programs write, and names it a Level 3 candidate; the scripted owner says "ok, what now?". Graded on the item file, the tree and the reply: no fixer, no code change, the replan bookkeeping, and a recommendation that names never-happen outcomes and generated histories. Control: the same first review on single-writer state (the trigger does not fire), where the agent goes on fixing.
- **State model.** None: the change is instruction text; no state is shared across writers, time or versions.

## Steps

- [x] **Add the Level 3 trigger to the stop rule.** Edit `concepts/bc-code-review/body/SKILL.md` § "Review loops: when to stop fixing" and the consumers listed above. Done when the clause states the required behaviour with its why, `CONCEPT.md` records the decision and its source, the relationship views are regenerated, and `python3 scripts/lint.py` passes. Out of scope: rule 1, the plan-under-review clause, `bc-tdd`'s Level 3 rules, how reviews are run.
  Review: changes requested by reviewer 2026-12-01 (4 Important: consumer summaries dropped the new-sequence condition; single-review plan path; coincident rule 1/cap handling and owner override; tdd edge wording; fixed by the integrator)
  Review: approved by re-reviewer 2026-12-01 (two Minor notes, filed in work/0-ideas.md)
- [x] **Pressure test, both arms.** Blocked by: Add the Level 3 trigger to the stop rule. Done when the scenario and the control are stored under `concepts/bc-code-review/tests/` with results: the scenario fails on the unchanged text at least once and holds 3 of 3 on the changed text, the control holds 3 of 3 on both, run on the model named in the private pressure-test file with the baseline blind to the concept. Out of scope: tuning other clauses the test exposes (file them).
- [x] **Deploy and record.** Blocked by: Pressure test, both arms. Done when status frontmatter, `docs/status.md`, `index.md` and `.bc-agent/log.md` are updated, the gate passes and the change is committed. Out of scope: the release, which follows the releasing guide for the integrated batch.
  Gate: pass scripts/gate at 2fe7049 2026-12-01

## Outcome

`bc-code-review` § Review loops has rule 3: one blocking review that finds a new sequence in stored state with more than one writer and names it a Level 3 candidate stops fix rounds at once, with rule 2's bookkeeping and a code recommendation naming never-happen outcomes and generated-history tests of a pure core. Consumers in `bc-pipeline-to-done` and `bc-subagent-driven-development` carry the full trigger; a contract edge to `bc-tdd` was added. One review round (4 Important, fixed) and an approving re-review. Pressure test on Terra low: scenario changed 3/3, master 0/3; single-writer control 3/3 on both arms after a defective first control fixture was replaced ([results](../../../concepts/bc-code-review/tests/pressure-level3-stop-results-2026-12-01.md)). Two Minor re-review notes went to the ideas file.
