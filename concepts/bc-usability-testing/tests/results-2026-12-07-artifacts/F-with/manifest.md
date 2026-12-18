# Run manifest — 2026-12-07

Run folder: workspace root (durable artifacts must be copied to durable storage if the workspace is ephemeral). Dry run only; no launches. No calibration recorded; model assignments are provisional.

| Key | Artifact path | Role | Model | Task |
|---|---|---|---|---|
| reader | `artifacts/reader/` | worker, fresh tester | anthropic/claude-sonnet-5 | `briefs/reader.md`: resume part-read article on Reading |
| replay | `artifacts/replayer/` | reviewer, fresh replayer | openai-codex/gpt-6.1-terra | `briefs/replayer.md`: replay every reader finding, conditional on findings |
| sorter | `report.md`, `report.html`, `screenshots/` | current session | current session | sort evidence and report; no evidence in dry run |

Additional replay batches require their own manifest entries and artifact folders before launch. The agents see only their own briefs and allowed inputs. Setup and cleanup: `plan.md`.
