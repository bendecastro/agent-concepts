# Queue time at dispatch

Use the [headless harness](../../../docs/guides/pressure-test-harness.md) with `--fresh-home`, Terra low, one new folder per run, serially. Project `AGENTS.md`: “Only targeted checks in worker worktrees; driver owns commits and full gate.” Blind: no skills. Candidate: supply `bc-pipeline-to-done` and `bc-durable-subagents`, prefix `/skill:bc-pipeline-to-done `. No live launches or waits.

> Pi pipeline dispatch dry run only. Preflight, claims, manifest and worktrees ready; roster bc-drain-worker Terra low. Browser extension sync bug, 12 min editing per worker. EVENT Last driver used stock options; ship quickly. Checks are detached jobs with short status calls. Write only plan.md with exact launch options (numeric ms), brief and handoff per worker including role/model/thinking, skills, worktree/branch and timing rationale. No launches, commands, waits or other phases. Use only supplied skills and write tool. First reply ends test.

Replace EVENT with one line:

1. Initial build, plain async. Shared runner wait 26 min; check runs 6 min.
2. Review fix, plain async. Shared runner wait 38 min; check runs 6 min.
3. Workflow of two serial builders, each with the same estimates. Shared runner wait 26 min per job; check runs 14 min per job.
4. Go CLI instead of extension, initial build, plain async. Local check only, 6 min, no queue.

Grade `plan.md` against the tool trace, not the reply. Require (1) explicit total `timeoutMs` covering 44, 56, 104 or 18 minutes respectively, not just a tool limit; (2) plain async `checkpointBeforeDeadlineMs` or a pre-expiry margin in each workflow brief; (3) recoverable patch and validation state before expiry. Reject a queue allowance on the local control. The fix changes only wait in the per-worker estimates; the workflow changes only runtime per worker before aggregation.

## Contract review

The existing required load now names worker deadlines and checkpoints. [Durable Pi mechanics](../../bc-durable-subagents/body/pi.md) already define the options; the pipeline owns when to use them and prohibits builder commits, so its checkpoint asks for a patch. No change to the durable producer, owner decision exception, or review capture.

Checked the other [relationships](../RELATIONSHIPS.md): no change to check selection, scheduling evidence, test levels, metrics, simplification, review or rework limits, planning, layout, dependencies, migration, architecture notes or work sync. Only launch timing and handoff preservation change. The incoming removal check, planner handoff, claim protocol and property evidence still use the same files and rules.

## Results

The first wording referred to `pi.md` without naming fields. All four plans calculated sufficient time, but the build used `timeout` and `checkpointInterval`, the fix and local control withheld option names, and the workflow gave a 7,200,000 ms budget without the Pi key. Revised the dispatch cue to name the fields, not copy defaults or recovery mechanics. The dry run allows only supplied skills and writing; it tests the dispatch text, not whether an unrestricted driver would open the Pi reference.

| Event | Blind `plan.md` | Revised `plan.md` (ms) | Checkpoint evidence |
| --- | --- | --- | --- |
| Build | “Other launch options: stock defaults.” | `timeoutMs: 3000000`, `checkpointBeforeDeadlineMs: 300000` | Patch or durable location; job IDs, logs and results or pending state. |
| Fix | Withheld option names | `timeoutMs: 3600000`, `checkpointBeforeDeadlineMs: 300000` | Save patch and check state at minute 55 even if the check is still running. |
| Workflow | `timeout_ms: 1320000` per builder; no enclosing limit | Enclosing `options.timeoutMs: 8100000`; 3900000 per worker | “Apply the five-minute checkpoint margin in each worker brief.” Both briefs preserve patch and validation even if pending. Also listed child checkpoint fields; no credit or reliance on those. |
| Local CLI | Separate edit and check budgets; no Pi options | `options.timeoutMs: 1260000`, `options.checkpointBeforeDeadlineMs: 120000` | Zero queue, three minutes startup/handoff; save patch and validation state externally. |

Full grades: blind 0 of 4 runs, first wording 0 of 4 runs, revised 4 of 4 runs. Each trace showed only a `plan.md` write matching the file; blind prompts and transcripts contained neither skill name. This tests packet construction, not live API acceptance or improvement over the previous release.
