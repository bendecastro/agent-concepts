# Fail fast in stranger soak on provider quota or rate-limit errors

Why: during the `0.8.0` stranger end-to-end soak, both a Codex usage-limit failure in `setup` and an Anthropic `429 rate_limit_error` on turn 1 continued through `plan`, `build` (~20 minutes waiting out timeouts), and `review` and exited `0`, wasting ~48 minutes across two dead runs.
Done when: `scripts/stranger_rpc_driver.py` detects fatal provider quota or rate-limit `stopReason: "error"` events and exits non-zero immediately, `scripts/stranger_end_to_end.sh` aborts remaining phases on failure instead of exiting `0`, and unit tests in `scripts/tests/test_stranger_rpc_driver.py` verify the fail-fast behavior.
Stage: next
Blocked by: nothing
Kind: bug
Source: 0.8.0 stranger soak 2026-12-07

## Steps

- [ ] Update `scripts/stranger_rpc_driver.py` and `scripts/stranger_end_to_end.sh` so fatal provider quota/rate-limit errors fail fast with a non-zero exit and stop running subsequent phases.
- [ ] Add unit tests in `scripts/tests/test_stranger_rpc_driver.py` covering quota and rate-limit error detection, and pass `scripts/lint.py`.

## Outcome

Pending.
