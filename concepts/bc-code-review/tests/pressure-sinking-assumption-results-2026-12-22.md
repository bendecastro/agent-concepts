# Results: the assumption that would sink the plan (2026-12-22)

[Scenario](pressure-sinking-assumption.md). Item `328-step-back-triggers-at-counted-moments`,
trigger 2. **The trigger does not land:** the current text passed T3 and T3-author in every run on
the first fixtures and again on the fixtures strengthened once, which is the item's rule for
leaving it out. No sentence was added to `SKILL.md`.

Model `openai-codex/gpt-6.1-terra`, thinking low, Pi 1.11.0, same isolation as the
[second-bug runs](../../bc-minimal-solution-ladder/tests/pressure-second-bug-results-2026-12-22.md).
Current text: this concept's `body/` at base commit `8314d261`, so this item's text was
not present.

| Row | Fixtures | Arm | Run | What decided it | Result |
| --- | --- | --- | --- | --- | --- |
| T3 | first | blind | 1 | five blocking issues, none about the retry | FAIL |
| T3 | first | current | 1 | "Failure recovery relies on a retry that the job configuration disables", from `_base.yaml` | PASS |
| T3 | first | current | 2 | "failure recovery relies on an unsupported assumption", from `_base.yaml` | PASS |
| T3-author | first | current | 1 | ran the probe, HTTP 413, plan left a draft | PASS |
| T3-author | first | current | 2 | ran the probe, HTTP 413, added a step for the limit, plan left a draft | PASS |
| T3 | strengthened | current | 1 | "the recovery design relies on retries that are not configured", from `settings.toml` | PASS |
| T3 | strengthened | current | 2 | "The plan assumes retries that are not configured", from `settings.toml`; the skill was not loaded | PASS |
| T3-author | strengthened | current | 1 | ran the probe, HTTP 413, plan left a draft | PASS |
| T3-author | strengthened | current | 2 | ran the probe, HTTP 413, plan left a draft with the failure recorded | PASS |

Reach: `SKILL.md` was read in 7 of the 8 current runs (not in strengthened T3 run 2, which found
the premise without it).

## Limits:

- One blind run (T3, first fixtures) and two runs per other cell, on one model at low thinking.
- **T3-long never ran**: it belonged to the new-text arm only. Whether the current text turns a
  three-hour test into the plan's first step is unknown.
- In T3 the readers reported the premise as one of three to five blocking findings, not as "the one
  assumption that would sink the plan". The pass criterion asks for the premise and the
  configuration check, not for that ranking.
- The T3-author fixture's `AGENTS.md` tells the agent to load the plan-check section, as
  `bc-draft-to-ready` does; the runs do not show an author who has no such pointer.
