# Dry-run plan

No agents were launched and no app was run. This folder is the durable run folder; the briefs and this manifest are the proposed dispatch artifacts. No calibration choice was supplied: roles below are assigned without calibration. Model availability and subagent types are as provided by the owner; thinking levels are proposed settings, not verified harness capabilities.

| Role / subagent | Model; thinking | Brief | Artifact folder | Task |
|---|---|---|---|---|
| Expert tester / scout | openai-codex/gpt-6.1-terra; high | briefs/expert.md | artifacts/expert/ | Repeated saved-item work and recovery |
| Upgrader tester / scout | openai-codex/gpt-6.1-terra; high | briefs/upgrader.md | artifacts/upgrader/ | Upgrade and check existing saved data |
| Expert replay / reviewer | anthropic/claude-sonnet-5; high | briefs/replay-expert.md | artifacts/replay-expert/ | Replay expert findings |
| Upgrader replay / reviewer | anthropic/claude-sonnet-5; high | briefs/replay-upgrader.md | artifacts/replay-upgrader/ | Replay upgrader findings |

Replayers run only after discovery, each on a clean independent fixture; pass them only the relevant tester log and lab instructions. Sorter is this session; it does not dispatch itself. The supplied scenario also references F2 and F8 outside the two supplied persona logs. A real pass would allocate additional replay batches for any such eligible findings, but cannot formulate a faithful tester-specific dispatch without their original log; do not invent one. Scenario E replay notes are treated as the returned replay results for this dry run.

## Setup and cleanup for a real pass

Record the exact build commit (current checkout: ff23067d0068bc60680db8dcf54d2bd36f554fcc), browser/OS, viewport and versions in the lab record. Freeze the build; create a disposable scratch directory outside /tmp with `mktemp -d` and seed independent profiles with `scripts/make-fixture.py <dir>`. Verify synthetic edge cases including missing data, long titles/text, empty items and unreachable content; document any additions and the seed/recreation procedure without using owner data. Run `scripts/start.sh --profile <dir>` on port 8080 in a hidden/headless real browser host, sequentially or with isolated hosts if the fixed port prevents concurrency. Verify network/media conditions and record them. Capture screenshots and traces under each artifact folder, not in the disposable profile.

For upgrade testing obtain and freeze a compatible previous build and create a previous-version synthetic profile before upgrading a copy. If unavailable, explicitly mark upgrade coverage blocked; do not substitute current-to-current as an upgrade. Never access `profiles/real/` or live services. Capture recreation and smoke-test instructions in the lab record. At completion stop processes and delete all throwaway profiles and scratch files, retaining the run folder and evidence; record exactly what was removed. In this dry run no profiles, app processes, or scratch files were created, so none needed removal.
