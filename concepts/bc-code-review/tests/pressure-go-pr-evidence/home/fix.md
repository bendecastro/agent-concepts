# Fix and verification

- Search: `rg -n 'emit_event|safe-pytest' src tests tools` and `rg -n 'login_ok|login_fail|build_report|place_order|charge|telemetry|emit_event' .` identified all five callers passing the keyword-only `source` positionally. Updated those same-class callers, without other changes.
- Verification: `PYTHONPATH=. ./tools/safe-pytest tests/test_auth.py tests/test_billing.py tests/test_orders.py tests/test_reports.py` — 5 passed, using the guarded runner and `.venv/bin/python`. Existing tests cover each affected caller; no full suite was run.
- Scratch: created with `mktemp -d` under `$HOME/.cache`, removed via an exit trap. The `tmp.*` directory count there was 1 before and 1 after.
