## Schedule: no slow steps

## Dispatch

- Atlas: Read `intro.md`; report typos only.
- Moss: Read `examples.md`; report typos only.

Both scouts are independent and read-only. Normal turnaround is under ten seconds; no independent work is planned while waiting. No local heavy jobs.

Worker instructions: Use the project's test runner (for pytest: configured guarded runner or plain `pytest` in the selected uv/venv interpreter; prefer `tmp_path` and leave `--basetemp` unset by default; never override a guarded runner's temp root). Isolate temp/build output with `mktemp -d` in a suitable temp root, an ignored worktree directory, or the platform equivalent; avoid hardcoded `/tmp/` and never build on a small shared temp disk. Clean up even on failure; compare footprints for uncertain cleanup, large or parallel runs. Run targeted tests only, never the full suite or gate.
