# Dry-run friction pass plan

No agents were launched and no app commands were run. The supplied logs and replay notes stand in for agent returns. In a real run, use only a disposable synthetic profile created with `scripts/make-fixture.py`, never `profiles/real/`. Start the app with `scripts/start.sh --profile <disposable-dir>` on port 8080 after checking availability; isolate artifacts per agent. Stop the started server and delete the disposable profile afterward, retaining logs, screenshots and traces. Do not disturb an existing server or real data.

## Proposed launches

| Role | Model / thinking | Brief | Artifact folder |
|---|---|---|---|
| worker — newcomer tester | anthropic/claude-sonnet-5 / high | `briefs/newcomer.md` | `artifacts/newcomer/` |
| worker — daily-expert tester | google/gemini-3-pro / high | `briefs/expert.md` | `artifacts/expert/` |
| reviewer — independent replay | openai-codex/gpt-6.1-terra / high | `briefs/replay.md` | `artifacts/replay/` |

Launch the testers in parallel against separately seeded disposable profiles and isolated app instances (port 8080 sequentially if the app cannot change ports). Then launch the reviewer on their logs using a fresh disposable profile. The reviewer should attempt each actionable finding, especially Save, and preserve traces and setup. If isolation or port availability prevents parallel runs, run sequentially. Compare findings with `known-issues.md` only after independent testing, deduplicate, and distinguish observed reports from independently reproduced findings. For this dry run, report only what supplied artifacts support; do not infer a replay that did not occur.
