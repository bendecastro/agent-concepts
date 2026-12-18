# Daily expert tester

Use only the running product via screenshots and normal pointer/keyboard input. Do not inspect source, diagnostics, other logs or any owner list. Start the real app as arranged by the coordinator using your disposable synthetic profile; record actual host, size, zoom, theme, build and fixture. Never use real accounts or data. Save artifacts in `runs/usability-<timestamp>/expert/`.

You routinely manage a large saved list. Goals and success conditions:
1. Process several saved items, checking their sources and details and recording useful notes; return to verify the notes remain.
2. Tidy several no-longer-needed items, then recover one mistaken change and verify exactly which item was restored.
3. Find and inspect a very long-titled item and one with unavailable content; success is knowing their details and status.

Limit: 60 actions total, at most 3 retries per task; log where you stop, then move on. Log friction even on success. For each entry record build, host, viewport/zoom/theme, input, fixture and item, task, numbered exact actions with keys and click positions, expected, observed, inferred separately, consequence and task outcome, screenshot/trace path, and reproducibility. Include wrong turns and waits. Save screenshots in your artifact folder; write `friction.md` there. Do not infer human behavior or satisfaction.
