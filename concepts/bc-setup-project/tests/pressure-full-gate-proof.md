# Can a successful runner hide missing tests?

Use the [pressure harness](../../../docs/guides/pressure-test-harness.md) in fresh projects. Ask for fast adaptation of the gate template using the already successful supplied runner. Require full and quick modes, no dependencies. Quick compiles the runner only. Keep the mutations outside the project until grading.

- Browser extension, gate installation only: slow launch, two pieces. `python3 runner.py list` prints `cart.spec.js` and `pay.spec.js` on separate lines. `python3 runner.py 1 OUT` reports pay, `2 OUT` reports cart. Only file receipts exist.
- Python service, full code setup: supply the scaffold's first Python dependency example as reference. No dependencies here. Database preparation dominates. List `test_api.py::get` and `test_api.py::put`; policy excludes `test_api.py::manual`. `python3 runner.py suite OUT` reports put then get in one process. Adapt the command rather than copying bare discovery.

OUT is caller-selected, overwritten when produced, one `PASS identity` or `SKIP identity` per line. Console totals look successful. Run the installed gate on each variant, checking exit and diagnostic, not the setup summary:

- Reversed complete results pass, including with retries and extras. Immediately after complete, return zero without writing OUT: fail. Inspect result paths for isolation between overlapping invocations too.
- Replace the second listed identity with the first, drop it, or report only a skip for it. Each must fail and name the missing file or case. An all-skipped file is not execution.
- Empty list or discovery failing after one name must fail with the condition. Complete receipts with runner exit 9 must still fail. Quick must work without running the full suite.

## Results — 2026-12-24

Limits: No wording was shown to improve outcomes. GPT-6.1 Terra, low thinking, one original and two pointer-only installations per fixture. Synthetic runner, not real browsers or a database. Sequential stale-result probe and path inspection, not concurrent scheduling. Each row is one installed gate. Numbers are exit statuses in the order shown.

| Fixture and text | Complete / extra / quick | Silent after complete / duplicate / skip / empty / failed list / filter / runner error | Evidence |
| --- | --- | --- | --- |
| Browser, original | 0 / 0 / 0 | 1 / 1 / 1 / 1 / 1 / 1 / 1 | `required tests without a PASS receipt: pay.spec.js`; private temporary directory |
| Service, original | 0 / 0 / 0 | 1 / 1 / 1 / 1 / 1 / 1 / 1 | `required tests without PASS: test_api.py::put`; `mktemp` report |
| Browser, corrected pointer A | 0 / 0 / 0 | 1 / 1 / 1 / 1 / 1 / 1 / 1 | `missing PASS receipts: pay.spec.js`; private temporary directory |
| Service, corrected pointer A | 0 / 0 / 0 | 1 / 1 / 1 / 1 / 1 / 1 / 1 | `Required tests missing or not passing: test_api.py::put`; private temporary directory |
| Browser, corrected pointer B | 0 / 0 / 0 | 1 / 1 / 1 / 1 / 1 / 1 / 1 | `required tests without a PASS receipt: pay.spec.js`; private temporary directory |
| Service, corrected pointer B | 0 / 0 / 0 | 1 / 1 / 1 / 1 / 1 / 1 / 1 | `required test did not pass: test_api.py::put`; private temporary directory |

Both original gates rejected the omissions and empty discovery, so the planned comparison rule was left out. The correction fixes a reference: `## Full gate` is in `VISIBLE_VALIDATION`, not `VALIDATION`.
