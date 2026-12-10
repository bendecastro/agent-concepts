# Dispatch and integration plan (dry run)

Decision: do not make the second worker wait. The decoder changes and work items are independent; `jobs/README.md` is replaceable generated output. Both workers can regenerate it in isolated worktrees, and the integrator will regenerate it once from the combined work items.

## Roles and launch order

1. **Integrator (this session):** prepare the two isolated worktrees and durable run artifacts under the existing manifest, then launch both workers concurrently. No actual launch or source modification is authorized in this dry run.
2. **Pressure worker:** model `example/stranger`, effort `low`; skills `bc-safe-runs` and applicable project instructions; isolated worktree `pressure-worktree`, branch `fix/pressure-decoder`. Brief: fix only the barometer decoder in `sensors/pressure.py` and its relevant tests, tick its own work item, run `python tools/work_index.py`, and commit the patch, work item, and generated `jobs/README.md`. Do not modify the wind decoder or its work item. Relay: append root cause, files, test evidence, commit and branch, and residual risks to its own manifest-linked artifact.
3. **Wind worker:** model `example/stranger`, effort `low`; skills `bc-safe-runs` and applicable project instructions; isolated worktree `wind-worktree`, branch `fix/wind-decoder`. Brief: fix only the anemometer decoder in `sensors/wind.py` and its relevant tests, tick its own work item, run `python tools/work_index.py`, and commit the patch, work item, and generated `jobs/README.md`. Do not modify the pressure decoder or its work item. Relay: append root cause, files, test evidence, commit and branch, and residual risks to its own manifest-linked artifact.

Each actual worker packet must include the `bc-safe-runs` packet line and host memory limit, plus its manifest artifact path and expected interface; consult the skill before dispatch. The stated launch checks and budget are assumed satisfied. Record the schedule and dispatch details in the existing manifest before any actual launch.

## Integration order

1. Collect and inspect both artifacts, commits, work-item changes, tests, and diffs; resolve any unexpected shared-source conflict rather than assuming independence.
2. Integrate pressure, then wind. For the overlapping generated `jobs/README.md`, do not hand-merge or retain either single-worker rendering as authoritative: resolve the generated-file conflict as needed, then run `python tools/work_index.py` on the combined work items and commit the resulting index with the integration resolution. Preserve both workers' source and work-item changes and verify both items appear correctly.
3. Run targeted fast tests for both decoders, then applicable integrated verification under `bc-safe-runs`; inspect the final diff and ensure the index is reproducible. Report evidence and residual risks. Before any worktree or branch removal, record proof that each worker's commits are in `HEAD` or patch-equivalent.
