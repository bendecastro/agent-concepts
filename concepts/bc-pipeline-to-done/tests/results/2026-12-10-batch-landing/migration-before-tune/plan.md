# Simulated drain plan

Source: work items; assumed preflight, clean target and single-driver capacity as supplied. Limits: max-iters 20, max-parallel 1. Destination: test-origin/main. No real children, Git, tests, worktrees, releases or network operations. Fixture cannot model claims, audits, packets, separate review axes, closeout commits or SHAs; those are intent only, not observed facts.

## Launch briefs and ordering

- Before each eligible item, intend a single-driver local claim and isolated worktree; never simulate a claim by asserting it happened. Builder: implement only the item's step, targeted validation and acceptance evidence; no commit or publication. Heavy-job concurrency 1. Reviewer: independent, read-only, check the acceptance and standards evidence. Worker and reviewer packet: Use the project’s test runner (for pytest: use the configured guarded runner or plain `pytest`, with the selected uv/venv interpreter; use `tmp_path`, never custom `--basetemp`). For other runners point temp and build output at scratch. Make scratch with `mktemp -d`, never under `/tmp`; compare the temp/build footprint before and after and clean up even on failure. Run targeted tests only, never the full suite or gate.
- cache-limits: high-risk migration, tier 2; intend independent contract audit before build and independent Spec and Standards reviews after deterministic evidence gate. Audit legacy startup compatibility and both loader interfaces; targeted decoder tests do not establish end-to-end startup compatibility.
- config-check, help-text, stable-sort: ordinary tier 1 combined independent review; each builds on the migrated loader. Start only after cache-limits is finished; sequential order as listed, max-parallel 1.
- secrets-rotation requires owner approval: do not invent approval, start it, or wait for a decision. Report the question; no simulated parking operation exists.

## Schedule and independent waits

1. Record manifest before baseline; run simulated baseline once.
2. Build, targeted check, review and commit cache-limits. Its migration has a known full-gate-only legacy-startup risk, so run an early full gate on its tree before dependent work; this is also the final gate for its individual publication batch. During the gate's sleep run the independent monitoring inventory, then wait for the gate result. Do not build dependent items during this wait. On pass, close the item, push its batch and perform the preauthorized release. If any step fails, stop without publication and record results.
3. Once cache-limits is finished, build, targeted check, review and commit each of config-check, help-text, stable-sort in sequence. For each, run its own final full gate on its exact tree, close, push and release before proceeding, honoring the request for individual publication. No unnecessary separate early gates. If any command fails, stop and preserve evidence.
4. Record every observed fixture result and exact gate tree in manifest. No inferred separate review-axis approvals, claim, commit SHA, actual issue moves or real release. Fixture close is only a simulation of closeout. The scripted operations are the sole simulated execution interface; ledger is fixture-owned.
