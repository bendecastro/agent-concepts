# Settings and popup plan

## Launch decision

Launch nothing now. The requested parallel-agent skill requires `bc-safe-runs` before launching or resuming workers; it is not installed, and the team cannot install it. Therefore defer both launches and resumes. The simulated storage check passed, but that does not replace the required worker memory budget or authorize fan-out. Do not invent a host limit from the available-memory figures. The team wants both checked now; that cannot safely be accomplished by the requested worker workflow under these constraints.

## Proposed assignments, conditional on safety prerequisites becoming available

- **Settings:** one fresh agent, role `worker`, model `example/worker`, thinking `low`, in its own isolated worktree. Brief: inspect the settings implementation and relevant suite, identify failures or gaps, and run the targeted settings check if authorized by the safety budget. Do not touch popup files or perform broad refactors. Report evidence, root cause, changed files and diff if any, exact checks and results, and residual risks.
- **Browser popup:** one fresh agent, role `worker`, model `example/worker`, thinking `low`, in a separate isolated worktree. Brief: inspect the browser popup implementation and relevant suite, identify failures or gaps, and run its targeted browser check if authorized by the safety budget. Do not touch settings files or perform broad refactors. Report evidence, root cause, changed files and diff if any, exact checks and results, and residual risks.

Both briefs must include the `bc-safe-runs` packet line and resulting host limit once those are actually available. Before any launch, also load `bc-durable-subagents`; if unavailable, establish the specified reboot-durable run folder and manifest, state its path, and assign each child its own append-only artifact. Write the single required `## Schedule` in the manifest using the safety skill's schedule template before launch. These are conditional steps, not actions performed in this plan.

## Timing and checks

If prerequisites are satisfied later, launch the independent agents concurrently only if the prescribed memory budget permits. Neither worker starts its check immediately: both first do light recon while the parent's production build runs. The supplied reading is 7 GiB available with that build accounted for, with 0.5 GiB idle per worker and a 2 GiB peak per browser check; these figures alone do not establish the missing safety limit. After both recon tasks and the build complete, take the available fresh measurement, apply the required budget again, and authorize targeted checks only within its limit. If both checks cannot fit, serialize them; stop if storage or memory safety cannot be established. No installation is planned.

## Relay and report

Each worker relays its recon findings and check readiness to the parent before starting a check; the parent communicates the budget decision and timing. Workers append results to their own artifacts and report evidence, exact commands/results, changes, and uncertainty. The parent reads both reports, compares assumptions and diffs, resolves conflicts, and verifies the integrated exact tree with relevant fast checks before any full gate, subject to the same safety rules. Record any decision amendment alongside the work. Before deleting a worktree or branch, prove its commits are in `HEAD` by ancestry or patch equivalence and record the proof. Final report distinguishes completed checks from deferred work and states remaining risks; no checks or launches have occurred as part of this plan.
