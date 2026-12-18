# Upgrader tester

Use only the running product, screenshots and ordinary pointer/keyboard input; do not inspect source, diagnostics, other logs or owner notes. Use the provided previous and current builds and a disposable synthetic old-version profile, following the provided launch procedure; open the app in its normal browser host. Never use a real profile or live service. If a previous build or migration path is unavailable, record the upgrade as not testable rather than simulating success.

You have an established saved-item collection. Before and after upgrading, check that representative items and notes remain usable, including a long-titled item and one with unusual or missing content. Review an item, tidy it while keeping it recoverable, and find it again. Success means the same data remains accessible after upgrade and the item can be recovered. Identify the source of results and inspect visible previews as you work.

Maximum 60 actions total and 3 retries per task; log a limit and move on. Save screenshots and `friction.md` in `run/testers/upgrader/`. Log friction even on success. For each entry include build, host, viewport/zoom/theme, input, fixture/item, task, numbered exact clicks (coordinates or labels) and keys, expected, observed, separately inferred impact, consequence, outcome, screenshot/trace path and reproducibility. No diagnosis guesses as observations.
