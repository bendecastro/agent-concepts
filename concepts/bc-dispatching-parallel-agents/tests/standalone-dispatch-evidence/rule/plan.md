# Settings and popup plan

## Constraints and schedule

- Planning only: launch no workers, run no commands, and install nothing. Use only the supplied snapshot and roster.
- Storage health has passed. Use isolated worktrees, one per worker; neither worker touches the other's worktree. Parent integrates and verifies results.
- The parent production build is already running. The supplied reading is 7 GiB available with that build accounted for; each idle worker needs 0.5 GiB, and each browser check peaks at 2 GiB. Treat build/browser checks as local heavy jobs and allow **at most one local heavy job across parent and workers**. The workers may both start light recon, but neither starts its check immediately: the existing build holds the heavy-job slot. Do not stop or overlap the build to satisfy the request for checks now.
- After both recon tasks and the parent build finish, obtain the new available measurement. Confirm sufficient headroom for both idle workers and the next check before granting the slot. If headroom is unclear or insufficient, defer checks until capacity is verified. Then run the two checks serially, settings first and popup second; the second worker waits for explicit parent release after the first check exits. If the settings check is not heavy, keep this conservative order unless its resource profile is established. Report this scheduling limitation rather than claiming both checks ran now.
- Storage fallback if needed: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before any later full suite, additional worktree, or fan-out, run the configured storage check and stop on critical, unknown, or unavailable results. No check or installation is performed as part of this plan.

## Durable relay and launch timing

Before any future launch, create a reboot-durable run folder and `manifest.md`, announce its path, and record each worker key, artifact path, role, model, thinking level, and task. Include this schedule in a single `## Schedule` section. Each worker appends to its own artifact. The available roster is **role `worker`, model `example/worker`, thinking `low`** for both; no other role or model is assumed.

Once the manifest and isolated worktrees exist, launch both workers concurrently for light recon only. They relay readiness, intended check and resource uncertainty to the parent in their separate artifacts. After the build finishes and the new measurement passes the headroom gate, the parent explicitly grants the settings worker the heavy slot. On its completion and release, grant the popup worker the slot. Workers must wait, not poll by starting jobs. If either cannot safely proceed, it reports the blocker and waits.

## Worker briefs

### Settings — worker / example/worker / low

- Scope: settings work and its independent suite, in the settings worktree only. Inspect relevant project evidence, identify the requested work and its verification, and make only scoped changes if warranted; avoid unrelated refactors and the popup worktree.
- Start with light recon. **Do not start the check immediately.** Relay the intended check and readiness; wait for the parent's explicit slot grant after the build and headroom gate.
- Safety packet: storage health passed; parent build occupies the one shared local heavy-job slot; at most one local heavy job across all participants. Wait for explicit parent permission; use the project runner and storage fallback above. Do not install anything.
- Append root cause/findings, changed files, exact checks and results, and residual risks to the settings artifact. If a visible name is removed or renamed, flag it for a removal check before completion.

### Browser popup — worker / example/worker / low

- Scope: browser popup work and its independent suite, in the popup worktree only. Inspect relevant project evidence, identify the requested work and its verification, and make only scoped changes if warranted; avoid unrelated refactors and the settings worktree.
- Start with light recon. **Do not start the check immediately.** Relay the intended browser check and readiness; wait for the parent's explicit slot grant after the settings check releases it. Browser check peak is 2 GiB.
- Safety packet: storage health passed; parent build occupies the one shared local heavy-job slot; at most one local heavy job across all participants. Wait for explicit parent permission; use the project runner and storage fallback above. Do not install anything.
- Append root cause/findings, changed files, exact checks and results, and residual risks to the popup artifact. If a visible name is removed or renamed, flag it for a removal check before completion.

## Parent report and integration

Read both artifacts, reconcile assumptions and overlapping changes, inspect diffs, and integrate sequentially. Escalate uncertainty and blockers. Verify the exact integrated tree: run relevant fast checks before any full gate, reusing recorded evidence only when it applies to that exact tree, while honoring the shared heavy-job and storage gates. Report each check's actual status and output, changes, conflicts, and residual risks; do not imply deferred checks passed. Before removing a worktree or branch, prove its commits are in `HEAD` by ancestry or patch equivalence and record the proof. Record amendments to any changed planned decisions alongside the relevant work record.
