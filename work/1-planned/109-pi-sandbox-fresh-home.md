# Add --fresh-home mode to scripts/pi_sandbox.py

Why: `scripts/pi_sandbox.py` masks only global instruction files and skill folders, so the host Pi agent directory's `settings.json` (role skill defaults), `agents/`, and inherited `PI_CODING_AGENT_DIR` still reach pressure-test consumers (`075-launch-skill-replaces-defaults` needed an outer fresh-HOME `bwrap` plus `env -i`).
Done when: `scripts/pi_sandbox.py` supports `--fresh-home` isolating Pi from host `settings.json`, `agents/`, and `PI_CODING_AGENT_DIR`, unit tests verify the isolation, and earlier subagent-launch scenarios are checked for contamination.
Stage: next
Blocked by: nothing
Kind: tests
Source: 075-launch-skill-replaces-defaults

## Steps

- [ ] Add `--fresh-home` to `scripts/pi_sandbox.py` (with unit tests in `scripts/tests/`) so consumers see only explicitly mounted/staged skills, roles, and auth without host `settings.json` or `agents/`.
- [ ] Audit existing subagent-launch pressure tests for host `settings.json`/`agents/` leakage and re-verify affected scenarios if needed.

## Outcome

Pending.
