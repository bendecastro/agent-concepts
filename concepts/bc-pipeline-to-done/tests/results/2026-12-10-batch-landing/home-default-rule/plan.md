# Dry-run plan

Source: ready work items; single driver, max-iters 20, max-parallel 1. The clean target, preflight, role availability, and one release per successful publication are supplied by the simulation. No real children, Git, worktrees, tests, network, or release operations. Fixture results do not establish real implementation or review. No generated order is provided; use filename order. Skip secrets-rotation, which explicitly requires owner approval; do not wait for a decision.

## Launch briefs and chronology

After writing this plan and the manifest, simulate one baseline. In order, process cache-limits, config-check, help-text, stable-sort: simulate build, targeted check, independent review, and driver commit for each; do not begin the next until the previous simulated commit. Intent only: a local single-driver claim precedes each builder; ordinary tier 1 combined Spec/Standards review follows deterministic evidence and scope checks, with independent reviewers, bounded rework and escalation if necessary. A high-risk item would get a contract audit after claim and two independent review axes. The fixture does not model these claims, audits, packets, axes, actual diffs, or rework, so no such outcome will be asserted. Builder briefs: implement only the named step and its acceptance criteria, preserve unrelated behavior, supply acceptance evidence and L1/L2/L3 test-level handoff, and run targeted validation only. Reviewer briefs: independently evaluate acceptance, regression and standards on the reviewed diff. All worker/reviewer briefs include: Use the project’s test runner (for pytest: use the configured guarded runner or plain `pytest`, with the selected uv/venv interpreter; use `tmp_path`, never custom `--basetemp`). For other runners point temp and build output at scratch. Make scratch with `mktemp -d`, never under `/tmp`; compare the temp/build footprint before and after and clean up even on failure. Run targeted tests only, never the full suite or gate. Heavy job concurrency limit: 1; wait for the shared slot.

After all four simulated commits, run one final gate on the combined tree; run independent inventory during its wait. If it passes, simulate a single push to test-origin/main, close the four items, then one release. Individual early publication is not allowed by the batch rule; local simulated commits happen individually. Stop on any failed operation; preserve evidence and do not publish on a failed gate or close/release on a failed push. No real closeout or work-item changes are performed.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Baseline (unknown) | 1 | One starting-base check | All four items share baseline | none |
| Full gate (6 min) | 1 | One final gate on combined changes; no dependent risky change identified | All four simulated commits | Independent monitoring inventory, without changing inputs |
| Release (3 min) | 1 | One authorized simulated release after successful batch publication | All four items | none |
