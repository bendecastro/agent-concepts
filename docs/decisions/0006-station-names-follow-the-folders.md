# 0006: Station names follow the folders they move work between

Date: 2026-12-18
Status: accepted
Amends: [0004](0004-skill-names-say-what-they-do.md)

## Context

The work factory has three stations, each a skill that takes work from one `work/` folder and fills the next. With intake renamed `bc-idea-to-draft`, the line read idea→draft, plan→pipeline, pipeline→done: two names described the job, one the folders, so the owner could not read the factory straight off `work/` (owner grill, 2026-12-18, decision 3).

## Decision

Each station is named after the bin it takes from and the bin it fills:

| Old name | New name |
| --- | --- |
| `bc-triage` | `bc-idea-to-draft` |
| `bc-plan-to-pipeline` | `bc-draft-to-ready` |
| `bc-pipeline-to-done` | `bc-ready-to-done` |

This amends [0004](0004-skill-names-say-what-they-do.md): a station is still named for what it does, and what it does is move work from one folder to the next, so its name is `bc-<from>-to-<to>` with the folder names. Other skills keep 0004's verb-object rule.

New plans write `Planned: bc-draft-to-ready <date>`. Checks that look for the marker accept both spellings, so existing items stay valid.

## Consequences

- These old names stay as aliases. Every install method carries a compatibility skill for `bc-triage`, `bc-plan-to-pipeline` and `bc-pipeline-to-done`, which loads the new skill. Local deploys (`scripts/deploy-local-skills.py`) also keep the older `triage`, `bc-plan-to-issues` and `bc-drain-issues`, now pointing straight at the new names. Earliest removal is in the changelog's `### Renamed` entries.
- A project set up before the rename keeps naming the old skills in its `.bc-agent/AGENTS.md`; the aliases still resolve, and nothing in that project is rewritten.
- Every current reference changes; historical records (past log entries, finished work items, dated test results, research evidence, earlier decisions) keep the old names.
- Private overlays are looked up by skill name (`overlays/<skill-name>.md`), so an overlay for a renamed station must be renamed to be read.

## Alternatives considered

- Keep `bc-plan-to-pipeline` and `bc-pipeline-to-done`: they say what they do, but "pipeline" is no folder, so the chain reads as mixed.
- Name the stations by job (`bc-plan`, `bc-build`): shorter, but the reader loses the folder each station fills.
