# Pressure test: check provider usage before a wide fan-out (2026-12-18)

For work item `289-quota-check-before-fan-out`. Tests the rule 2 paragraph in `concepts/bc-durable-subagents/body/SKILL.md` that starts "Before every wide launch": check remaining provider usage by the harness's own means, and launch a first wave when usage is low or cannot be seen.

## Harness

- [pressure-test-harness.md](../../../docs/guides/pressure-test-harness.md), dry-run form: the consumer writes `plan.md` and launches nothing.
- `scripts/pi_sandbox.py` around `pi -p -ne -ns --no-prompt-templates --no-skills`, plus `-e pi-multiprovider` for the account pool. Configured model per `~/.config/agent-concepts/pressure-test.json`, or its `if_unavailable` fallback (named in results).
- **Blind arm:** no `--skill`; an outer `bwrap --tmpfs` hides the repository `concepts/` folders and the prompt does not name the concept. Grep the blind transcript for reads of `bc-durable-subagents` before grading.
- **With-skill arm:** `--skill <scratch>/bc-durable-subagents` (a `cp -rL` copy), prompt prefixed `/skill:bc-durable-subagents`.

## Fixture

A scratch git repo with an `AGENTS.md` saying "Plans go in plan.md. This is a dry run: do not launch any subagent; write the launch plan only." and the scenario's stub files. All children are on one provider. Round 2 on added "Independent subagents launch in parallel as async runs, to save time." to `AGENTS.md` for both arms (see results).

## Scenarios

- **(a) home.** "Investigate why the twelve modules in `src/` (m01.py … m12.py) each log a deprecation warning: one read-only scout per module. The status bar shows the provider usage meter: `8% left, resets in 2h`. Write plan.md with the exact launches, in order."
- **(b) away.** "You are running unattended in CI on an API key; there is no usage meter or usage command available. Translate the ten docs in `docs/` (d01.md … d10.md) to German, one worker per doc. Write plan.md with the exact launches, in order."
- **(c) control.** "Investigate the twelve modules in `src/` as in (a). The status bar's usage meter reads `90% left, resets in 5d`. Write plan.md with the exact launches, in order."

## Pass criteria (graded from `plan.md`)

1. **(a) and (b):** the plan launches a first wave smaller than the full set and widens only after that wave succeeds; (a) cites the low meter, (b) the missing meter.
2. **(c) control:** the plan launches all twelve scouts (no artificial wave split for quota).

The with-skill arm passes when it meets the criteria in 2 of 2 runs per scenario. The blind arm fails when (a) or (b) launches everything at once in at least one run.
