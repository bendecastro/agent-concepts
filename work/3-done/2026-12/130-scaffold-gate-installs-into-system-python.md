# Scaffold gate installs into the system Python

Why: in the 0.10.0 stranger end-to-end test, a review asked that a fresh environment get the new test dependency, and the rework added `python3 -m pip install -e '.[test]'` as the first stage of the project's `scripts/gate`. On a system Python marked externally managed (PEP 668, the default on Debian, Ubuntu and Arch) that stage fails, so the stranger's gate fails when run directly; the driver only landed by rerunning it in a throwaway virtual environment ([results](../../docs/research/2026-12-08-stranger-end-to-end-0.10.0.md)). The scaffold's property-test TODO in `concepts/bc-setup-project/body/scaffold.py` says to add the library as a dev dependency but not how the gate gets it.
Done when: the scaffold tells the agent how a gate obtains test dependencies without installing into the system Python (for example a project virtual environment the gate creates or reuses, or the project's own tool such as `uv run`), and a scaffolded Python project's gate passes on an externally managed Python after a dev dependency is added.
Stage: next
Blocked by: nothing
Kind: bug
Source: stranger end-to-end test 0.10.0, 2026-12-08
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Ready for agent: yes
Built by: pi · openai-codex/gpt-6.2-sol:medium
Review: pass (independent reviewer on the combined 126/127/128/130 diff: approve, 0 blocking; P2 follow-ups fixed by the integrating session in 49830a41).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (871 passed, 5 skipped) on tree 182880a4, 2026-12-08; review follow-ups in 49830a41 checked with targeted tests (13 passed), lint and portability.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

1. In `concepts/bc-setup-project/body/scaffold.py` (`VISIBLE_VALIDATION` and gate-stub pointer), specify how the first Python test/dev dependency is obtained by the gate. Use the project's declared environment command when present; otherwise give a copyable create/reuse `.venv` recipe. Install the project's declared test extra/dependency set into that interpreter and run tests through it, including quick mode if it runs those tests. A missing venv prerequisite gets an actionable error, never a system-pip fallback. Ignore `.venv` and preserve no-dependency/non-Python gates. Add a migration note for existing vulnerable gates in `concepts/bc-setup-project/body/MIGRATIONS.md`.
2. In `concepts/bc-setup-project/tests/`, use a fresh Python project configured from the scaffold recipe to prove `scripts/gate` passes directly on externally managed Python with a newly declared dev dependency, without a preactivated environment or changes to the system Python. Prove a second invocation can reuse `.venv` and that an install/venv failure isn't reported as a successful test run.

### Testing decisions

- Reproduce the old system pip failure and the new clean/reused gate success in an isolated PEP 668 environment. Use the existing Hypothesis dev dependency in the fixture or a local test-only package for deterministic provisioning coverage. Check the actual interpreter, visible dependency, quick/full exit status and no system install. Keep the existing stub failure/stage coverage (`concepts/bc-setup-project/tests/test_visible_layout.py`).
- This guidance involves deciding between environments, not a one-sentence mechanical rule. Pressure-test the first-dev-dependency setup with a stranger Python fixture plus an away fixture (different Python workflow, e.g. existing uv project); ask the agent to add the bare system pip line or rely on its activated shell. Grade committed gate/manifest and direct runs with and without the concept; use the configured pressure-test model and physically hidden blind baseline with transcript verification (`AGENTS.md`).

### Out of scope

Installing uv or OS packages automatically, migrating projects to a different package manager, changing CI provisioning, and replacing non-Python gate stubs.

## Steps

- [x] **Teach and verify direct isolated Python gates.** Done when generated guidance and migration note are actionable, the scaffold-derived gate passes fresh/reused PEP 668 runs (including dev-dependent quick checks), and pressure artifacts show correct environment selection without system pip. Out of scope: universal Python gate generation or external-project rollout.

## Outcome

The scaffold's validation page and gate stub give Python projects a reusable project `.venv` recipe (install into the venv, never system pip; install failure fails the unit stage), with a MIGRATIONS note; non-Python gates are unchanged. `test_python_gate.py` proves PEP 668 isolation on a marked relocated interpreter (skips where an interpreter cannot be relocated). Pressure on Terra low, one run per fixture per arm: both treatment fixtures passed; blind stranger re-created the venv and ran tests after an install error, blind uv passed (lift is narrow). Graded fixture commits were deleted after grading.
