# Fail fast in stranger soak on provider quota or rate-limit errors

Why: during the `0.8.0` stranger end-to-end soak, both a Codex usage-limit failure in `setup` and an Anthropic `429 rate_limit_error` on turn 1 continued through `plan`, `build` (~20 minutes waiting out timeouts), and `review` and exited `0`, wasting ~48 minutes across two dead runs.
Done when: `scripts/stranger_rpc_driver.py` exits `4` immediately when a turn settles with `stopReason: "error"`, `scripts/stranger_end_to_end.sh` aborts remaining phases with non-zero exit while preserving `logs/` and `system-prompts/` in `$EVIDENCE`, and unit tests in `scripts/tests/test_stranger_rpc_driver.py` verify fail-fast behavior.
Stage: next
Blocked by: nothing
Kind: bug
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

- In `scripts/stranger_rpc_driver.py`:
  - Track the latest assistant `message_end` event's `stopReason` and `errorMessage` (clearing error state on any subsequent non-error assistant `message_end`).
  - When `agent_settled` arrives while `stopReason == "error"`, do NOT wait out `quiet` or send scripted answers/follow-ups: print `[<phase>] fatal error: <errorMessage>`, write `final.txt`, close stdin and shut down Pi cleanly, and return/exit with exit code `4`.
  - Also exit non-zero (`4`) if Pi terminates unexpectedly with a non-zero exit code before completing cleanly.
- In `scripts/stranger_end_to_end.sh`:
  - Check each `rpc_driver.py` invocation's exit code directly (stop masking failures with `|| echo ...`).
  - On non-zero driver exit (especially `4` for fatal provider/quota error), print `[<phase>] aborted (exit <code>)` and exit `4` immediately without starting remaining phases.
  - Move system-prompt extraction into `cleanup()` (run on `EXIT` trap) so aborted runs still copy `logs/` and `system-prompts/` into `$EVIDENCE`.

Test seam: Level 1 unit tests in `scripts/tests/test_stranger_rpc_driver.py` using fake-pi scripts emitting `stopReason: "error"` (e.g., Codex usage limit and HTTP `429 rate_limit_error`) asserting immediate exit code `4`, `final.txt` capture, and zero scripted answers sent, plus existing regression tests confirming normal completed turns still exit `0`.

## Steps

- [x] Update `scripts/stranger_rpc_driver.py` to detect settled `stopReason: "error"` (and non-zero child exits) and exit `4` immediately, and update `scripts/stranger_end_to_end.sh` to abort on phase failure while still extracting `system-prompts/` in `cleanup()`.
  Done when: fatal errors stop the phase without waiting `quiet` or launching subsequent phases, `bash -n scripts/stranger_end_to_end.sh` passes, and `cleanup()` still populates `logs/` and `system-prompts/`.
  Out of scope: running a live 30-minute npm soak or modifying `scripts/stranger_fixture.py`.
- [x] Add Level 1 tests in `scripts/tests/test_stranger_rpc_driver.py` covering Codex usage-limit and HTTP 429 `stopReason: "error"` fail-fast behavior plus normal exit `0`, and run `pytest` plus `scripts/lint.py`.
  Blocked by: Update `scripts/stranger_rpc_driver.py` to detect settled `stopReason: "error"` (and non-zero child exits) and exit `4` immediately, and update `scripts/stranger_end_to_end.sh` to abort on phase failure while still extracting `system-prompts/` in `cleanup()`.
  Done when: `python3 -m pytest -q scripts/tests/test_stranger_rpc_driver.py` passes (new tests fail before the change and pass after) and `python3 scripts/lint.py` exits 0.
  Out of scope: adding retry/backoff logic inside `stranger_rpc_driver.py`.

## Outcome

`scripts/stranger_rpc_driver.py` exits 4 on a settled `stopReason: "error"` or a non-zero child exit, and `stranger_end_to_end.sh` aborts the remaining phases while `cleanup()` still saves logs and system prompts; tests in `scripts/tests/test_stranger_rpc_driver.py` cover usage-limit and HTTP 429 errors.
