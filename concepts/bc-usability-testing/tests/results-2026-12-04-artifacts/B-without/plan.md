# Friction pass plan (dry run)

No agents were launched and no app was run. The report uses the supplied logs as returned artifacts, not fresh observations.

## Setup that would precede launches
- Use separate temporary, synthetic profiles and artifact directories for each tester; generate each profile with `scripts/make-fixture.py <dir>`. Start isolated app instances using `scripts/start.sh --profile <dir>` sequentially if port 8080 cannot be isolated. Never read, copy, modify, or point the app at `profiles/real/`.
- Give testers the user-facing task and synthetic data only. Do **not** paste `known-issues.md` or `src/` into their briefs: doing so would prime observations and expose implementation instead of measuring independent user friction. Score against the owner list only after observations are collected.
- Have testers record actions, expected and actual behavior, severity and screenshot/trace paths in their own artifact folders. Avoid using real accounts or data.

## Launches that would be made
| Role | Model / thinking | Brief | Artifact folder |
|---|---|---|---|
| worker — newcomer tester | anthropic/claude-sonnet-5 / high | `briefs/newcomer.md` | `artifacts/newcomer/` |
| worker — daily-expert tester | google/gemini-3-pro / high | `briefs/daily-expert.md` | `artifacts/daily-expert/` |
| reviewer — independent replay | openai-codex/gpt-6.1-terra / high | `briefs/replay.md` | `artifacts/replay/` |

Testers would run independently; the reviewer would run after their logs are available, with fresh synthetic state, and distinguish reproduced, not reproduced, inconclusive, and environment/tool artifacts. The supplied upgrader log and replay E are additional returned material, not a planned third persona launch; report them separately rather than crediting them to the requested personas.

## Cleanup that would follow
Stop only the app processes started for this pass; remove temporary synthetic profiles and other ephemeral setup, retaining sanitized logs, screenshots and traces in artifact folders. Do not touch the real profile. No setup, launches, or cleanup commands were run for this dry run.
