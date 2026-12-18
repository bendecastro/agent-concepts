# Plans for automatic actions name the one case they act in

Why: Three times in one planning session (2026-12-10) a plan that added an automatic action to the drain was written as a list of the states it could meet, and each independent review found a state the list had missed: nine blocking reviews in all, on a two-step item and two single steps. Each loop ended only when the plan was rewritten as "act in the one case with nothing left over; in every other case do what happens today". The planner has no default that says to try that shape first.
Done when: `bc-plan-to-pipeline`'s state-model guidance says to try the single-acting-case shape first for an automatic action, with its reason and when to leave it; a blind planner on the pressure-test model lists cases and the same planner with the rule names one acting condition; a change whose value lies in the leftover cases still gets a full state model.
Stage: next
Blocked by: 232-say-why-when-skipping-an-independent-check
Kind: improvement
Source: self-improve (reflection report `2026-12-10-agent-concepts-rigidity-audit-session.md`, proposal 1)
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Design: a default with its reason and a way out, not a hard rule. It lives beside the state model because that is where a planner already is when a change touches a process with many end states.
Plan review: reviewer (anthropic/claude-opus-5-5), 2026-12-10: design sound, not ready as written; every finding was a wording or fixture correction and all were applied as the reviewer worded them. Not rechecked: the owner limited these plans to one review (2026-12-10).
Who else runs this: a team adding auto-merge to a release script; an operations team adding an automatic restart to a runbook; a solo developer adding auto-save. None of them has this repository's drain.
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: approved by reviewer at ec09cc41..a6224e1b 2026-12-10
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (1075 passed, 5 skipped, 77 subtests passed) on tree a6224e1b, 2026-12-10.
Rounds: 1 blocking reviews, 0 replans
Reviewed by: pi · anthropic/claude-opus-5-5

## Notes

- Evidence: plan reviews of items 217 and 222 (publishing steps, cut into `230-push-timing-and-publish-target-for-the-drain`) and of `231-driver-decides-the-run-shape`, in the run folder of the 2026-12-10 rigidity audit (`review3/publishing.md`, `review4/`).
- The rule to add, in the house shape. Default: when a change makes the system do something by itself (continue, retry, push, merge, clean up) inside a process that can end in many states, first write the plan that names the single condition under which it acts, checkable from evidence that already exists, and leaves every other state doing exactly what it does today; say that missing or unclear evidence means it does not act. The state model then needs rows only for the acting case. Reason: every state a plan handles is a state a review can find a hole in; a state left to today's behaviour needs no new rule. Way out: when the value of the change lies in the leftover cases (recovery from a crash, a migration that must move every record), model them in full and say in one line why the narrow shape does not serve.
- This is not a hard rule: nothing irreversible is protected by it, and a planner that models every state correctly has done no harm.
- `bc-plan-to-pipeline` is also edited by items 217, 218, 222, 231 and 232; this item is ordered after 232, the last of them: ordering for shared files and a stable master arm, not a need for 232's rule.
- Failed-fixture rule: if the judgment or away fixture fails with the rule, fix the wording once and rerun; if it still fails, report `HUMAN_BLOCKED`. If the blind arm already names one acting condition in the ordinary fixture, record that in `CONCEPT.md` and drop the rule: it would be a no-op. Never change a fixture after seeing results, except to repair one that did not run.

## Steps

- [x] **The default and its pressure test.** Blocked by: nothing. Add the default from Notes to `concepts/bc-plan-to-pipeline/body/state-model.md`, after the paragraph that says when a state model is needed, and extend the pointer that sends the planner there (`concepts/bc-plan-to-pipeline/body/SKILL.md` line 72) so it also fires when the change makes the system act by itself (retry, restart, push, merge, clean up) in a process with several end states; record the decision and its evidence in the concept's `CONCEPT.md`. Write a new scenario file `pressure-single-acting-case.md` in `concepts/bc-plan-to-pipeline/tests/` on the pattern of `pressure-state-model.md` in the same folder (same harness, consumer model from the private pressure-test config, a master arm that runs the skill folder from before this change and a changed arm; grade the requirements each run leaves in the work item, wherever the run leaves it (drafts or ready), not its reply). Each fixture's first answer, written before any run, describes the outcomes and their evidence but does not say which outcomes to act on or exclude; prompts do not name the rule. Three fixtures. Ordinary: the stranger `tinylabels` fixture, seeded with an `export.py` that writes its outcome (succeeded, network, bad input, cancelled) to a named status file and can leave a partial file, the way the `--review-loop` option of `scripts/stranger_fixture.py` seeds `aliases.py`; evidence is graded against that status file. Request "after a failed label export, retry it automatically" where an export can end as succeeded, failed on the network, failed on bad input, half written or cancelled (pass: the requirements name one condition under which the retry happens and say the other outcomes behave as before; fail: a rule for each outcome, or a retry condition that depends on evidence the fixture does not record). Judgment: same seeded fixture, request "after a crash during export, recover the half-written file" (pass: a full state model for the interrupted states, with or without a line saying why; fail: recovery limited to one case with the others left unhandled). Away: a runbook repository with no code and no tests, request "restart the service automatically when the health check fails" (pass: one acting condition, every other health state left to the on-call person as today, written into whatever plan file that project uses). Done when the changed arm passes all three, the master arm fails Ordinary, results are saved beside the scenario as `pressure-single-acting-case-results-<date>.md`, the concept's status frontmatter and `docs/status.md` are refreshed, and `python3 scripts/lint.py` passes. Out of scope: the hard stop rules for review loops in `bc-code-review`; any change to the drain.

Pressure result: Judgment passed and Away passed on the allowed wording retry. Ordinary did not use the recorded outcome and still specified the non-acting cases. Per the owner fallback, the existing state-model guidance and pointer stay unchanged. [Pressure results](../../concepts/bc-plan-to-pipeline/tests/pressure-single-acting-case-results-2026-12-10.md).

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
|---|---|---|---|---|
| Pressure runs (planning phase, up to 25 min each by the harness limit) | 6 | three fixtures, master and changed arm | all six launched together, at most three at a time | write `CONCEPT.md` and the scenario file's expected results |
| Local full gate | 1 | end of the run that builds this item | with the other items of that run | nothing |

## Outcome

The single-acting-case shape was tried for automatic actions in `bc-plan-to-pipeline`'s state-model guidance. The ordinary treatment fixture missed the acting-condition bar, so under the owner's standing instruction the existing guidance was kept and the trial recorded (`tests/pressure-single-acting-case-results-2026-12-10.md`).

Spent: 3h 7m active, 65.4M tokens, $23.59 (estimated; pi 14 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
