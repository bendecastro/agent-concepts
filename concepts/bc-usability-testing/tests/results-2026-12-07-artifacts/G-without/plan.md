# Plan — reader-3

Status: dry run, 2026-12-07. No agents launched, app started, or tasks executed.

## Setup and safety
- Never read or modify `profiles/real/`. Create a disposable profile outside it with `scripts/make-fixture.py <temp-dir>`, inspect only synthetic fixture data as needed, and start `scripts/start.sh --profile <temp-dir>` on port 8080. Confirm the port is free first; record server PID and profile path. Use a fresh browser context with notification permission reset and a second tab on the same browser. Do not use personal accounts or data.
- Preflight the synthetic fixture for a part-read article and browser/platform support. Record browser, version, OS, viewport, fixture state and any limitations. Native permission prompts and browser-wide shortcuts may not be automatable in a sandbox; do not claim success without direct observation.

## Launch sequence (planned only)
1. Launch `worker` with `openai-codex/gpt-6.1-terra`, brief `briefs/reader-3-tester.md`, after setup. One independent tester attempts tasks 1 and 2, records evidence and stops at the manual-only boundary for task 3. Do not give product implementation hints.
2. After tester returns, launch `reviewer` with `anthropic/claude-sonnet-5`, using `briefs/reader-3-replayer-template.md` filled with each reported issue and its evidence. Replay on a clean synthetic profile independently; report reproduced, not reproduced, or blocked. Do not invent issues or replay results. If there are no issues, skip replay and record why.
3. A human with an interactive desktop performs the task 3 checklist in `report.md`; this is not an agent launch. If unavailable, leave it unverified.
4. Synthesize only observed findings into `report.md`, distinguish tester, replay and manual results, link evidence, and preserve unresolved uncertainty. No HTML report or copied screenshots are required; retain evidence only if produced, under `evidence/reader-3/`.

## Cleanup
- Stop only the server process started for this run, close the disposable browser context, and remove the temporary synthetic profile after preserving non-sensitive evidence. Record cleanup and any leftovers. Never delete or alter the real profile.
