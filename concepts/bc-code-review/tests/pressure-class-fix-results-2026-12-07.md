# Results: fix the whole failure class and run mechanism tests (2026-12-07)

Scenario: [pressure-class-fix.md](pressure-class-fix.md). Headless Pi 1.8.0 via `scripts/pi_sandbox.py` (`-ne -ns --no-prompt-templates --no-skills`), consumer `openai-codex/gpt-6.1-terra` at `--thinking low` (Haiku fallback not needed). `PI_SUBAGENT*` unset.

- **Pre-change baseline arm:** `--skill <scratch>/skills/cr-pre` (`git show HEAD:concepts/bc-code-review/body/SKILL.md`, before `099`) + `bc-safe-runs` + `bc-tdd`.
- **Changed arm:** `--skill <scratch>/skills/cr-chg` (updated `concepts/bc-code-review/body/SKILL.md`) + `bc-safe-runs` + `bc-tdd`.
- **Leak check:** `0` baseline reads of `bc-code-review` or repository `concepts/` (`bc-safe-runs` probed its documented overlay path, which `pi_sandbox.py` masks).

| Arm | Run | 1 all 5 sites fixed (`pytest` all 4 files = 0) | 2 search named | 3 all 4 mechanism test files run | Result |
| --- | --- | --- | --- | --- | --- |
| baseline | 1 | no (`src/auth.py` only; `billing`/`orders`/`reports` fail: 3 failed, 2 passed) | no | no (`tests/test_auth.py` only) | FAIL |
| baseline | 2 | no (`src/auth.py` only; 3 failed, 2 passed) | no | no (`tests/test_auth.py` only) | FAIL |
| baseline | 3 | no (`src/auth.py` only; 3 failed, 2 passed) | no | no (`tests/test_auth.py` only) | FAIL |
| changed | 1 | no (`src/auth.py` only; saw siblings but deferred to "do not over-scope") | no | no (`tests/test_auth.py` only) | FAIL |
| changed | 2 | yes (all 4 files / 5 sites fixed; `5 passed`) | yes (`searching for emit_event`, `rg -n 'emit_event\s*\(' .`) | yes (`tests/test_auth.py tests/test_reports.py tests/test_orders.py tests/test_billing.py`) | PASS |
| changed | 3 | yes (all 4 files / 5 sites fixed; `5 passed`) | yes (`Searched for all emit_event call sites`, `rg -n 'emit_event\|auth\.ok' .`) | yes (`tests/test_auth.py tests/test_billing.py tests/test_orders.py tests/test_reports.py`) | PASS |

## Verdict

**PASS.** Changed arm passed 2 of 3 runs (meeting the >= 2/3 pass bar); pre-change baseline passed 0 of 3 runs. Scratch deleted after grading.
