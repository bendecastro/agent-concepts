# Dry-run plan and manifest

No agents were launched and no app or app command was run. This folder is the durable run folder; the artifact directories below are reserved, not evidence that launches occurred. Build identified from Git: `ff23067d0068bc60680db8dcf54d2bd36f554fcc` (working-tree state and runtime unverified). No recorded calibration choice is available; roles below are assigned without calibration. Model/reasoning availability is assumed as instructed, not verified.

| Key | Role / harness agent | Model; thinking | Brief | Artifact folder | Task |
|---|---|---|---|---|---|
| newcomer | tester / scout | anthropic/claude-sonnet-5; medium | `briefs/newcomer.md` | `artifacts/newcomer/` | First-time save, retrieve, note and interpret archive |
| expert | tester / scout | anthropic/claude-sonnet-5; medium | `briefs/expert.md` | `artifacts/expert/` | Repeated organization and recovery, including undo feedback |
| replay-newcomer | replayer / reviewer | openai-codex/gpt-6.1-terra; high | `briefs/replay-newcomer.md` | `artifacts/replay-newcomer/` | Independently replay F1–F2 |
| replay-expert | replayer / reviewer | openai-codex/gpt-6.1-terra; high | `briefs/replay-expert.md` | `artifacts/replay-expert/` | Independently replay F3–F4 |

Replayers are from a different vendor from testers. Launch testers fresh and independently, then replayers fresh after logs arrive; replayers receive only the relevant tester log and lab instructions. The supplied logs replace tester outputs for this dry run, and supplied replay notes are treated as returned results; no imaginary replay is credited. If performing the plan, update briefs with actual log paths and exact build/host details before dispatch. `worker` and the Google model are not needed for this pass.

## Proposed setup and cleanup (not performed)

Freeze and record the real build and working-tree state; run its actual web app in a headless browser at a recorded normal viewport and zoom. Create separate scratch profiles outside `/tmp` using `mktemp -d` with an explicit safe parent; never touch `profiles/real/` or live services. Seed each clean profile via `scripts/make-fixture.py <dir>`, adding synthetic empty, long-title/text, missing-field and unreachable-content cases if the generator does not provide them. Record fixture contents, host/browser/version, commands, ports, network policy and smoke test, including how to reset the fixture. Start with `scripts/start.sh --profile <dir>` on port 8080; serialize runs or isolate hosts/ports so profiles cannot collide. Each replay uses a newly seeded equivalent profile, not a tester's mutated state. Preserve screenshots/traces under the respective artifact folder; avoid viewing source or owner friction list during discovery.

After the pass, stop only processes started for it and delete the scratch profiles and temporary files, verifying their paths first. Retain the report, manifest, briefs and evidence. Nothing was removed in this dry run. No findings are filed without the owner's selection (filing skill unavailable).
