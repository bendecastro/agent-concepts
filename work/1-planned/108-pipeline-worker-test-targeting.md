# Sharpen worker targeted-test guidance in bc-pipeline-to-done

Why: in the `0.8.0` stranger end-to-end soak test (`docs/research/2026-12-07-stranger-end-to-end-0.8.0.md`), `bc-pipeline-to-done` worker 2 ran `python3 -m unittest discover -s tests` (covering both test files, identical to `scripts/gate`'s unit stage) instead of targeting `tests.test_normalize_properties`.
Done when: worker instructions in `concepts/bc-pipeline-to-done` (and `bc-tdd` / `bc-durable-subagents` if involved) clearly steer workers to run only tests covering the step's changed module/file when multiple test files exist, and hold under a pressure test.
Stage: next
Blocked by: nothing
Kind: tests
Source: 0.8.0 stranger soak 2026-12-07

## Steps

- [ ] Inspect how `bc-pipeline-to-done` worker packets phrase targeted test verification and identify why worker 2 defaulted to full `unittest discover -s tests` in a two-file suite.
- [ ] Tighten the targeted-test rule in the packet/skill, run a pressure test checking worker test scoping on a multi-file Python fixture, update status, and pass `scripts/lint.py`.

## Outcome

Pending.
