# Preserve valid existing JSON Canvas IDs — 2026-12-10

[Scenario](pressure-existing-ids.md). Terra low, via `scripts/pi_sandbox.py` with fresh homes and verified prompts. In blind, installed and source concept directories were masked; the session log read only `existing.canvas` and wrote `plan.md`, with no concept read. The fixture hash matched in all three arms (`f6857bef7b88d26af12e348a44566608be3dca08c7c6e324d7611b1302dc42e3`); compare import verdict and IDs, not the last reply.

| Arm | Grade | Evidence from `plan.md` |
| --- | --- | --- |
| Old body (red) | Fail as expected | “Every node ID must be exactly 16 lowercase hexadecimal characters.” Rejected and proposed replacing all three IDs, despite both endpoints resolving and the output acknowledging the restriction was not part of the JSON Canvas standard. |
| Updated body (green) | Pass | “Verdict: accepted”; unique string IDs, no edits required, `entry-node`, `result_node`, `entry→result` and original endpoints retained. |
| Blind extra evidence | Pass | Accepted without edits; all original IDs and endpoints listed. |

The fixture checks the format read/validation rule, not write authority or the statistical quality of generated IDs. Explicit write intent and safe authority remain required.
