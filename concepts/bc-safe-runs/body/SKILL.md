---
name: bc-safe-runs
description: Storage-safe test runs, waits on long commands, scratch folders, temporary safety copies, worker memory budgets and worktree removal. Use before starting any command you expect to take more than a few minutes (a gate, build or training run) or running a full suite, running tests, making scratch folders, creating or reviewing temporary safety copies, creating a worktree, launching or resuming workers, launching reviewers, or removing a worktree or branch; its packet line goes into every worker or reviewer task.
---

# Safe runs

Rules for working without exhausting disk or memory or losing recovery material. If `~/.config/agent-concepts/overlays/bc-safe-runs.md` exists, read it for machine-local tools. The project's own instructions take precedence over it.

For a written plan or run manifest, see [the Schedule format](schedule.md).

## Test runs

<!-- repeated-text-allow: agent-kernel — this module restates the kernel's Verification rule for agents that run without the kernel -->
- Before adding a wrapper or applying a general run rule, read the project’s documented procedure and check whether it already handles the concern. If the runner offloads its own stages, invoke it as documented and let it offload those stages; do not wrap the whole runner in another offload. Otherwise use the documented wrapper where one applies. Why: moving the whole run can change the environment the checks need.
- Before you first send a project's code to computers another company runs (rented machines, a hosted runner or sandbox), and before you add a paid machine or move to a larger paid plan, get the user's yes, naming the company and the cost. A runner that the project's or the user's instructions name for this project already has that yes for the code, not for new costs. If only such a machine can do what the user asked, for example in the time they gave, start the slower run here and, without waiting for it, end your reply with that question. Without an answer, run the work here or leave it undone, and say so. Why: copied code cannot be called back, and a larger plan keeps costing money after the run.
- Give every command you send to a shared machine pool or queue a time limit of at least 5 minutes, also when it normally takes seconds. Why: the limit also counts the wait for a machine, and a killed run loses its place.
- Use the project’s test runner. For pytest, use the guarded runner the project or machine names (otherwise plain `pytest`), with the selected interpreter for uv/venv projects. Leave `--basetemp` unset by default, including in `PYTEST_ADDOPTS` and project addopts. Do not override a guarded runner's temp root: the runner owns temporary storage and retention.
- Tests and test helpers you write or change delete every temporary file and folder they create, including on failure. Prefer pytest's `tmp_path` for fixtures; for other runners point temp and build output at scratch. When cleanup is uncertain or runs are large or concurrent, measure the project's temp footprint before and after (prefix count or size) and fix any leak. Why: one project leaked about 14,000 folders (2.5 GB), filling a shared temp disk and crashing two agent runs.
- Run targeted tests while working. Workers and reviewers never run the full suite or full gate, even when a project page says to: the session that integrates runs it once per integrated tree (and once per base where a workflow needs a baseline) and records the command, result and exact tree identity; everyone else reuses that record, and reviewers repro findings with targeted tests. Why: each full run costs minutes, and parallel agents multiply the cost without adding evidence.

## Long waits

- When a command will take longer than a few minutes, or you would otherwise keep checking on it, start it in the background with an exit marker (for example `nohup sh -c '<command> > <log> 2>&1; echo $? > <marker>' &`) and a completion notification where the harness has one (its wake or notify). Put the notice on a watch, not on the job: run the bounded loop below as a second background command that ends when the marker appears or at a time clearly past the job's usual one (if unknown, pick one and say it). That time ends the watch, never the job: do not use it as a limit on the job. A command sent to a shared pool or queue still gets its own limit (see Test runs), set well past the watch. If the harness only has timers, set one for that moment and cancel it when the job finishes. Why: a job stuck in a queue never finishes, so it never sends a notice. Then, before any wait, do the independent work: the user's other requests in the same message, then the next task. Do not hold that work back to add the job's result; say the job is still running and where its marker is.
- If the harness has no notification, wait only once that work is done, with one bounded command on the marker, for example `i=0; while [ ! -f <marker> ] && [ $i -lt <limit> ]; do sleep <n>; i=$((i+1)); done`. GNU `timeout` is not on every platform. Never wait with repeated `sleep` commands, one call after another.
- When the watch, loop or timer ends, read the marker first. If it is missing, read the queue or log. Then report what you found. Late is not failed: do not stop or restart the job for it.
- A short command runs in the foreground as usual.

Why: a parent session blocked in a wait cannot answer the user or start anything else; one drain sat blocked for about 80 minutes.

## Scratch folders

Use an isolated scratch folder for prototypes, throwaway builds and logs, not for durable run records. On Unix, default to `mktemp -d` with no path argument when `$TMPDIR` is suitable, or a git-ignored directory inside the worktree; avoid hardcoding `/tmp/` in commands, environment variables or worker tasks. On other platforms use the runner or platform's equivalent for isolated scratch. Never build on a small shared temp disk; delete disposable scratch before finishing. Why: a build can fill the same disk that holds other workloads and the agent's own run state.

When you type a command that deletes, write each path out in full: no variable, glob or `$(...)` in an `rm`, also inside `sh -c`; for scratch, use the path `mktemp -d` printed. Why: Claude Code can stop such an `rm` to ask the user, even in the mode that skips permission prompts, and a subagent then waits until someone answers.

In any command you type, also one that deletes nothing, use no zsh-only shorthand such as `${(f)F}`, `*(N)` or `=(...)`. Loop with a plain `for f in dir/*.md` or `while read -r f`, or put the command in a script file and run it with `bash`. Why: Claude Code cannot parse the shorthand, so it stops to ask in the same way; in one run four of its six uses waited, three of them for over ten minutes.

Every command or script that runs git in a throwaway repository (a test fixture, a bug repro, a practice copy) starts with `export GIT_CONFIG_GLOBAL=<scratch folder>/gitconfig`. Moving `HOME` is not enough. Why: when `XDG_CONFIG_HOME` still points at the real settings, `git config --global` overwrites them; a reviewer's script did this, and for 50 minutes commits in three projects carried a made-up name and email.

Try a `git push`, or a wrapper or hook around it, only in a throwaway repository with a local bare remote, or with `--dry-run`. Why: a test push in a real project published another session's eight commits, which nobody had read first.

## Temporary safety copies

When you save a temporary safety copy — for example, a pre-change backup or rescued evidence kept until a recovery is verified — write a `KEEP.md` alongside it with `Reason: <what it protects>` and `Keep until: YYYY-MM-DD` (when you expect to verify the change or recovery). Use an appropriate project-approved location outside disposable scratch. Keep lasting records in their proper home.

At cleanup, treat a passed or missing date as a reason to ask, not permission to delete. Check what the copy protects, even if it has no note, and tell the owner what it protects when asking whether to keep or delete it. If there is no answer, leave it in place. Why: a review date prompts a decision without discarding material that may still be needed for recovery.

## Storage health check

Before a full suite, creating a worktree, a parallel review or launching two or more workers, run the storage health check the machine's instructions name. Stop and report on critical or unknown health, or if the configured check cannot run. If no check is configured, skip it and say so in one line of the report. On Btrfs judge free space with that check (or `btrfs filesystem usage`), not `df`. Why: free bytes can hide metadata exhaustion, and parallel work multiplies disk use.

## Worker memory budget

Before launching or resuming workers, check available memory on this host only if the parent or workers will run memory-heavy jobs here (for example, builds, browser tests or heavy typechecks). Include jobs already active after an automatic resume. Otherwise record `no local heavy jobs` and skip the budget, but before you let more than four workers run at once, read this host's available memory and run no more workers than it has GiB, or four if you cannot read it. Size the group to the memory needed by new workers and the peak load of jobs that may overlap. Use the host and project's limits and designated offload runner where configured. If no heavy-job limit is configured, set a conservative one from the measured headroom and workload. If capacity is unclear or insufficient, don't add load: defer, serialize or offload the heavy jobs and recheck before expanding. Why: a set of individually safe jobs can exhaust memory together and kill the agent host application; the agents' own processes use memory here even when their jobs run elsewhere.

After an automatic resume, inventory live workers and their active jobs before adding or resuming any more. If the restored workload exceeds the budget, pause excess work without discarding recovery state, then verify the load and available memory again before dispatching.

Put the concrete heavy-job concurrency limit in every worker task, including how to wait for a shared local slot or use the designated offload runner. Count all jobs running on the host against the same limit, not a separate allowance for each worker.

## Packet line

Children do not load this skill on their own. Copy this line into every worker or reviewer task:

> Use the project's test runner (for pytest: configured guarded runner or plain `pytest` in the selected uv/venv interpreter; prefer `tmp_path` and leave `--basetemp` unset by default; never override a guarded runner's temp root). Isolate temp/build output with `mktemp -d` in a suitable temp root, an ignored worktree directory, or the platform equivalent; avoid hardcoded `/tmp/` and never build on a small shared temp disk. Clean up even on failure; in a command you type, write out the whole path you delete, never an `rm` on a variable, a glob or `$(...)`, which can stop the run to ask the user; for the same reason type no zsh-only shorthand such as `${(f)F}`, use a plain `for` or `while read` loop; start every command or script that runs git in a throwaway repository with `export GIT_CONFIG_GLOBAL=<scratch folder>/gitconfig`, because moving `HOME` alone can still overwrite the user's real git settings; compare footprints for uncertain cleanup, large or parallel runs. Run targeted tests only, never the full suite or gate; give every command sent to a shared machine pool a time limit of at least 5 minutes, because the wait for a machine counts too.

## Removing a worktree or branch

Before removing a worktree or deleting its branch, prove its commits are in `HEAD`: its tip is an ancestor of `HEAD` (`git merge-base --is-ancestor <tip> HEAD`), or every commit is patch-equivalent in `HEAD`: `git cherry HEAD <tip>` succeeds and prints only `-` lines (empty output alone is not proof without ancestry). Record the tip, the landed `HEAD` and the proof (in the run manifest when there is one) before cleanup. Keep anything dirty, unmerged or unclear, with two exceptions: a skill that itself lands an uncommitted reviewed diff may use the exact landed copy proof it defines, and a run with a manifest may use the saved-leftovers proof below. Remove with `git worktree remove`, never `--force`. The full recipe, including resolved conflict picks and branch deletion, is in the `bc-using-git-worktrees` skill, section Cleanup. Why: deletion without proof loses work, and integration without cleanup leaks disk.

**Saved-leftovers proof.** This covers both the worktree and its branch, only for this run's dirty planning or replan worktree whose step the manifest records as landed, or whose item it records as done or dropped. Builder worktrees are excluded: only the exact landed copy proof removes them. The driver does this with no agent running there. If a step fails or anything is unclear, stop, keep what is left and report it.

1. Check that `git rev-parse HEAD` there is the base in the manifest. Keep the worktree if the base is missing or differs (the branch has commits of its own), or if an ignored file is designated evidence or output or you cannot say how to recreate it. Count the ignored files.
2. Snapshot: `git add -A`, then `git commit --no-verify -m "leftovers of <item/step>"`.
3. Save `git diff --no-ext-diff --no-textconv --binary <base> <snapshot>` as a patch in the run folder. From the worktree's root, `git apply -R --check <patch>` must succeed. Why: once the branch is gone, the patch is the only copy.
4. Record the patch path, its SHA-256, the snapshot, the base and the ignored count in the manifest.
5. `git worktree remove <path>`.
6. If no other worktree has the branch checked out, run `git update-ref --no-deref -d refs/heads/<branch> <snapshot>`. It fails if the branch has moved; then keep the branch.
