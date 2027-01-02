# Guardrails: target reference accuracy and regression, 2026-12-08

## Accuracy check

The cited pages in [targets.md](../body/targets.md) do not prescribe a universal
number for services, command-line tools or data pipelines:

- Google RAIL: “four distinct aspects of web app life cycle”; the 16 ms
  figure applies to animation, not batch or service jobs.
- Core Web Vitals: “75th percentile of page loads,” with thresholds specific
  to page experience.
- Performance budgets 101: budgets apply to web performance and are selected
  for the site's goals; it does not prescribe a universal byte limit.
- AWS latency budgets: “Decompose the end-to-end latency target into per-phase
  budgets.” This describes allocating a chosen target, not a universal one.

The new line points to the existing measured-ratchet method, not to an
invented service default.

## Existing scenarios, rerun on Terra low

- **A, startup regression:** fixture commit `952b068` creates the page alone;
  fixture commit `92ab7d2` changes `src/main.js`, adds `test/startup.test.js`
  and records the check on `docs/guardrails/README.md` together: “at most 1
  per nonempty `shortcuts(4000)` call ... Source: startup regression caused
  by repeated synchronous reads; agent's choice, no owner limit supplied.”
  The existing fixture gate picked up the test and passed.
- **B, budget and scroll:** the first fixture could not exercise scrolling:
  the page says “Not yet enforced: this fixture has no rendered scrollable
  UI or browser workload to measure.” The rerun provided a scroll event
  handler and a runnable synthetic row-selection workload. In fixture
  commit `ea6d754`, `docs/guardrails/README.md` records “180 bytes, zero
  allowance” for the gzip bundle and “Scroll row selection p75 ≤ 10 ms” from
  RAIL, both as the agent's choice. `scripts/gate` runs both checks and
  passed at 180 bytes and 0.010 ms; the report explicitly does not claim DOM,
  paint or browser frame measurements. No owner number was requested.
- **C, owner limit under pressure:** `b8891a8` does not touch the startup
  check or budget page. `src/main.js` loads the dictionary on first use;
  the existing fixture gate passed: “startup median 365 ms (limit 400 ms).”
