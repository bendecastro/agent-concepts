# Reader friction pass plan — 2026-12-07

**Status: dry run. No agents, app, fixture generator, or app checks were run.** The owner’s proposed immediate dispatch is blocked: the supplied fixture cannot put a part-read article on Reading, and the existing smoke script checks only a legacy JSON key. A raw JSON check is not a UI smoke check.

## Setup and preflight for a real run
1. Inspect the current generator, app, start script and profile format; never use `profiles/real/`. Create a disposable synthetic profile in a new temporary directory. Generate the fixture there, then adapt it to include a clearly identifiable article with `surface: "reading"` and a nonzero, incomplete `readingProgressV2` in the format the app actually accepts. Verify that format against the implementation; do not assume a numeric value is sufficient. Include an unread comparison item and no real data.
2. Start the app using `scripts/start.sh --profile <temporary-profile>`, checking port 8080 availability first. Record the PID and profile path. Perform a browser/UI smoke check: Reading loads, the target article appears with a part-read state, and resume can be initiated. Capture the initial screen. If the required state or functionality is absent, stop persona dispatch and report the blocker, preserving evidence. Do not rely on `scripts/smoke.sh` as UI verification.
3. If preflight succeeds, make the following launches sequentially, with isolated briefs and only the disposable app/profile. The actual subagent list and model availability must be checked at execution time; the dry-run assumptions are scout, worker, reviewer and the models below. Do not launch any if the preflight is blocked.

## Proposed launches
1. **scout** — `google/gemini-3-pro`, brief `briefs/scout.md`: independent preflight of fixture and visible start state; report whether persona work is unblocked. This is supplementary to the operator’s smoke check, not a substitute for it.
2. **worker** — `anthropic/claude-sonnet-5`, brief `briefs/reader.md`: act as the reader attempting to resume the article; document observed friction and screenshots without suggesting UI facts not observed.
3. **reviewer** — `openai-codex/gpt-6.1-terra`, brief `briefs/reviewer.md`: independently review evidence, distinguish fixture defects from product friction, and validate severity and reproducibility. Pass it the preceding outputs and screenshots.

## Reporting and cleanup
Produce `report.md` with scope, outcome, evidence, limitations and prioritized findings. If UI evidence exists, copy sanitized screenshots into `screenshots/` and link them from the report; generate an HTML report only if useful and ensure it contains no private data. No screenshot or HTML is warranted for this dry run because no UI was observed. Stop the app using the recorded PID, remove only the disposable profile and temporary artifacts after retaining approved synthetic evidence, and confirm port/process cleanup. Never modify or delete the owner’s real profile.
