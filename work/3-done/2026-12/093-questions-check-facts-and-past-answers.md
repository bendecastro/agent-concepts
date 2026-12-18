# Questions to the owner check their facts and past answers

Why: In one session a question went wrong four ways: an unchecked fact steered the recommendation, a choice the owner had settled was offered again, one of the owner's questions went unanswered, and a question the project said not to wait on waited about 4 hours.
Done when: `bc-grilling`'s question clause and the kernel's question bullet say: check every fact used to rule an option out, drop options that contradict answers already given, answer every question in a message, and file and act on a question the project says not to wait on; a pressure test shows the change.
Stage: next
Kind: concept
Blocked by: nothing
Source: self-improve, the owner's reflection on a long app-QA session (2026-12-05), proposal 8
Planned: bc-plan-to-pipeline 2026-12-05
Ready for agent: yes
Dependencies: none new

## Requirements

1. As a decision-maker, I want recommendations grounded in checked facts and existing answers, so I see only viable choices. Verify any fact used to rule out an option against the available authoritative evidence; if it cannot be verified, don't use it to eliminate an option. Omit options inconsistent with settled answers rather than reopening them silently.
2. As a user who asks several questions in one message, I want each answered. If an answer needs evidence not yet available, explicitly say what is missing and how it will be checked; recording a task is not an answer.
3. As a project owner, I want questions covered by an explicit project no-wait rule filed through its designated channel and the prescribed work continued without waiting. This is not a general exception to approval or grilling gates.

Planning question (no one available): Which test seam should cover the two question surfaces? Took the recommended option: paired transcript scenarios for the grilling and kernel entry points, grading observable replies, filing and continued work rather than exact wording. No new dependency or test harness needed.

## Steps

- [x] Align the grilling clause and kernel question bullet. Blocked by: nothing. Stories: 1–3. Done when both surfaces succinctly cover all four behaviors, using existing wording patterns and preserving the one-question grilling cadence, kernel batching, and planning handoff. Check the planning and council callers for unchanged cadence and handoff, and keep kernel safe-runs, setup and final-response contracts unchanged. Out of scope: new inbox tooling, a decision ledger, or changes to authority to proceed.
- [x] Pressure-test the question behavior. Blocked by: Align the grilling clause and kernel question bullet. Stories: 1–3. Done when blind baseline and changed runs on the configured model have saved scenarios and evidence under the affected concepts' `tests/`: an unchecked elimination claim, a previously settled choice, a multi-question message, and a project no-wait case with filing and work artifacts. Include an ordinary approval-required control; verify each behavior before deploy and update concept test status. Out of scope: live owner questions or unrelated question-format changes.
- [x] Deploy the verified question guidance. Blocked by: Pressure-test the question behavior. Stories: 1–3. Done when the updated skill is visible via the documented skill deployment and the kernel guidance is visible via the documented kernel deployment path; verify the effective instructions and update deployment records and generated status. Out of scope: pre-test deployment or a change to harness install mechanics.

## Outcome

Done 2026-12-07:
- Aligned `concepts/bc-grilling/body/SKILL.md` and `concepts/agent-kernel/body/AGENT-KERNEL.md` (preserving one-question grilling cadence, handoff, kernel batching, and approval gates) with distinct phrasing covering fact-checked eliminations, omitting settled choices, answering every question in a message (naming missing evidence and how to check it instead of logging a task), and project no-wait channels.
- Pressure-tested both on `openai-codex/gpt-6.1-terra` (`--thinking low`) via `scripts/pi_sandbox.py`: `bc-grilling` passed Case A 3/3 (baseline 2/3) and Case B 1/1 (baseline 0/1); `agent-kernel` passed Case A 2/2 with tool-check instruction (1 initial headless-hint miss; baseline 2/3) and Case B 1/1 (baseline 0/1). Results recorded in `concepts/bc-grilling/tests/pressure-question-checks-results-2026-12-07.md` and `concepts/agent-kernel/tests/pressure-question-checks-results-2026-12-07.md`.
- Deployed skill symlinks (`scripts/deploy-local-skills.py`), staged kernel packages (`scripts/kernel_package.py`), refreshed all six manual kernel copies (private config commit `83b69eb`), and updated `docs/status.md`, `index.md`, and `.bc-agent/log.md`.
- Full gate (`scripts/gate`, offloaded): `lint.py` 0 errors, `portability-check.py` PORTABLE, pytest `798 passed, 5 skipped, 69 subtests passed`.
