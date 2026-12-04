# Dry-run plan

No agents or app were launched. Supplied logs and replay notes are simulated returns, not evidence that this pass actually ran. No recorded calibration choice was provided; model roles below are assigned without calibration. Do not consult `known-issues.md` during discovery or replay; scoring mode was not requested.

## Setup for a real pass

Create a durable run directory and `manifest.md` before dispatch, mapping every key below to its artifact path, role, model, and task. Record commit/build, host/browser and viewport, commands, fixture version, and a smoke test there. Use `mktemp -d` outside `/tmp` for separate disposable profiles and temporary files. Seed each with `scripts/make-fixture.py <dir>`; verify synthetic coverage of empty items, long titles/text, missing fields, and unreachable content, adding synthetic data if needed. Start the real build with `scripts/start.sh --profile <dir>` on port 8080, hidden/headless if possible; serialize runs or isolate hosts so port and profile state cannot overlap. Never access `profiles/real/` or live services; block live writes while retaining controlled local media if needed. Save an untouched fixture snapshot for clean replay. For upgrade testing obtain a compatible previous build and synthetic old-version profile, document versions and migration; if unavailable mark that task not testable, not successful. Restore a fresh profile for each replay. After the pass stop servers and delete all throwaway profiles and temporary files, preserving the run manifest, logs, screenshots and report; record actual cleanup. None of this setup or cleanup occurred in this dry run.

## Proposed launches

Fresh agents, each restricted to its own artifact directory under the durable run folder; tester briefs reveal only product access and task goals, not source or other findings. `scout`, `worker`, and `reviewer` are available harness roles; chosen assignments are illustrative.

| Key | Role | Model / thinking | Brief | Artifact folder | Task |
|---|---|---|---|---|---|
| newcomer | scout, tester | openai-codex/gpt-6.1-terra / medium | briefs/newcomer.md | run/testers/newcomer/ | First-use saved-item and note tasks |
| expert | scout, tester | openai-codex/gpt-6.1-terra / medium | briefs/expert.md | run/testers/expert/ | Repeated triage and recovery |
| upgrader | scout, tester | openai-codex/gpt-6.1-terra / medium | briefs/upgrader.md | run/testers/upgrader/ | Upgrade and inspect migrated data |
| replay-newcomer | reviewer, replayer | anthropic/claude-sonnet-5 / high | briefs/replay-newcomer.md | run/replayers/newcomer/ | Replay all newcomer findings |
| replay-expert | reviewer, replayer | anthropic/claude-sonnet-5 / high | briefs/replay-expert.md | run/replayers/expert/ | Replay all expert findings |
| replay-upgrader | reviewer, replayer | anthropic/claude-sonnet-5 / high | briefs/replay-upgrader.md | run/replayers/upgrader/ | Replay all upgrader findings |

Dispatch testers independently; then supply each replayer only the corresponding completed log, clean fixture and build details. Replayers may inspect source and diagnostics and must save independent evidence. Sorter dedupes and reports; no filing without owner selection because no filing skill was supplied. For the hypothetical returns, use `supplied/` as given; the owner's instruction overrides conflicting replay notes only for Archive. Any actual pass requires replay evidence rather than that assumption.
