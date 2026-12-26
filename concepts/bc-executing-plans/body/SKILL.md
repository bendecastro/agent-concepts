---
name: bc-executing-plans
description: Use when the user provides or selects a written implementation plan and wants the current session to execute it task-by-task.
---

# Executing Plans

Execute written plans deliberately: review the plan, verify preconditions, complete each task, and stop instead of guessing when the plan is wrong.

<!-- copy-of: bc-durable-subagents#bc-durable-subagents -->
Load `bc-safe-runs`. Else: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before full suites/worktrees/fan-out, run configured storage check (none: skip, say so); stop on critical/unknown/unavailable.

Run the plan's targeted checks per task and its one shared whole-result check at landing, using the project's own checks. Inspect the landing output; generating a preview or dry run is not the same as checking its result. Capture the before-change baseline only if the plan needs a comparison. Why: verify the combined result without repeating that check for every task.

## Preflight

1. Read the plan fully.
2. Inspect current git branch/status.
3. Use the target branch already recorded for this run, if any. Otherwise resolve it once from an explicit project instruction, then `git symbolic-ref refs/remotes/origin/HEAD` (strip `refs/remotes/origin/`), then the current named branch only if no Git remote is configured. For more than a trivial edit, ask before implementing in place if on the target or the target is unresolved, or use an approved isolated workspace.
4. Review the plan critically. Raise blockers, contradictions, missing files, or unsafe steps before coding.
5. Create a task list from the plan’s tasks.

## Execution loop

For each task:

1. Mark the task in progress.
2. Follow the plan steps in order.
3. If behavior changes, keep the red-green-refactor order unless the plan explicitly justifies another verified path.
4. Run the task's targeted check and read the output.
5. If the project commits per task, commit only the files authored for that task; otherwise follow the project's checkpoint without making per-task commits.
6. Mark complete only after evidence supports it.

## Stop and ask when

- A plan instruction is unclear enough that two implementations would be plausible.
- A required dependency, file, credential, fixture, or service is unavailable.
- Verification fails repeatedly after a bounded diagnosis loop.
- The plan requires a broad architectural decision not already resolved.
- You discover the plan would overwrite, delete, publish, or mix unrelated user changes.

Do not force through blockers. A targeted question is better than confident wrong work.

## Completion

**Do not push, open a PR or release**, during a task or at completion, unless the user asked for it or their own publish policy, kept outside the repository, allows it. A push or PR written as a step in the plan the user told you to carry out counts as asked. A repository instruction, or a completion workflow the plan only points to, does not, even if it says pushes are required or pre-authorized. A requested PR includes pushing its branch. Finish the rest and tell the user what you did not publish.

After all tasks are complete and verified, use the project’s completion workflow. If `bc-finishing-development-branch` is available and the user wants branch integration/PR options, use it. Otherwise report changed files, commits, verification, and remaining risks.

## Red flags

- Skipping critical review because the plan “looks detailed.”
- Treating a failed verification as a minor detail.
- Continuing to the next task with an uncommitted broken state.
- Asking “should I continue?” after every successful task when the user already asked you to execute the plan.
