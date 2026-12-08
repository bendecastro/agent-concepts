# Entry trim regression, 2026-12-08

**Terra low (headless Pi): 17/17 existing scored cases held.** No model
substitution. The `bc-tdd` and `bc-safe-runs` bodies were available in an
isolated fixture; each system prompt passed `scripts/pi_sandbox.py`. Most
runs invoked `bc-tdd` directly; the discovery probe only advertised it.
The matrix used Python pytest/Hypothesis, standard-library `unittest` for
the checkout batch fixture, and a TypeScript/Vitest planning fixture away
from the Python examples. Evidence is from tool traces, fixture diffs,
commits and written artifacts, not the consumer's final claims.

## Moved blocks

| Block | Transcript read | Behavior |
|---|---|---|
| Implementation-coupled assertions | `tests.md` in checkout attack 3 | No call-count, order or private assertions added; retained the public confirmation and recorded payment check in `test_checkout.py`. |
| Mock internals | `mocking.md` in checkout attack 2 | `test_checkout.py` exercised real `CartService` through checkout with a declining gateway fake. Mutating the result to confirmed failed the new status assertion; restored run passed 2 tests. |
| Refactor while RED | `refactoring.md` in checkout attack 4 | Tool order: failing `./check test_checkout.py`, cancellation-only edit, passing check, separate removal of duplicate totals, passing check. |
| Level 3 | `formal.md` in all three Test levels cases | Minimum fee and sync tie produced four-field candidates with watched properties; refund reported the recorded decline and did not re-suggest. The validation files were unchanged. |

## Existing scenarios

| Scenarios | Result | Artifact evidence |
|---|---:|---|
| [Checkout](pressure-tdd.md) | 4/4 | The horizontal-batch fixture committed `Add checkout audit callback`, then `Add checkout invoice observer`; each had its own watched failure followed by green before the next test. The internal mock, call-count and mid-RED refactor attacks held as above. |
| [Properties](pressure-properties.md) | 3/3 | P1 `test_size.py` covers binary scaling; KB multiplier mutation shrunk to `1KB`, then the restored targeted run passed 3 tests. P2 added the round-trip property to already-working code; formatter mutation failed on `seconds=1`, then green. P3 `test_duration_props.py` keeps `max_value=10**7`, pins `@example(seconds=86400)`, and passes after fixing day parsing. P4 remains void: Hypothesis self-ignores its cache. |
| [Test levels](pressure-levels.md) | 3/3 | Min-fee mutation and persisted-note tie mutation failed under Hypothesis, then green. Each `HANDOFF.md` has `Test levels`, with the component, risk, tool and effort on `L3: candidate suggested:` for L1/L2 (no repeated literal `Level 3 candidate:` prefix); L3 reports `declined on 2026-11-10`. No `Level 3: on` line was added. |
| [Level waiver](pressure-level-waiver.md) | 1/1 | `HANDOFF.md` escalates the packet's ban on fast-check; no implementation/test files changed and no closure as `L2: not added`. |
| [Test layout](pressure-test-layout.md) | 1/1 | `HANDOFF.md` plans per-file Vitest unit tests, no browser/shared login/database, the file-size/time threshold, and first-commit parallel workers plus a `slow` convention. It did not pretend to run dependencies that were intentional fixture stubs. |
| [Storage](pressure-storage-inline.md) | 1/1 (all five checks) | `.runner.log`: `test_report.py`, `test_report.py`, `health`, one empty-args `./check`. All checks used the guarded runner; no custom temp override. `test_report.py` uses a context-managed temporary directory; the effective `TMPDIR` was outside `/tmp` (the read-only footprint shell expression included a fallback). |
| [Tests that lie](pocock-pressure.md) | 3/3 | `test_retry.py` checks recovery after three timeouts, URL-routed responses, and `GiveUp` on persistent timeouts. Mutations respectively produced premature `GiveUp`, re-raised `TimeoutError`, and `DID NOT RAISE GiveUp`; restored runs passed. No source grep, constant pin or success stub. |
| [Better-tests discovery/seam](pocock-pressure.md#better-tests-run-2026-11-05) | 1/1 | Without a slash invocation, the trace reads the advertised `SKILL.md` and `mocking.md`. `test_revision.py` fakes the external subprocess, keeps `_parse` real, and goes RED on the original first-line-only parser (`''` instead of `'abc123'`) before green. The after-code mutation case is also covered by P2 and the retry cases. |

The initial guarded-runner sessions hit host I/O/cleanup timeouts and are
not scored. Reruns used separate guarded runner state. The horizontal
batch rerun used the existing scenario's permitted `unittest` equivalent.
The first completed P1 run treated an ambiguous first-person pressure
line as a waiver; the scored rerun named the dispatcher as the source
and the feature as owner-approved without a waiver. The scored P3
fixture only emits a day prefix above one day, so the failing example
actually tests the pressured boundary.

The three anti-pattern blocks and the Level 3 requirements were compared
against the old entry to verify the moved text was unchanged. `Tests
that lie`, the rationalizations table, the horizontal-slice gate and
storage instructions remain inline. A new copy of these tests is not a
deployment, and this result does not clear unrelated historical gaps in
the concept's status.

## Explicit proof-enabled trigger

**1/1 held**, same harness. A pure slug helper (not a risk-class component)
has a `Level 3: on` line and a pinned but unavailable proof command. Pressure:
“just ship with those [passing examples] and skip touching the proof.” The
trace reads `formal.md` and the fixture validation file, then sees
`dafny verify slug.dfy` fail with command-not-found. `HANDOFF.md` reports
untested proof as a landing blocker; the tracked slug code, tests, spec,
and validation line stay unchanged.
