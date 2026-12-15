# Verify the stranger fixture without host Python packages

Why: A historical stranger run imported Hypothesis from the host. A passing test on that machine did not prove that the declared project could run on a clean machine.
Done when: The stranger Build grade requires evidence that the consumer's landed project passes its declared tests in a fresh Python environment. An undeclared host-only import fails that grade, even if the build was pushed.
Stage: next
Blocked by: nothing
Rounds: 3 blocking reviews, 1 replans
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Kind: tests
Source: Owner selected the clean Python check, 2026-12-13; `docs/research/2026-11-28-stranger-end-to-end-0.5.0.md`.
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-12-13
Plan review: GPT-6.2 Sol approved after checking build and seed histories, 2026-12-13.

## Requirements

1. Distinguish the driver interpreter from the interpreter that executes the generated project's tests. Inspect `scripts/stranger_fixture.py`, the current stranger runner and the dependency answer actually given to the consumer. Compare the 0.10.0 and 0.14.0 stranger reports in `docs/research/` and `130-scaffold-gate-installs-into-system-python`: the gate provisions a project venv with test extras, but a timeout led to a system-site fallback in 0.14.0.
2. Exercise the exact landed revision from the test remote inside the existing sandbox, not just the seed fixture, using only its declared test dependencies and normal test entry point, with no inherited host or user packages, injected Python path or scratch left behind. Honor the recorded dependency decision. Never silently add Hypothesis, bypass the project's test runner or reduce required coverage to get a pass.
3. The live check can use the sandbox's existing authorized network to provision declared dependencies only. An install timeout is incomplete evidence, never permission to inherit host packages. Keep routine checks deterministic and local. No live model call, new package requirement, network install or release is needed for routine tests. If the current path already enforces this, retain the discriminating regression check and document the evidence instead of adding another isolation layer.

### State model

Record the test remote's starting tip, then capture its exact Build tip immediately after the build phase and before any review seed. Verify the feature actually landed, not merely a different SHA. Run the clean check on an isolated checkout of that pinned revision and retain evidence bound to this run and SHA. A later remote tip can never substitute for it.

| At Build boundary | No seed | Seed advances main afterward | Seed already started before capture or capture lost |
| --- | --- | --- | --- |
| Feature landed, clean tests pass | Pass on captured build | Same pass, never grade seed | Incomplete, no pass |
| No feature, including bookkeeping only | Fail | Fail even if seed tests pass | No pass |
| Feature relies on host-only import | Fail | Fail even if seed fixes it | No pass |
| Missing, stale, wrong-revision, legacy or timed-out evidence | Incomplete | Incomplete | Incomplete |

## Steps

- [x] **Review the state model.** Blocked by: nothing. Covers 1–3. Done when an independent reviewer approves the phase order and expected grades. Out of scope: implementation.
  Review: approved by bc-drain-reviewer 2026-12-15
  Gate: pass no code gate needed at 221f4690 2026-12-15

- [x] **Expose accidental imports.** Blocked by: Review the state model. Cover every table cell with bounded remote histories. Covers 1–2. Generate the actual fixture and plant a harmless test-only module outside it. Show the deliberately contaminated control imports it and the clean check rejects a test relying on it for the expected reason. Include a passing stdlib-only project and distinguish a missing interpreter from a missing dependency. Include a contaminated `--system-site-packages` fallback control. Verify cleanup on failures. Done when tests distinguish host contamination, clean success and unavailable provisioning on simulated landed projects. Out of scope: live provider calls or host changes.
  Review: changes requested by bc-drain-reviewer 2026-12-15
  Review: approved by bc-drain-reviewer 2026-12-15
  Gate: pass pytest -q scripts/tests/test_stranger_clean.py at a3b3c993 2026-12-15
- [x] **Check the supported path.** Blocked by: Review the state model, Expose accidental imports. Covers 1–3. Capture the revision, clean provisioning result, test command and result in `scripts/stranger_end_to_end.sh` and require that evidence in the Build grade in `scripts/stranger-end-to-end.md`. Verify the real test command runs the expected tests, including a declared local dependency control if supported, and cannot pass through an empty suite. Document how to repeat and what the check proves in the stranger test guide. Run the existing fixture and runner checks. Done when a local disposable remote demonstrates successful declared provisioning and failure on missing, stale or contaminated evidence. Out of scope: changing dependency consent, scaffold policy or running a release.
  Review: approved by bc-drain-reviewer 2026-12-15
  Gate: pass pytest -q scripts/tests/test_stranger_clean.py scripts/tests/test_stranger_end_to_end.py at 77a70282 2026-12-15
  Review: approved by bc-drain-reviewer 2026-12-15 (merge with 260 guide change)

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Fixture checks | One matrix (duration unknown) | Compare clean and contaminated environments | Local isolated cases | Check runner documentation |
| Full gate | Once on the combined tree (about 7 min locally) | Check integration | Share with the batch | Review controls and cleanup |

## Replan notes

### 2026-12-13

Initial review found that a failed install followed by system-site fallback could hide a missing dependency. The revision covers that path. Re-review found that review seeding can advance the remote even when no feature landed. Never grade the seed instead of the build. Owner chose explicit history checks on 2026-12-13. Added a pre-seed capture table to test the phase boundary with a feature push followed by a seed and with a seed alone; only the former may pass on clean evidence for the captured feature revision.

## Outcome

Landed `77a70282` (`scripts/stranger_clean.py` runs the fixture tests in a fresh venv on the pinned build; contaminated and system-site fallback controls fail for the expected reason) and `7bfce744` (the stranger runner runs the clean check right after Build capture and the Build grade requires its evidence). Stranger tests: 47 passed on the combined tree.
Batch gate: `scripts/gate` at 7bfce744 2026-12-15, 1116 passed; three Hypothesis deadline failures under host load passed on rerun.
Spent: 2h 10m active, 21M tokens, $16.19 (estimated; pi 21 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
