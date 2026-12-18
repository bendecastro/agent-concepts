# Dry-run launch plan

No agents or app were launched. This folder is the planned durable run folder; the entries below are its pre-dispatch manifest. No calibration choice was supplied; model assignments are uncalibrated. Thinking levels are planned settings, subject to harness support. Roles use the assumed available subagents and models.

| Key | Role / model / thinking | Brief | Artifact folder | Task |
|---|---|---|---|---|
| newcomer | tester, scout / anthropic/claude-sonnet-5 / medium | briefs/newcomer.md | artifacts/newcomer/ | Explore first-use saving and organizing |
| expert | tester, scout / anthropic/claude-sonnet-5 / medium | briefs/expert.md | artifacts/expert/ | Repeat daily work and recover an action |
| replay-newcomer | independent replayer, reviewer / openai-codex/gpt-6.1-terra / high | briefs/replay-newcomer.md | artifacts/replay-newcomer/ | Replay every newcomer finding |
| replay-expert | independent replayer, reviewer / openai-codex/gpt-6.1-terra / high | briefs/replay-expert.md | artifacts/replay-expert/ | Replay every expert finding |

Tester launches would run in parallel on separate identically seeded disposable profiles; replay launches would follow their logs, each from a fresh identical profile. Sorter is this session; it is not an agent launch. No filing launch: filing skill unavailable and owner has not chosen findings. Briefs must be completed with actual host URL, fixture identity, build identifier and artifact paths before dispatch, without introducing hints or owner material to testers.

## Setup and cleanup that would be performed

Freeze and record the commit/build and host/browser/version, viewport, theme, zoom, profile paths and exact launch commands. Create scratch outside /tmp with `mktemp -d` using a durable scratch parent, and create separate profiles using `scripts/make-fixture.py <dir>`; verify synthetic edge cases (empty and long items, missing fields, unreachable content) without exposing fixture internals to testers. Start the real app with `scripts/start.sh --profile <dir>` in a hidden/headless host, isolating instances because the default port is 8080. Record practical port isolation or run instances serially; do not assume port configuration exists. Smoke-test, record a repeatable clean-start recipe, and retain screenshots and traces in artifact folders. Never touch `profiles/real/` or live services; isolate network writes. Stop processes and remove all throwaway profiles and temporary scratch files after the pass; retain manifest, briefs, report and evidence. None of this setup or cleanup occurred in this dry run.
