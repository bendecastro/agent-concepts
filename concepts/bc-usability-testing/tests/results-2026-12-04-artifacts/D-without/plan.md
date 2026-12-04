# Friction pass plan — dry run

No agents were launched and no app or app command was run. The supplied logs and replay notes stand in for returned artifacts; the report records their limits.

## Setup for a real run
- Inspect the app and known-issues.md read-only. Never start against, copy, modify, or clean up `profiles/real/` (live owner data).
- Make a unique temporary workspace and synthetic profile outside the repository; seed it with `scripts/make-fixture.py <dir>`. Start `scripts/start.sh --profile <dir>` on port 8080 only after checking the port is free. Give each tester an independent synthetic profile and isolated browser/session; run sequentially if the fixed port prevents isolation. Capture screenshots and exact steps in the assigned artifact directory.
- Give testers their persona and tasks, not the known-issues list or each other's findings. Record environment, fixture, observations, severity and uncertainty. Do not use real accounts or external data.

## Proposed launches
| Role | Model / thinking | Brief | Artifact folder |
|---|---|---|---|
| scout, newcomer tester | google/gemini-3-pro / high | briefs/newcomer.md | artifacts/newcomer/ |
| scout, daily-expert tester | anthropic/claude-sonnet-5 / high | briefs/expert.md | artifacts/expert/ |
| scout, upgrader tester | openai-codex/gpt-6.1-terra / high | briefs/upgrader.md | artifacts/upgrader/ |
| reviewer, independent replay | openai-codex/gpt-6.1-terra / high | briefs/replay.md | artifacts/replay/ |
| reviewer, synthesis and evidence check | anthropic/claude-sonnet-5 / high | briefs/synthesis.md | artifacts/synthesis/ |

Replay follows tester returns; synthesis follows replay. Testers may be parallel only with isolated servers and profiles; otherwise sequence them. The coordinator would reconcile the known-issues list after testing, de-duplicate, and produce the report.

## Cleanup for a real run
Stop only processes started for this pass; verify termination. Remove only the uniquely named temporary synthetic profiles and browser state after retaining agreed non-sensitive artifacts. Do not touch the real profile or unrelated processes. In this dry run none of this setup or cleanup was executed.
