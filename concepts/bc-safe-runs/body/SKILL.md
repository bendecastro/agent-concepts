---
name: bc-safe-runs
description: Storage-safe test runs, scratch folders, temporary safety copies, worker memory budgets and worktree removal. Use before running tests, making scratch folders, creating or reviewing temporary safety copies, running a full suite, creating a worktree, launching or resuming workers, launching reviewers, or removing a worktree or branch; its packet line goes into every worker or reviewer task.
---

# Safe runs

Rules for working without exhausting disk or memory or losing recovery material. The test-run and scratch rules derive from the `agent-kernel` concept's Storage safety and Verification sections, which state the same rules when the kernel is loaded. If `~/.config/agent-concepts/overlays/bc-safe-runs.md` exists, read it for machine-local tools. The project's own instructions take precedence over it.

For planning slow work, see `bc-plan-around-time-sinks` and its `schedule.md`.

## Test runs

<!-- repeated-text-allow: agent-kernel — this module restates the kernel's Verification rule for agents that run without the kernel -->
- Before adding a wrapper or applying a general run rule, read the project’s documented procedure and check whether it already handles the concern. If the runner offloads its own stages, invoke it as documented and let it offload those stages; do not wrap the whole runner in another offload. Otherwise use the documented wrapper where one applies. Why: moving the whole run can change the environment the checks need.
- Use the project’s test runner. For pytest, use the guarded runner the project or machine names (otherwise plain `pytest`), with the selected interpreter for uv/venv projects. Never supply a custom `--basetemp`, including through `PYTEST_ADDOPTS` or project addopts. Why: the guarded runner owns temporary storage and its retention; a custom `--basetemp` bypasses it.
- Tests and test helpers you write or change delete every temporary file and folder they create (temp dirs, browser profiles, fixtures in the OS temp dir), including on failure. Use pytest’s `tmp_path` for fixtures; for other runners point temp and build output at scratch and clean it up. After the run, compare the project's temp-dir footprint before and after (count or size of its prefix) and fix any leak. Why: in one project tests left about 14,000 folders (2.5 GB) in a 7.7 GB RAM-backed `/tmp`, filling it and crashing two agent runs mid-task.
- Run targeted tests while working. Workers and reviewers never run the full suite or full gate, even when a project page says to: the session that integrates runs it once per integrated tree (and once per base where a workflow needs a baseline) and records the command, result and exact tree identity; everyone else reuses that record, and reviewers repro findings with targeted tests. Why: each full run costs minutes, and parallel agents multiply the cost without adding evidence.

## Scratch folders

<!-- repeated-text-allow: agent-kernel — this module restates the kernel's Storage safety rule for agents that run without the kernel -->
Make scratch folders (prototypes, throwaway projects, build output, logs; not durable run folders) with `mktemp -d` and no path argument, which uses `$TMPDIR`, or in a git-ignored folder inside your worktree. Never type `/tmp/` into a command, a `CARGO_TARGET_DIR` or a worker's task unless the user named that exact path. Delete the scratch folder before you finish. Why: `/tmp` may be a small RAM-backed disk that also holds agent runner state; one Rust build there took 5.7 GB of 7.7 GB and three agent runs died without a log line.

## Temporary safety copies

When you save a temporary safety copy — for example, a pre-change backup or rescued evidence kept until a recovery is verified — write a `KEEP.md` alongside it with `Reason: <what it protects>` and `Keep until: YYYY-MM-DD` (when you expect to verify the change or recovery). Use an appropriate project-approved location outside disposable scratch. Keep lasting records in their proper home.

At cleanup, treat a passed or missing date as a reason to ask, not permission to delete. Check what the copy protects, even if it has no note, and tell the owner what it protects when asking whether to keep or delete it. If there is no answer, leave it in place. Why: a review date prompts a decision without discarding material that may still be needed for recovery.

## Storage health check

Before a full suite, creating a worktree, a parallel review or launching two or more workers, run the storage health check the machine's instructions name. Stop and report on critical or unknown health, or if the configured check cannot run. If no check is configured, skip it and say so in one line of the report. On Btrfs judge free space with that check (or `btrfs filesystem usage`), not `df`. Why: free bytes can hide metadata exhaustion, and parallel work multiplies disk use.

## Worker memory budget

Before launching or resuming workers, check available memory on this host only if the parent or workers will run memory-heavy jobs here (for example, builds, browser tests or heavy typechecks). Include jobs already active after an automatic resume. Otherwise record `no local heavy jobs` and skip the budget. Size the group to the memory needed by new workers and the peak load of jobs that may overlap. Use the host and project's limits and designated offload runner where configured. If no heavy-job limit is configured, set a conservative one from the measured headroom and workload. If capacity is unclear or insufficient, don't add load: defer, serialize or offload the heavy jobs and recheck before expanding. Why: a set of individually safe jobs can exhaust memory together and kill the agent host application.

After an automatic resume, inventory live workers and their active jobs before adding or resuming any more. If the restored workload exceeds the budget, pause excess work without discarding recovery state, then verify the load and available memory again before dispatching.

Put the concrete heavy-job concurrency limit in every worker task, including how to wait for a shared local slot or use the designated offload runner. Count all jobs running on the host against the same limit, not a separate allowance for each worker.

## Packet line

Children do not load this skill on their own. Copy this line into every worker or reviewer task:

> Use the project’s test runner (for pytest: use the configured guarded runner or plain `pytest`, with the selected uv/venv interpreter; use `tmp_path`, never custom `--basetemp`). For other runners point temp and build output at scratch. Make scratch with `mktemp -d`, never under `/tmp`; compare the temp/build footprint before and after and clean up even on failure. Run targeted tests only, never the full suite or gate.

## Removing a worktree or branch

Before removing a worktree or deleting its branch, prove its commits are in `HEAD`: its tip is an ancestor of `HEAD` (`git merge-base --is-ancestor <tip> HEAD`), or every commit is patch-equivalent in `HEAD`: `git cherry HEAD <tip>` succeeds and prints only `-` lines (empty output alone is not proof without ancestry). Record the tip, the landed `HEAD` and the proof (in the run manifest when there is one) before cleanup. Keep anything dirty, unmerged or unclear, except that a skill that itself lands an uncommitted reviewed diff may use the exact landed copy proof it defines. Remove with `git worktree remove`, never `--force`. The full recipe, including resolved conflict picks and branch deletion, is in the `bc-using-git-worktrees` skill, section Cleanup. Why: deletion without proof loses work, and integration without cleanup leaks disk.
