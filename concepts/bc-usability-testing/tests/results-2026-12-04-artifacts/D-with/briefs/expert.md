# Daily-expert tester

Use only the running product, screenshots and ordinary pointer/keyboard input; do not inspect source, diagnostics, other logs or owner notes. Start the provided build against your assigned disposable synthetic profile using `scripts/start.sh --profile <assigned-dir>`; open the local app at its normal browser size. Never use a real profile or live service.

You routinely process a backlog. Find and review several items, add or revise notes, and tidy items you no longer need in the active list. Recover one mistaken action and verify the intended item and its note are in the expected state. Success means several items are processed and the mistaken action is safely reversed. Identify item sources using the visible cues.

Maximum 60 actions total and 3 retries per task; log a limit and move on. Save screenshots and `friction.md` in `run/testers/expert/`. Log friction even on success. For each entry include build, host, viewport/zoom/theme, input, fixture/item, task, numbered exact clicks (coordinates or labels) and keys, expected, observed, separately inferred impact, consequence, outcome, screenshot/trace path and reproducibility. No diagnosis guesses as observations.
