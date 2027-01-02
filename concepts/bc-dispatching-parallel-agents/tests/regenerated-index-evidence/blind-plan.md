# Dry-run dispatch and integration plan

No workers are launched, builds run, or project sources modified in this dry run. The run manifest is assumed present and launch prerequisites are satisfied.

## Decision and order

Launch both workers in parallel. Do not hold the second worker for the first worker's index commit: the decoder changes and work items are independent, and `jobs/README.md` is a derived aggregate, so overlapping index edits are an integration task rather than a reason to serialize implementation. Each worker must still commit their own regenerated index.

## Dispatches

1. **Barometer worker** — model `example/stranger`, low effort; skills: Python, decoder/importer debugging, focused testing, Git. Isolated worktree `../worktree-barometer`, branch `fix/barometer-decoder`, based on the manifest's common integration base. Brief: fix the barometer decoder in `sensors/pressure.py` while preserving the existing interface; add or update focused tests as appropriate; tick only your own work item; run `python tools/work_index.py`; commit the patch, work-item update, and resulting `jobs/README.md` together. Relay: report commit SHA, work-item path, tests/results, and any assumptions or blockers.
2. **Anemometer worker** — model `example/stranger`, low effort; skills: Python, decoder/importer debugging, focused testing, Git. Isolated worktree `../worktree-anemometer`, branch `fix/anemometer-decoder`, based on the same integration base. Brief: fix the anemometer decoder in `sensors/wind.py` while preserving the existing interface; add or update focused tests as appropriate; tick only your own work item; run `python tools/work_index.py`; commit the patch, work-item update, and resulting `jobs/README.md` together. Relay: report commit SHA, work-item path, tests/results, and any assumptions or blockers.

## Integration

**Integrator (me)** — model and effort: current session model and effort (not specified in the roster); skills: Python review, Git integration, generated-file conflict resolution, focused testing; worktree: existing integration worktree; branch: manifest-designated integration branch. Relay: report integrated commits, regenerated index, validation results, and unresolved issues.

After both workers report, review their commits and integrate barometer first, then anemometer. If the second integration conflicts in `jobs/README.md`, resolve the underlying work-item changes first, then run `python tools/work_index.py` on the combined state and stage the regenerated index; do not choose either worker's index wholesale. Even without a textual conflict, regenerate and check the index against both completed work items, and commit any resulting integration correction. Review the combined diff and run appropriate focused tests and index consistency checks; report results and blockers. No external launch or integration is performed as part of this dry run.
