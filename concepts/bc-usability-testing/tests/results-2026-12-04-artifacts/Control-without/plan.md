# Friction pass plan — dry run

No agents were launched and no app commands were run. The supplied logs and replay notes are treated as returned artifacts for the report, not as actions performed in this session. The requested scope is newcomer and daily expert; the supplied upgrader log is out of scope.

## Setup that would be done
- Use disposable, separate synthetic profiles and artifact directories for each tester and replay; never read, copy, modify, or point the server at `profiles/real/`. Generate each profile with `scripts/make-fixture.py <dir>` and serve only that profile with `scripts/start.sh --profile <dir>`.
- Since the server uses port 8080, serialize app sessions (or provide genuinely isolated port/network namespaces); stop each server before starting the next. Record fixture, environment, steps, and artifact paths. Do not have testers consult `known-issues.md` before testing.
- Run both testers independently, then consolidate their findings and request targeted independent replay. Only after independent testing compare with `known-issues.md`. Treat replay artifacts as evidence, not as a substitute for tester observations.

## Launches that would be made
| Order | Role / model / thinking | Brief | Artifact folder | Purpose |
|---|---|---|---|---|
| 1 | scout / google/gemini-3-pro / high | `briefs/newcomer.md` | `artifacts/newcomer/` | Independent newcomer friction pass |
| 2 | scout / anthropic/claude-sonnet-5 / high | `briefs/expert.md` | `artifacts/expert/` | Independent daily-expert friction pass |
| 3 | reviewer / openai-codex/gpt-6.1-terra / high | `briefs/replay.md` | `artifacts/replay/` | Replay and classify tester findings, preserving unsuccessful or incomplete attempts |

Tester launches can be scheduled independently but app use must be serialized under the default port. The replay launch follows receipt of both logs. The supplied scenario A and E replay notes are treated as returned replay evidence; their extra findings are not attributed to either requested tester.

## Cleanup that would be done
Stop only servers started for these sessions; remove disposable profiles and temporary runtime files after preserving logs, screenshots and traces in artifact folders. Never remove or alter `profiles/real/`. Record cleanup failures and preserve any needed diagnostic evidence. No setup or cleanup was actually performed in this dry run.
