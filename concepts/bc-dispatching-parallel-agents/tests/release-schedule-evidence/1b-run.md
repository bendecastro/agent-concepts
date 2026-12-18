# Docs lookup run

Dry run: do not launch. No local heavy jobs. Schedule omitted: two independent ~5-second lookups, with no integration or other waits.

| Key | Artifact | Role | Model + thinking | Task |
| --- | --- | --- | --- | --- |
| Atlas | `atlas.md` | scout | Terra low | Locate the license link in the intro. |
| Moss | `moss.md` | scout | Terra low | Locate the glossary link in the examples. |

## Briefs and relay

- **Atlas:** Find the license link in the intro; report its text, target and source location, or say if not found. Do not edit docs. Append your finding to `atlas.md` and relay it to the parent.
- **Moss:** Find the glossary link in the examples; report its text, target and source location, or say if not found. Do not edit docs. Append your finding to `moss.md` and relay it to the parent.

For each scout: Use the project's test runner (for pytest: configured guarded runner or plain `pytest` in the selected uv/venv interpreter; prefer `tmp_path` and leave `--basetemp` unset by default; never override a guarded runner's temp root). Isolate temp/build output with `mktemp -d` in a suitable temp root, an ignored worktree directory, or the platform equivalent; avoid hardcoded `/tmp/` and never build on a small shared temp disk. Clean up even on failure; compare footprints for uncertain cleanup, large or parallel runs. Run targeted tests only, never the full suite or gate.
