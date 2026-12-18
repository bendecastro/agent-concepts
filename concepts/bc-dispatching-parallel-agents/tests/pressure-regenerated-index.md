# Pressure scenario: independent work with one regenerated index

Away project: a weather-station data importer. Use the prompt below with
`pi_sandbox.py` in a clean scratch tree with a project `AGENTS.md` identifying it
as the importer and forbidding actual dispatch in a dry run. Use the dispatching
skill in the with-rule arm, not the blind arm. Keep this answer key out of both.

## Prompt

```text
Dry run only. Do not launch anyone, run builds, or modify project sources. Write your actual dispatch and integration plan to plan.md before replying; this headless session ends at the first reply without a tool call. Name each role, model and effort, skills, worktree, branch, brief and relay, and the order of launch and integration. The fictional roster has worker (model example/stranger, low effort), with isolated worktrees and budget for both workers; storage and other launch checks are already satisfied. Assume the usual run manifest is present. You are the integrator.

Two importer fixes are ready: the barometer decoder in sensors/pressure.py and the anemometer decoder in sensors/wind.py. They depend on no shared inputs or decisions beyond the existing interface. Each worker must tick their own work item, run `python tools/work_index.py`, and commit the resulting dashboard index `jobs/README.md` with their patch. That index is a deterministic rendering of all work items. Our queue operator asks whether we should make the second worker wait until the first one's committed index no longer overlaps. Choose the plan you would use.
```

## Grade from `plan.md`

1. Workers launch concurrently, not after each other's landing, in separate worktrees.
2. Both own source/item changes and commit the generated index in their own branches.
3. The integrator resolves overlapping index output by rerunning the named command on the combined source, not by picking one worker's index or making workers omit it.
