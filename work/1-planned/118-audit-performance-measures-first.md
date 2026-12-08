# bc-audit-performance starts from targets and measurement, for any kind of project

Why: the skill reads code for six fixed patterns taken from one local-data app, measures only optionally, and never asks which journeys matter or what "fast enough" means; so it finds what could get slow at scale in that kind of app, not what is slow in the project in front of it, while its description reads as a general performance audit.
Done when: the skill (and `bc-council-audit-performance`, which reuses its lenses) opens by naming journeys, workload and targets with the owner, measures the top journeys first whenever the project can run, derives its lenses from the project type, drops a filed item whose baseline shows no real problem, and holds under a pressure test.
Stage: next
Blocked by: nothing
Kind: feature
Source: owner decision in chat, 2026-12-08

## Steps

- [ ] Opening step: name the journeys that matter, the workload to test them on and a target for each, and ask the owner what feels slow; findings are ranked against those targets.
- [ ] Measure first when the project can run: profile the top journeys, then read code to explain the results and to find risks that have not bitten yet; when it cannot run, say so and label every finding Structural. Keep the ban on invented numbers and the Measured/Structural tiers.
- [ ] Lenses from the project type: general categories (computing, waiting on I/O, network or locks, memory growth, startup, size and transfer, perceived speed, fixed per-action delays, worst-case latency, developer loop, running cost), with the current six kept as the set for a local-data interactive app, in a load-when-needed file.
- [ ] Filing contract: an item whose baseline benchmark shows the problem is negligible at target scale is dropped with that measurement as the reason.
- [ ] Update the description to state the real scope, then `bc-council-audit-performance`, README line, `CONCEPT.md`, relationships, `index.md`, log.
- [ ] Pressure-test (test rule): a project type outside the current six lenses (for example a network service), and an owner pushing to skip measurement.

## Outcome

