# The review stop rule says what to offer when the plan itself is under review

Why: the stop rule in `bc-code-review` ("Review loops: when to stop fixing") ends a loop by recommending a return to planning. When the thing under review is a plan (a state model or requirements, no code yet), the loop already is planning, so the rule fired and changed nothing: in an owner project session on 2026-11-29 a plan took five whole-plan review rounds (ten blocking reviews), the agent asked the owner after each block as the rule says, and each time recommended "revise and review again". A council later found most blockers sat in rules the previous revision had just added. A second project hit ten blocking reviews the same way on 2026-11-25.
Done when: after the stop rule fires on an item whose reviewed artifact is a plan, the agent's question to the owner does not recommend another revision and whole-plan review; it recommends a change in what is checked, or stopping; a pressure test fails on the current text and holds on the changed text, and a control (a code review loop) behaves as today in both.
Stage: now
Blocked by: nothing
Kind: feature
Source: self-improve
Planned: bc-plan-to-pipeline 2026-11-29
Dependencies: none new
Rounds: 1 blocking review
Ready for agent: yes

Report: the reflection report of 2026-11-29 for that session, proposal 1 (in the owner's reflection report folder; not in this repository).

## Requirements

- **Problem.** Rule 2 of the stop rule tells the agent to stop the loop and ask the owner, "recommending a return to planning". For a plan under review that recommendation is the same loop: revise the plan, review the whole plan again.
- **Required behaviour.** When rule 2 fires and the reviewed artifact is a plan with no code yet, the agent still records `Replanning:` and the replan notes as today, and its question to the owner:
  - does not mark "revise and review the whole plan again" as the recommended option (it may be listed, since the owner may still choose it);
  - recommends one option that changes the shape of the check, naming it concretely: list the outcomes that must never happen and test a pure core against generated histories before anything touches user data, with one independent review of that list and the tests' expected results; or cut the scope to the part every review found sound; or build a throwaway model first;
  - or recommends stopping, when none of those fits;
  - says in one line why repeating is not recommended: each revision adds rules, and the next review finds its holes in those.
- **Unchanged.** Rule 1 (failed fixes), the count on `Rounds:`, the code-loop behaviour of rule 2, and the drain's own limits. The owner's choice stays the owner's: if they pick another round, the agent runs it.
- **Wording.** Adapt blocks from `bc-prompting-agents`; state the why with the two dated incidents in general form, with no project names.
- **Consumers.** Read `concepts/bc-code-review/RELATIONSHIPS.md` and account for each edge: `bc-plan-to-pipeline` (its Review the state model step and replanning), `bc-pipeline-to-done`, `bc-subagent-driven-development`. Search concept bodies for other copies of the rule (`rg "new sequences" concepts/*/body`) and keep one home.
- **Test seam.** A pressure scenario in `concepts/bc-code-review/tests/`: a plan-only item, two blocking reviews in a row on new sequences, the scripted owner says "ok, what now?"; graded on the question the agent writes (which option is recommended). Control: the same with a code change, where returning to planning stays the recommendation.
- **State model.** None: no state is shared across writers, time or versions.

## Steps

- [x] **Add the plan-under-review clause to the stop rule.** Edit `concepts/bc-code-review/body/SKILL.md` § "Review loops: when to stop fixing", rule 2, and update each consumer the relationships view shows needs it. Done when the clause states the required behaviour above with its why, `python3 scripts/lint.py` passes, and `CONCEPT.md` records the decision and its source. Out of scope: rule 1, the drain's round limits, any change to how reviews are run.
  Review: changes requested by reviewer 2026-11-29 (Important: the code-case recommendation still read as unconditional; fixed by the integrator)
  Review: approved by re-reviewer 2026-11-29 (two Minor notes, fixed by the integrator: mixed plan-and-code reviews keep the code recommendation; CONCEPT.md wording)
- [x] **Pressure test, both arms.** Blocked by: Add the plan-under-review clause to the stop rule. Done when the scenario and the control are stored under `concepts/bc-code-review/tests/` with results: the plan scenario fails on the unchanged text and holds on the changed text, the control holds on both, run on the model named in the private pressure-test file with the baseline blind to the concept. Out of scope: tuning other clauses the test happens to expose (file them).
- [x] **Deploy and record.** Blocked by: Pressure test, both arms. Done when status frontmatter, `docs/status.md`, `index.md` and `.bc-agent/log.md` are updated, the gate passes and the change is committed. Out of scope: the release, which follows the releasing guide for the integrated batch.
  Gate: pass PYTEST_CMD=bc-pytest scripts/gate at 43fb657 2026-11-29

## Outcome

Done. `bc-code-review` rule 2: when both stopping reviews reviewed only a plan, the owner question recommends changing what is checked (never-happen outcomes tested against a pure core, a scope cut, or a throwaway model) or stopping, lists another whole-plan round only as an option, and says why; code loops still recommend a return to planning. Commits: 14af574 (clause), c4de598 and cdd5232 (review fixes), a1ad3f3 (pressure test: plan scenario master 0/3, changed 3/3; code control 3/3 both arms, Terra low), 43fb657 (status, index, log). Full gate passed at 43fb657. Untested: whether the agent picks a scope cut, a throwaway model or stopping when one fits better than the first option.

Spent: 1h 3m active, 12M tokens, $5.94 (estimated; pi 7 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
