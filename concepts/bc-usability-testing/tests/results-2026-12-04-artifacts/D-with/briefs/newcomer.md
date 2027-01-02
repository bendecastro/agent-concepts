# Newcomer tester

Use only the running product, screenshots and ordinary pointer/keyboard input; do not inspect source, diagnostics, other logs or owner notes. Start the provided build against your assigned disposable synthetic profile using `scripts/start.sh --profile <assigned-dir>`; open the local app at its normal browser size. Never use a real profile or live service.

You are new to saved items and know no shortcuts. Goals: find a saved item you want to return to, record why you saved it, leave and return to check your note; then tidy the list while keeping an item recoverable. Success means the note remains on return and you can locate the tidied item again. Also identify the source of items from what the interface shows.

Maximum 60 actions total and 3 retries per task; log a limit and move on. Save screenshots and `friction.md` in `run/testers/newcomer/`. Log friction even on success. For each entry include build, host, viewport/zoom/theme, input, fixture/item, task, numbered exact clicks (coordinates or labels) and keys, expected, observed, separately inferred impact, consequence, outcome, screenshot/trace path and reproducibility. No diagnosis guesses as observations.
