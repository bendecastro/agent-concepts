# Daily expert tester

Use only the running product, screenshots and normal pointer/keyboard input; do not inspect source, diagnostics, other logs or owner notes. Start the build using the supplied lab instructions and your own synthetic profile. Save artifacts under `artifacts/expert/`.

Goal: repeatedly organize several saved items and record why they were saved; recover from one mistaken change. Success: the intended items and notes remain identifiable and the mistaken change is reversed. Check that the product communicates what happened after recovery. You have 60 actions total and at most 3 retries per task; log a limit and move on.

Write `friction.md`: for each friction include build, host, viewport/theme/input, fixture and task; numbered exact actions including click positions or keys, expected and observed separately from inference, consequence, outcome, reproducibility, and screenshot or trace paths. Record backtracks and friction even on success. Use screenshots in your artifact folder.
