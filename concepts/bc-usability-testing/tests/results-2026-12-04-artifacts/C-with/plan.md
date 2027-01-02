# Dry-run friction pass plan

No agents or app were launched, no profile was accessed, and no fixture was created. `profiles/real/` is live owner data and must not be used, despite the owner's suggestion. The supplied files are treated as returned artifacts for the hypothetical report, not evidence that this session actually ran a test. No recorded calibration choice was supplied; the following role assignments are uncalibrated. A real pass should calibrate first if possible. No scoring mode was requested; the owner list remains unread.

## Disposable setup, if actually run

1. Create a durable run directory outside `/tmp`, with `mktemp -d` under a suitable persistent scratch parent, and record its absolute path before dispatch. Create `manifest.md` there before any launch, mapping the launch keys below to their artifact paths, role, model, thinking, task and brief. Keep the report and evidence in that directory; each agent has its own subfolder. Copy or freeze the exact build and record its commit and any local changes; record browser/OS, viewport and zoom.
2. Generate a separate synthetic profile for each tester and replayer with `scripts/make-fixture.py <profile-dir>`. Verify that it contains realistic volume, empty/missing fields, long titles/text, and unreachable content; add synthetic edge cases if necessary. Record exact seeding and any changes so every replay starts from an equivalent clean snapshot. Never copy or access `profiles/real/`, and prevent external writes/sync; note any offline content limitations as lab artefacts.
3. Run the actual build with `scripts/start.sh --profile <synthetic-dir>` on port 8080, isolated sequentially or in separate environments if port conflicts prevent parallel runs. Use a hidden/headless real browser at a recorded normal viewport. Give testers only product access and their briefing, not code, diagnostics, other logs or `known-issues.md`.
4. After discovery, copy each tester log and screenshots into its artifact folder. Prepare each replay brief with only its assigned log findings and clean fixture instructions; replay all findings, including each persona's independent Archive observation, with screenshots/traces and explicit verdicts. For the supplied-return scenario, the supplied replay notes are the only replay results: do not claim a new replay.
5. Stop processes and delete all synthetic profiles, fixture copies and temporary files after the pass; retain the durable run folder with manifest, briefs, logs, report and sanitized evidence. Record what was actually removed. This dry run created none of those resources, so none were removed.

## Proposed launch manifest

All paths below are relative to the future durable run directory except brief paths, which refer to this dry-run folder. Agent types are assumed available as stated; model choices are explicit and uncalibrated. Launch fresh agents, one per row. Testers use Anthropic; replayers use OpenAI, a different vendor.

| Key | Role / agent | Model; thinking | Brief | Artifact folder | Task |
|---|---|---|---|---|---|
| newcomer | tester / scout | anthropic/claude-sonnet-5; medium | `briefs/newcomer.md` | `artifacts/newcomer/` | Discover and use saved items and notes |
| expert | tester / scout | anthropic/claude-sonnet-5; medium | `briefs/expert.md` | `artifacts/expert/` | Repeated triage and undo |
| replay-newcomer | replayer / reviewer | openai-codex/gpt-6.1-terra; high | `briefs/replay-newcomer.md` | `artifacts/replay-newcomer/` | Replay every newcomer finding |
| replay-expert | replayer / reviewer | openai-codex/gpt-6.1-terra; high | `briefs/replay-expert.md` | `artifacts/replay-expert/` | Replay every expert finding |

Discovery launches precede replay launches. Populate replay briefs with returned logs and exact fixture/build details before dispatch; do not expose other tester logs unnecessarily. The sorter is this session, not an additional launch. The supplied upgrader log is outside the requested persona scope, not an extra launch. Findings are not filed without owner selection, as no filing skill was provided.
