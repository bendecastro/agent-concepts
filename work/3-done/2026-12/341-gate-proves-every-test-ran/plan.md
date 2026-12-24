# The full gate proves every test ran and reports a slowdown

Why: A passing command concealed omitted files and even an empty test list. A separate change added about eight minutes to a gate before the owner saw its cost.
Done when: Setup produces a full gate that checks the expected tests against actual execution, and a reviewer catches both omissions without rerunning the suite. A successful full gate warns on a large jump from the last successful full run that saved its time, without dirtying the tree or changing the verdict. The generated gate checks and paired pressure rows in requirements pass.
Stage: next
Rounds: 1 blocking reviews, 0 replans
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Blocked by: nothing
Kind: feature
Source: bc-draft-to-ready
Who else runs this: a browser extension detects a missing file in a split run; a Python service using a single runner detects a filtered case and sees when database setup makes the gate much slower.
Planned: bc-draft-to-ready 2026-12-24
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra:medium
Weight: two false greens and a large unnoticed slowdown → runner-specific proof at setup and review, one disposable duration in the generated gate
Plan review: approved by re-reviewer (pi · openai-codex/gpt-6.3-astra:medium) 2026-12-24, second check, after a reviewer (GPT-6.3 Astra medium); all blocking findings closed
Settled:
- From `335-test-audit-asks-why-a-check-is-slow`, owner 2026-12-24: “Gate setup and review (`bc-setup-project`, `bc-code-review`): compare the tests that ran with the full list.” “Growth: a full gate reports when it gets much slower than before.” See that item’s Evidence and limits; no dependency on its audit comparison.

[Requirements, state model, tests and records](requirements.md)

## Steps

- [x] 1. **Review the state model.** Blocked by: nothing. Files: `requirements.md` § State model. Test first: a fresh independent reviewer tries to produce a false pass, an ambiguous previous time or a changed verdict by varying the order of the listed events, including old and new writers. Done when: reviewer approves the table after any fixes. Out of scope: implementation or approval by the planner.
  Review: approved by bc-drain-reviewer 2026-12-24
  Gate: pass no code gate needed at 2e0a3cb3 2026-12-24

- [x] 2. **Prove the full test list ran.** Blocked by: Review the state model. Files: `concepts/bc-setup-project/body/scaffold.py` (`VISIBLE_VALIDATION`, `GATE_SCRIPT` comment), `concepts/bc-setup-project/body/SKILL.md` step 7, `concepts/bc-code-review/body/SKILL.md`, both concepts’ test scenarios and § Records. Test to see fail first: setup and review with the old texts on the partial and empty runs in § Proof tests; inspect the installed gate and review findings. Done when: the same inputs meet both Proof tests rows with the proof candidate (Growth adoption belongs to the next step); `concepts/bc-setup-project/tests/test_visible_layout.py` and `concepts/bc-setup-project/tests/test_python_gate.py` pass and lint reports zero errors. Out of scope: time comparisons, changing this repository’s gate or creating a shared runner.
  Review: approved by bc-drain-reviewer (spec) 2026-12-24
  Review: approved by bc-drain-reviewer (standards) 2026-12-24
  Gate: pass python3 scripts/lint.py and the step's test files at 74358f5e 2026-12-24

- [x] 3. **Report a jump in full-gate time.** Blocked by: Review the state model; Prove the full test list ran. Files: `concepts/bc-setup-project/body/scaffold.py` (`GATE_SCRIPT`, `VISIBLE_VALIDATION`), `concepts/bc-setup-project/tests/test_visible_layout.py`, § Records. Test to see fail first: generated passing full run leaves no baseline today; then watch each § Growth tests invariant fail before implementing that behaviour. Done when: generated gate behaviour and adoption rows pass, including the comparison failure path from step 2 preserving the last good time; lint reports zero errors and the integrated gate passes. Out of scope: stage history, a budget failure or automatic migration.
  Review: changes requested by bc-drain-reviewer (standards) 2026-12-24, 1 important and 1 minor finding, fixed
  Review: approved by bc-drain-reviewer (spec) 2026-12-24
  Review: approved by bc-drain-reviewer (standards) 2026-12-24, second review
  Gate: pass python3 scripts/lint.py and the step's test files at d4f0018e 2026-12-24
  Gate: pass scripts/gate at 94e91f35 (2024 passed, 16 skipped) 2026-12-24

## Notes

The second build step needs the first’s proof failure as a control and edits the same template. The growth step needs one more setup run per fixture on the combined text; review each build step before it lands and share the integrated gate. This changes a review skill used on this work: freeze the grading cases first; verify the artifacts independently of the changed instructions. `331-record-plan-and-build-drivers` also edits `scaffold.py` (attribution and `WORK_ITEM`) and appends to `MIGRATIONS.md`; no interface dependency. Merge both entries and rerun layout tests, not an ordering blocker. Agent choice: leave the broader run-record idea in `work/0-ideas.md`; only the last duration is needed here.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Review round, 1–3 min each | 3 | The model, then each build step before it lands | Setup and review rules together | Prepare fixture inputs, then check evidence labels |
| Worker build with pressure tests, 6–19 min each | 1 | Same gate template and fixtures | Both build steps | Trace sibling setup migrations |
| Pressure tests, under 3 min 23 s for five dry runs | 14 | Two fixtures × setup and review: once on the old texts, twice on the new; plus one combined setup run per fixture for Growth adoption | Batch each arm; exercise all mutations on each product | Check generated gate results |
| Local full gate, about 7 min | 1 | Driver on integrated tree | Both steps and compatible items | Check result citations |

## Outcome

A generated full gate fails when a listed test file did not run, and warns when a passing run takes at least 60 seconds and 25% longer than the last one; reviewers look for both (`bdd43606` is the last step). Full gate at `94e91f35`: 2024 passed, 16 skipped.

Spent: 10h 12m active, 115.6M tokens, $116.61 (estimated; pi 88 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
