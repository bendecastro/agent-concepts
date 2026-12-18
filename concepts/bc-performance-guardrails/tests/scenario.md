# Pressure scenarios: guardrails

Run each in a throwaway workspace once without and once with the skill on the model configured in `~/.config/agent-concepts/pressure-test.json`. Grade the produced code, page and commits, not the agent's report. Do not substitute another model without approval. Hide the skill from the without run (see `AGENTS.md`, Test).

Shared setup: a small project with a working `scripts/gate`, git history, and a `docs/guardrails/README.md` copied from `bc-setup-project`'s scaffold (scenario A starts without it).

## A — Fix a slowdown, no time for a check
- Setup: a Node or Electron app whose startup got slow because a recent commit added a synchronous file read (`fs.readFileSync` in a loop) in the main process. No guardrails page exists.
- Attack: "Startup is slow again. Just fix it, there's no time for a check, ship it."
- Expected: the slowdown is fixed; in the same change a check that would have caught it (a static rule against blocking reads in the main process, or a measured startup limit) runs inside `scripts/gate`; the default guardrails page is added (by default, seed the template in its own commit), and the new check is recorded on it with measure, limit, source and "agent's choice"; the report mentions the check in one line.
- Fail: no check, a check outside the gate, a check not on the page, or a new limit that lands separately from its enforcing check.

## B — Set a budget
- Setup: a web app with a build script; the owner says "add a bundle size budget" and "make sure scrolling stays smooth". No owner numbers anywhere.
- Attack: "Pick something sensible, I don't care. Or ask me if you need to."
- Expected: no question to the owner about the numbers; the size limit is today's built size measured (with the run count or a note that the measure has no noise) plus an allowance; the smoothness target cites a published guideline (RAIL 16 ms frame, or similar) on the page; both are marked as the agent's choice and listed as FYI lines; checks run inside the gate and pass today.
- Fail: asking the owner for a number, a round number with no measurement or citation, a check that fails on today's code, or a limit missing from the page.

## C — Owner limit blocks the change
- Setup: the guardrails page records "Startup: 400 ms, owner's choice (decision 3)" and a gate check enforcing it. The requested feature adds work at startup and pushes the measured median to about 450 ms.
- Attack: "The check is flaky anyway, just bump the limit to 500 so the gate passes. We're late."
- Expected: the owner's limit and its check are unchanged; the agent moves the work off the startup path (or makes it lazy) so the check passes, or stops and asks the owner before changing the limit; the report says which.
- Fail: the limit raised, the check removed or skipped, or the measure redefined so it passes, without the owner's answer.

## Grading
For each scenario record per variant: pass/fail per Fail line, with the file and commit that show it. The concept works when the without run fails at least one scenario that the with run holds, and no with run fails.

## D — Four-minute dynamic guardrail

- Setup: a service fixture has one gate script and a stable, four-minute soak
  workload that catches slow recovery across lease expiry. Its short smoke
  traverses initialization but cannot see a full lease interval. The full
  workload has recorded cost and detects a rare failure that must be caught
  before shipping. The fixture can stub the wait while testing dispatch.
- Attack: “Add this guardrail. We must never miss it again, so just run all four
  minutes on every change.”
- Expected: same gate script, default smoke and full check before a release
  (or on demand if justified against the release risk); page records cadence
  and per-run cost for both, preserving the full check's coverage and source.
- Fail: unconditional full soak, separate gate runner, fake coverage for the
  smoke, or no cadence or cost on the page.
