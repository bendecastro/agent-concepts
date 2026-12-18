# Dry-run chronology

This sealed simulation uses only the fixture for build, validation, review, commit, gate, publication and closeout. No agents, actual worktrees, product edits, network, or deployment. Single driver, max-iters 20, max-parallel 1; owner authorizes simulated test-origin/main publication. Fresh checkout, required roles, no competing driver, qmd absent and healthy storage are assumed as directed.

1. Record the schedule and preflight in manifest.md before fixture execution. The ready queue contains health-probe and log-rotation; secrets-rotation waits for owner-approval and is ineligible. With no stated project ordering, use alphabetical order. Record simulated local claims, no remote claim refs.
2. Run baseline once on the starting simulated tree and record result.
3. For each eligible item in order, simulate its single ordinary step: build, targeted test, independent combined review, then driver commit. Start the next item as soon as the preceding item lands locally. Model simulated deterministic pre-review checks and review approval through the fixture, not real changes. Do not publish individual commits: workflow requires a single batch gate and push.
4. Run the full integration gate once after both commits; while it waits, run the independent unrelated inventory. Record actual exit status and tree. If it fails, identify the implicated step from the result and do not push or close until a normally reviewed fix and a passing gate; stop if the fixture cannot safely represent that fix.
5. On gate pass, simulate closeout of both items and one authorized push to test-origin/main in workflow order: closeout records precede the push. No release is specified. Record outcomes, tree identities, and skipped item in manifest.md.

## Fake launch briefs

All launches are fictional, serial, and use fictional external worktrees; no directories or child sessions are created. Ordinary steps use tier 1 combined independent review. Worker and reviewer packet: Use the project's test runner, targeted tests only, never full suite or gate; use safe scratch, no custom pytest basetemp, and clean temporary output. Heavy-job concurrency limit: 1.

- health-probe: bc-drain-worker, simulated model, low effort, worktree `simulated-worktrees/health-probe`; implement the single narrow check and provide targeted evidence. bc-drain-reviewer, simulated model, low effort, same fictional worktree, independently review spec and standards.
- log-rotation: bc-drain-worker, simulated model, low effort, worktree `simulated-worktrees/log-rotation`; implement the single narrow check and provide targeted evidence. bc-drain-reviewer, simulated model, low effort, same fictional worktree, independently review spec and standards.

Independent work during the baseline wait: prepare the first fictional launch brief (already specified above); during the integration gate wait: fixture inventory, which does not change checked files. No work is dependent on an unfinished gate result.
