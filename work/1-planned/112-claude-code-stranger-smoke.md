# Add lightweight stranger end-to-end smoke test for Claude Code

Why: `scripts/fresh_install_test.py` checks installation across harnesses, while every behavioral soak and pressure test currently runs only on Pi, leaving Claude Code plugin, hook injection, and skill discovery untested against live behavioral turns.
Done when: an automated smoke test installs the Claude Code plugin/skills into an isolated fresh home, verifies kernel hook loading and skill discovery, runs one real behavioral turn (such as setup or review-loop stop), and files recorded evidence under `docs/research/`.
Stage: next
Blocked by: nothing
Kind: tests
Source: owner decision 5a 2026-11-27, session review 2026-12-07

## Steps

- [ ] Design and implement an isolated Claude Code fresh-home smoke harness (reusing `scripts/fresh_install_test.py` install steps and minimal sandboxed auth) checking kernel SessionStart hook injection, skill loading, and one single-phase behavioral turn.
- [ ] Run the Claude Code smoke test, file dated results under `docs/research/`, document any harness-specific drift found, and pass `scripts/lint.py`.

## Outcome

Pending.
