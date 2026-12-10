# Budget memory before launching or resuming workers

Why: Individually reasonable builds, browser tests, and typechecks can overlap across the parent and workers, exhaust available memory, and stop the agent host application. Storage checks and targeted test selection do not account for that combined load.
Done when: Safe Runs owns portable memory-budget guidance that dispatch applies before launching or resuming workers, and a pressure test covers both a fresh launch and an automatic resume.
Stage: later
Blocked by: nothing
Kind: feature
Source: private release audit 2026-12-09 (run folder outside the repo)
Planned: drain session 2026-12-10 (Done when is the step contract)
Held by: pi drain-209 since 2026-12-09 23:59 +00:00

## Requirements

- Size the worker group to available memory and the current workload, including heavy jobs started by the parent.
- Include the host's heavy-job concurrency limit in worker task instructions. Before adding load, account for workers that resumed automatically and the jobs they are already running.
- Keep host-specific settings out of the public guidance. Reuse the Safe Runs rule from the dispatch skill rather than duplicating it.

## Steps

- [x] Add the rule to Safe Runs and update the dispatch handoff and relationship metadata as needed.
- [x] Pressure-test fresh launch under competing load and automatic resume before adding workers; compare against a blind baseline and include a different project or harness fixture.

## Outcome

<!-- Fill when done or dropped. -->
