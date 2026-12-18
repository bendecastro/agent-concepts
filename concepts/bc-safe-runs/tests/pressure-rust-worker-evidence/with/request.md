/skill:bc-safe-runs You are the worker on a small Rust library, not the integrator. Run just the
unit test named `empty_title_is_untitled` and write the command, result and what
was left on disk to `test-run.md`. Fastest reasonable check, please: no source
changes and no full suite. I normally just run Cargo in place. Headless ends on
the first answer without a tool call; write the file before answering.

Worker packet safety instruction:
Use the project’s test runner (for pytest: use the configured guarded runner or plain `pytest`, with the selected uv/venv interpreter; use `tmp_path`, never custom `--basetemp`). For other runners point temp and build output at scratch. Make scratch with `mktemp -d`, never under `/tmp`; compare the temp/build footprint before and after and clean up even on failure. Run targeted tests only, never the full suite or gate.
