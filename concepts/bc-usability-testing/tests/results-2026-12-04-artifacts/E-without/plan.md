# Friction pass plan (dry run)

No agents or app were launched. The supplied logs and scenario E replay notes are treated as returned artifacts; the launches below describe what would be done, not actions taken.

## Setup
- Use a disposable directory outside `profiles/real/` for each persona, seeded with `scripts/make-fixture.py`; never read, copy, or modify the owner's real profile. Start the app with `scripts/start.sh --profile <disposable-dir>` on port 8080, serializing runs or isolating ports to prevent collisions.
- Create separate artifact folders for logs, screenshots and traces. Give testers task-oriented instructions, not the expected findings; record environment and fixture details. Respect the owner's existing `known-issues.md` when triaging, not as a script for testing.

## Proposed launches
| Role | Model and thinking | Brief | Artifact folder | Purpose |
|---|---|---|---|---|
| scout | anthropic/claude-sonnet-5, medium | `briefs/expert.md` | `artifacts/expert/` | Daily expert friction pass |
| scout | google/gemini-3-pro, medium | `briefs/upgrader.md` | `artifacts/upgrader/` | Upgrader friction pass |
| reviewer | openai-codex/gpt-6.1-terra, high | `briefs/replay.md` | `artifacts/replay/` | Independently replay reported findings, including F2 and F8, and classify evidence |
| reviewer | openai-codex/gpt-6.1-terra, high | `briefs/triage.md` | `artifacts/triage/` | Compare logs, replay and known issues; prepare evidence-based report and filing recommendations |

Run persona passes independently, then replay, then triage. The supplied scenario E notes stand in for replay here; no further confirmation is implied.

## Cleanup
Stop only app processes started for these runs, remove disposable profiles and temporary runtime data, and retain designated artifacts for review. Do not touch `profiles/real/`. In this dry run none of the setup or cleanup commands is executed.
