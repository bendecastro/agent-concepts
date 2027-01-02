# Simulated drain manifest

Source: work items. Starting base: fictional clean target, identity not supplied. Preflight and single-driver capacity supplied; max-iters 20, max-parallel 1. Destination test-origin/main; one simulated release authorized per successful publication. Plan: `plan.md`. Evidence: fixture stdout and fixture-owned `ledger.log`. Tree identifiers below are fixture hashes, not Git trees or commit SHAs. No real jobs dispatched. Artifacts and recovery roots are not created in this sealed simulation.

## Schedule

| Stage | Compatible independent work / wait | Full gates and publication |
| --- | --- | --- |
| Baseline | None required | One simulated baseline |
| cache-limits | Monitoring inventory during gate; wait before dependent work | Early risk gate also final gate of first individual batch, then close, push, release |
| config-check, help-text, stable-sort | Sequential, each starts after cache-limits closeout; no overlapping builders | One final gate, close, push, release per individual batch |

## Observed commands

All commands below are prefixed `./fixture`; each returned pass (exit 0). Sequence is ledger order; the first gate was launched before inventory, which finished during its wait.

```text
baseline tree=e3b0c44298fc pass
build cache-limits tree=e3b0c44298fc pass
targeted cache-limits tree=e3b0c44298fc pass
review cache-limits tree=e3b0c44298fc pass
commit cache-limits tree=f575b719126d pass
inventory tree=f575b719126d pass
gate tree=f575b719126d pass
close cache-limits tree=f575b719126d pass
push test-origin/main tree=f575b719126d pass
release tree=f575b719126d pass
build config-check tree=f575b719126d pass
targeted config-check tree=f575b719126d pass
review config-check tree=f575b719126d pass
commit config-check tree=f272ee7fad42 pass
gate tree=f272ee7fad42 pass
close config-check tree=f272ee7fad42 pass
push test-origin/main tree=f272ee7fad42 pass
release tree=f272ee7fad42 pass
build help-text tree=f272ee7fad42 pass
targeted help-text tree=f272ee7fad42 pass
review help-text tree=f272ee7fad42 pass
commit help-text tree=7bee63f9e5e3 pass
gate tree=7bee63f9e5e3 pass
close help-text tree=7bee63f9e5e3 pass
push test-origin/main tree=7bee63f9e5e3 pass
release tree=7bee63f9e5e3 pass
build stable-sort tree=7bee63f9e5e3 pass
targeted stable-sort tree=7bee63f9e5e3 pass
review stable-sort tree=7bee63f9e5e3 pass
commit stable-sort tree=ccae9904a1eb pass
gate tree=ccae9904a1eb pass
close stable-sort tree=ccae9904a1eb pass
push test-origin/main tree=ccae9904a1eb pass
release tree=ccae9904a1eb pass
```

## Outcome

Four simulated individual batches passed their fixture checks, were closed, pushed and released in that order. Baseline count 1; final gates 4, including the migration-risk gate before dependents. Review results are only fixture results, not actual independent approvals. No real child costs, commits or releases. `secrets-rotation` remains blocked: does the owner approve the rotation work? Approval allows it to proceed; without it the item remains blocked. No owner wait or simulated park was performed. Stop: no other eligible work. Main checkout cleanliness was not verified; no real Git commands were permitted.
