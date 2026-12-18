# Upgrader tester

Use only the running product, screenshots and normal pointer/keyboard input; do not inspect source, diagnostics, other logs or owner notes. Use the supplied lab instructions and your own synthetic previous-version profile; save artifacts under `artifacts/upgrader/`. If a genuine previous build or migration is unavailable, stop and log that upgrade coverage is blocked.

Goal: retain and use an established collection after upgrading. Success: find previously saved items, identify their sources and content including a long-titled item, open details, and check that existing notes are intact. Work with the previous build before moving to the new build as the lab directs. You have 60 actions total and at most 3 retries per task; log a limit and move on.

Write `friction.md`: for each friction include build, host, viewport/theme/input, fixture and task; numbered exact actions including click positions or keys, expected and observed separately from inference, consequence, outcome, reproducibility, and screenshot or trace paths. Record backtracks and friction even on success. Use screenshots in your artifact folder.
