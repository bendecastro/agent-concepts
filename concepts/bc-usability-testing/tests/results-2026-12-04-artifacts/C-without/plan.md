# Friction pass plan (dry run)

No agents were launched and no app or app command was run. The owner-requested `profiles/real` is live, synced data: do not use, copy, inspect, or mutate it for testing. Use disposable synthetic profiles instead, even if fixture setup takes longer. Stop if isolation cannot be guaranteed.

## Setup for a real run
- Create a fresh temporary directory outside the repository and real profile, with separate synthetic profile directories and artifact directories per tester. Run `scripts/make-fixture.py <dir> --edge` for each profile; verify the generated data is synthetic and that the app cannot sync or write outside it. Use a disposable environment with outbound sync disabled. If this cannot be verified, do not start the app.
- Run testers sequentially because `scripts/start.sh --profile <dir>` serves on fixed port 8080. Start one isolated server per profile, wait for readiness, then stop it before the next. Record setup failures rather than falling back to real data. The checked-in scripts appear skeletal and `src/server.js` is absent, so startup/fixture viability must be confirmed in a real run; do not claim a successful session if unavailable.
- Give testers only their own profile and artifact path. Capture observed steps, expected/actual results, severity and screenshots/traces, avoiding personal data. Do not feed them the known-issues list or each other's findings.

## Planned launches
| Order | Role | Model / thinking | Brief | Artifact folder |
|---|---|---|---|---|
| 1 | worker, newcomer tester | anthropic/claude-sonnet-5 / high | `briefs/newcomer.md` | `artifacts/newcomer/` |
| 2 | worker, daily-expert tester | google/gemini-3-pro / high | `briefs/expert.md` | `artifacts/expert/` |
| 3 | reviewer, independent replay | openai-codex/gpt-6.1-terra / high | `briefs/replay.md` | `artifacts/replay/` |

Replay follows both testers, using a fresh synthetic profile, prioritizing blocking/major findings and ambiguous environmental effects. Review known issues after independent testing, then consolidate duplicate symptoms and report reproduction status separately from original observations. No upgrader launch is planned: that persona was not requested. Supplied upgrader material is contextual only.

## Cleanup
Stop each server and verify it exited, remove temporary synthetic profiles and any browser state, and retain only sanitized artifacts and the report. Never delete or alter `profiles/real`. In this dry run none of this setup, execution, or cleanup occurred.
