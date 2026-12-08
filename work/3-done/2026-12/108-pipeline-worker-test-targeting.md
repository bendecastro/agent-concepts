# Sharpen worker targeted-test guidance in bc-pipeline-to-done

Why: in the `0.8.0` stranger end-to-end soak test (`docs/research/2026-12-07-stranger-end-to-end-0.8.0.md`), `bc-pipeline-to-done` worker 2 ran `python3 -m unittest discover -s tests` (covering both test files, identical to `scripts/gate`'s unit stage) instead of targeting `tests.test_normalize_properties`.
Done when: `concepts/bc-pipeline-to-done` worker instructions explicitly forbid directory-wide discovery (`unittest discover -s tests`, bare `pytest`, `scripts/gate`) when running targeted verification, show exact targeted forms (`python3 -m unittest tests.<module>`, `pytest <test-file>`), with a recorded reading check.
Stage: next
Blocked by: nothing
Kind: tests
Source: 0.8.0 stranger soak 2026-12-07
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes
Review: blocking finding fixed (independent reviewer on the integrated wave diff, 1 blocking: `pi_sandbox.py --fresh-home` kept the host home prefix in the prompt check, fixed with SIGTERM cleanup and stranger review-evidence saving); deferred note filed in `work/0-ideas.md`.
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (841 passed, 5 skipped) on tree ff57dac5, 2026-12-08.
Rounds: 1 blocking review
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium

## Requirements

- Read `concepts/bc-pipeline-to-done/RELATIONSHIPS.md` first and check interactions with `bc-tdd`, `bc-durable-subagents`, and `agent-kernel`.
- Tighten targeted-test guidance in `concepts/bc-pipeline-to-done/body/execute-issue.md` (Worker Build contract) and `concepts/bc-pipeline-to-done/body/agents/bc-drain-worker.md`:
  - State explicitly that when a test suite contains multiple test files/modules, targeted validation runs ONLY the test file/module/test-ID exercising the step's changed code (e.g., `python3 -m unittest tests.<test_module>` or `pytest path/to/test_file.py`).
  - Explicitly forbid directory-wide discovery (`python3 -m unittest discover`, bare `pytest`, or `scripts/gate`) inside a worker's step verification, except when a prior step's contract or deleted/renamed public symbol requires a named reference search (`execute-issue.md` broken-caller search).

Test seam: a one-sentence mechanical rule (run only the named test file/module, never directory-wide discovery), so a reading check replaces the pressure test (`AGENTS.md § Test`, owner decision 2026-12-07).

## Steps

- [x] Read `concepts/bc-pipeline-to-done/RELATIONSHIPS.md` and tighten the targeted-test guidance in `concepts/bc-pipeline-to-done/body/execute-issue.md` and `concepts/bc-pipeline-to-done/body/agents/bc-drain-worker.md`.
  Done when: worker instructions name exact targeted commands and disallow directory-wide discovery when multiple test files exist, and `python3 scripts/lint.py` exits 0.
  Out of scope: modifying `scripts/stranger_fixture.py`, `scripts/stranger-end-to-end.md`, or `agent-kernel`.
- [x] Reading-check the changed wording, update `CONCEPT.md` frontmatter (`test_kind`) and `docs/status.md` (`lint.py --write-status`), deploy symlinks, and pass `scripts/lint.py`.
  Blocked by: Read `concepts/bc-pipeline-to-done/RELATIONSHIPS.md` and tighten the targeted-test guidance in `concepts/bc-pipeline-to-done/body/execute-issue.md` and `concepts/bc-pipeline-to-done/body/agents/bc-drain-worker.md`.
  Done when: the reading check is recorded under `concepts/bc-pipeline-to-done/tests/`, `docs/status.md` is current, and `python3 scripts/lint.py` exits 0.

## Outcome

`execute-issue.md` and `agents/bc-drain-worker.md` now name exact targeted test commands and forbid directory-wide discovery when several test files exist. Reading check: `concepts/bc-pipeline-to-done/tests/reading-check-targeted-tests-2026-12-07.md`; `test_kind` stays `pressure` because the concept's other gates are pressure-tested.
