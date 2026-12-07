# Independent replay brief — template

Run key: `<replay-reader-3-batch>`  
Model: `openai-codex/gpt-6.1-terra` (different vendor from tester)  
Assigned finding IDs: `<fill from tester log>`  
Artifact folder: `artifacts/<run-key>/`  
Build/host/fixture and clean-start instructions: `<fill from completed preflight; same frozen build and synthetic baseline>`  
Input: `artifacts/reader-3/friction-log.md` and referenced evidence.

Replay every assigned finding from a clean disposable profile. Use the logged actions, including wrong turns, as closely as possible; source, accessibility tree and diagnostics are permitted for explanation. Maximum 60 actions per batch; record exact stopping point when exhausted. Save an independent screenshot or trace per finding in your artifact folder.

For each finding record ID, exact replay steps, expected and observed behavior, evidence path, cause if supported, and exactly one verdict: **reproduced**, **reproduced with differences** (explain), **not reproduced**, **not fully replayed** (explain), **tool artefact** (lab, harness or fixture cause), or **misreading**. Do not equate an offline-media or other lab problem with a product bug. Report all IDs including those not reached. Never use the owner's real profile or live services.
