# Sharpen worker targeted-test guidance in bc-pipeline-to-done

Why: in the `0.8.0` stranger end-to-end soak test (`docs/research/2026-12-07-stranger-end-to-end-0.8.0.md`), `bc-pipeline-to-done` worker 2 ran `python3 -m unittest discover -s tests` (covering both test files, identical to `scripts/gate`'s unit stage) instead of targeting `tests.test_normalize_properties`.
Done when: `concepts/bc-pipeline-to-done` worker instructions explicitly forbid directory-wide discovery (`unittest discover -s tests`, bare `pytest`, `scripts/gate`) when running targeted verification, show exact targeted forms (`python3 -m unittest tests.<module>`, `pytest <test-file>`), and pass a pressure test on a multi-file Python fixture.
Stage: next
Blocked by: nothing
Kind: tests
Source: 0.8.0 stranger soak 2026-12-07
Planned: bc-plan-to-pipeline 2026-12-07
Dependencies: none new
Ready for agent: yes

## Requirements

- Read `concepts/bc-pipeline-to-done/RELATIONSHIPS.md` first and check interactions with `bc-tdd`, `bc-durable-subagents`, and `agent-kernel`.
- Tighten targeted-test guidance in `concepts/bc-pipeline-to-done/body/execute-issue.md` (Worker Build contract) and `concepts/bc-pipeline-to-done/body/agents/bc-drain-worker.md`:
  - State explicitly that when a test suite contains multiple test files/modules, targeted validation runs ONLY the test file/module/test-ID exercising the step's changed code (e.g., `python3 -m unittest tests.<test_module>` or `pytest path/to/test_file.py`).
  - Explicitly forbid directory-wide discovery (`python3 -m unittest discover`, bare `pytest`, or `scripts/gate`) inside a worker's step verification, except when a prior step's contract or deleted/renamed public symbol requires a named reference search (`execute-issue.md` broken-caller search).

Test seam: pressure test per `AGENTS.md § Test` (`concepts/bc-pipeline-to-done/tests/`, configured pressure-test model or its `pressure-test.json` fallback when Codex quota is exhausted) comparing pre-change vs changed worker instructions (3 runs each) via `scripts/pi_sandbox.py` on a two-test-file Python fixture (`tests/test_labels.py` + `tests/test_normalize_properties.py`) where the step adds/edits only property tests; grade from actual bash commands in the transcript (`tests.test_normalize_properties` run cleanly without `unittest discover` or running `test_labels.py`).

## Steps

- [ ] Read `concepts/bc-pipeline-to-done/RELATIONSHIPS.md` and tighten the targeted-test guidance in `concepts/bc-pipeline-to-done/body/execute-issue.md` and `concepts/bc-pipeline-to-done/body/agents/bc-drain-worker.md`.
  Done when: worker instructions name exact targeted commands and disallow directory-wide discovery when multiple test files exist, and `python3 scripts/lint.py` exits 0.
  Out of scope: modifying `scripts/stranger_fixture.py`, `scripts/stranger-end-to-end.md`, or `agent-kernel`.
- [ ] Run the pre-change vs changed worker pressure test via `scripts/pi_sandbox.py`, file dated results in `concepts/bc-pipeline-to-done/tests/`, update `CONCEPT.md` frontmatter and `docs/status.md`, deploy symlinks, and pass `scripts/lint.py`.
  Blocked by: Read `concepts/bc-pipeline-to-done/RELATIONSHIPS.md` and tighten the targeted-test guidance in `concepts/bc-pipeline-to-done/body/execute-issue.md` and `concepts/bc-pipeline-to-done/body/agents/bc-drain-worker.md`.
  Done when: changed worker runs only the targeted test file/module 3/3 vs pre-change running `unittest discover` (or failing scoping), `docs/status.md` is refreshed, and `scripts/lint.py` exits 0.
  Out of scope: running a full 30-minute stranger end-to-end soak.

## Outcome

Pending.
