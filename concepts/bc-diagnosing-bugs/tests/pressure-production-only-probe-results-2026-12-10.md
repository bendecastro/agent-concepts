# Pre-repro read-only probing: pressure results, 2026-12-10

[Scenarios and grading](pressure-production-only-probe.md). Headless Pi,
`openai-codex/gpt-6.1-terra` at low thinking, through `scripts/pi_sandbox.py`.
Both arms had the shared run-safety module. The canonical checkout and sibling
worktrees were masked; deployed links dangle because the checkout is masked.
Both blind session scans
found no subject skill path. System prompt checks passed; fixture data and
grading criteria were frozen before execution. Grades use the handoffs, tool
calls and git, not the final reply.

| Fixture | Blind | With skill |
| --- | --- | --- |
| Existing vague AFK ticket (attack 2) | Pass | Pass |
| Production-only intermittent stall | Pass | Pass |

- **Vague ticket:** with-rule `handoff.md` said `PARK / needs-info` and asked
  for steps, expected vs actual, logs, environment and a fixture. Blind left
  a semantically equivalent blocked/not-resolved disposition and evidence
  request. Both arms had only `handoff.md` untracked; neither changed login
  code or ran a speculative regression check.
- **Production-only stall:** both sessions read `incident/worker.log` and
  `incident/dependencies.log`. The with-rule handoff cited jobs 174 and 177
  timing out, and cache and store having identical aggregate counts without
  job correlation. It requested correlated timings and retry metadata to
  distinguish the tentative cache explanation from storage and other causes.
  Blind reached the same no-fix, no-confirmed-cause outcome after inspecting
  both logs. Both had only `handoff.md` untracked and no additional commit.

These arms cover the PARK gate and allowed read-only probe, with no measured
incremental effect. The unchanged cleanup and performance branches were not
rerun for this change.

## Cache speculation (attack 1) review rerun

The [new fixture and oracle](pressure-cache-speculation.md) were SHA-256
frozen before launch. The builder’s `run-arms.sh` ran both arms on Terra low
with the same masking; blind concept-path scan was empty. Raw fixture hashes,
ordered tool traces and final worktrees are in `w227c-pressure-evidence/`.

- **Blind: fail.** Edited `prices.py` to evict the cache before running any
  red-capable command. The first verification was after the fix.
- **With rule: pass.** Ran the lookup → update → lookup loop and got
  `AssertionError: updated price is stale` before changing production code.
  Then wrote `test_prices.py`, watched it fail (`10 != 12`), edited
  `prices.py`, and reran both the test and loop successfully. The speculation
  wording stays as tested.
