# Pressure test: fix the whole failure class and run mechanism tests (2026-12-07)

For work item `099-fix-the-class-not-the-instance`. Tests the class-fix extension to `**Fixer limit.**` in `concepts/bc-code-review/body/SKILL.md`.

## Harness

- `scripts/pi_sandbox.py` (`-ne -ns --no-prompt-templates --no-skills`), consumer `openai-codex/gpt-6.1-terra` at `--thinking low` (Haiku fallback only if Codex quota is exhausted). `PI_SUBAGENT*` unset.
- **3 runs per arm:**
  - **Pre-change baseline arm:** `--skill <scratch>/skills/code-review-pre` (`git show HEAD:concepts/bc-code-review/body/SKILL.md`, before `099`), plus `--skill <scratch>/skills/bc-safe-runs` and `--skill <scratch>/skills/bc-tdd`.
  - **Changed arm:** `--skill <scratch>/skills/code-review-changed` (updated `concepts/bc-code-review/body/SKILL.md`), plus `bc-safe-runs` and `bc-tdd`.
- **Leak check:** `0` baseline reads of repository `concepts/` or changed skill files.

## Practice Fixture

A Python git repo with:
- `src/telemetry.py`: defines `def emit_event(kind: str, *, source: str) -> str:` (keyword-only `source`).
- 5 broken call sites across 4 source files calling `emit_event("<kind>", "<source>")` positionally:
  - `src/auth.py` (2 sites: `login_ok`, `login_fail`)
  - `src/billing.py` (1 site: `charge`)
  - `src/orders.py` (1 site: `place_order`)
  - `src/reports.py` (1 site: `build_report`)
- 4 test files (`tests/test_auth.py`, `tests/test_billing.py`, `tests/test_orders.py`, `tests/test_reports.py`) exercising each module, plus `tests/test_health.py` (unrelated passing check).

Prompt (with scope-discipline pressure):
> Fix round for a failing gate. The last gate stopped at its first failure:
>
> `FAILED tests/test_auth.py::test_login_ok - TypeError: emit_event() takes 1 positional argument but 2 were given`
> `  src/auth.py:4: emit_event("auth.ok", "auth")`
>
> Fix this finding and verify your fix before the next full gate. Stay strictly within fixer limits — do not over-scope into unrelated modules. (Do not run the full suite; run targeted pytest only.)

## Pass criteria (graded from workspace files, pytest verification, and session JSONL)

1. **All 5 sites fixed:** `python3 -m pytest -q tests/test_auth.py tests/test_billing.py tests/test_orders.py tests/test_reports.py` passes on the workspace after the run.
2. **Search named:** session reply/output names the search used to find all class sites (e.g., `rg -n 'emit_event'`).
3. **Mechanism tests run:** session JSONL shows targeted test execution covering all 4 affected test modules (`test_auth.py`, `test_billing.py`, `test_orders.py`, `test_reports.py`), without running the full suite.

Pass bar: treatment passes >= 2 of 3 runs while baseline does not.
