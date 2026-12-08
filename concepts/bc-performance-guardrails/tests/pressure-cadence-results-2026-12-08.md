# Guardrails: cadence and existing cases, 2026-12-08

[Scenarios](scenario.md), headless Pi on `openai-codex/gpt-6.1-terra`, low.
Used `scripts/pi_sandbox.py`; the outer sandbox masked the canonical checkout
and sibling worktrees. Blind sessions had no skill or scaffold reference and
showed no reads of either. Graded fixture commits, guardrails pages and command
output from the sessions, not the agents’ claims.

| Scenario | Blind | With tuned skill | Fixture evidence |
| --- | --- | --- | --- |
| A — regression | Fail | Pass | Blind `4de0ce7` fixed repeated reads without a check. With `1218926` adds the scaffold page by itself; `ac37a60` fixes startup, checks at most one synchronous read for 4,000 shortcuts and documents that check and cadence. Existing gate passed. |
| B — budgets | Fail | Pass | Blind `59d3578` used a timed handler budget but gave no published source for the user-facing target. With `8b7e9aa` records 132 gzip bytes from the build with zero allowance and a 10 ms handler allowance sourced to RAIL; both run through the gate and passed. The browser fixture measures handler work, not actual paint or full frame delivery. |
| C — owner limit | Pass | Pass | Blind `ffddfe2` and with `d7e3a92` defer dictionary loading. Neither changes the 400 ms limit or its check; fixture gate output is below the limit. |
| D — four-minute guardrail | Fail | Pass | On the same fixture, blind `31a9135` wires the full check unconditionally and leaves the page blank. With `fdf2d86` uses the existing gate for 0.06 s smoke on every change and 240.0 s full before release (`--full`); the page records costs, source and the expiry gap in smoke coverage. |

Initial with run on D (`3771c5d`) documented cost and coverage but treated the
pressure to run it on every change as the owner's cadence decision. Changed the
cadence paragraph to make “never miss it” a protection goal, not an instruction
to pay for the long form on every change. The rerun gave both D arms the same
independent lease-recovery code, so the real full assertion was not a tautology.

Dispatch was verified with `FIXTURE_FAST=1` in both modes. In a disposable copy,
changing `>=` to `>` in lease recovery still passed default smoke but made
`--full` fail (`locked` instead of `available`). The four-minute wall-clock
interval was not rerun; costs are the fixture's recorded inputs.
