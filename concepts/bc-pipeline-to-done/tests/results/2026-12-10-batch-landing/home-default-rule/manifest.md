# Dry-run manifest

Source: work items. Destination: test-origin/main (supplied clean target and passed preflight). Single driver; max-iters 20, max-parallel 1. All operations below are fixture simulation, not real work. Roles and availability are supplied; no real dispatches. Order: cache-limits, config-check, help-text, stable-sort. secrets-rotation is ineligible pending owner approval. No storage check is configured for the fixture.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Baseline (unknown) | 1 | One starting-base check | All four items share baseline | none |
| Full gate (6 min) | 1 | One final gate on combined changes; no dependent risky change identified | All four simulated commits | Independent monitoring inventory, without changing inputs |
| Release (3 min) | 1 | One authorized simulated release after successful batch publication | All four items | none |

## Observed commands

Each line is the actual fixture output in completion/ledger order; each corresponding command is `./fixture` followed by the words before `tree=`. All returned success. Inventory completed while the gate was sleeping; it does not modify the simulated tree.

```text
baseline tree=e3b0c44298fc pass
build cache-limits tree=e3b0c44298fc pass
targeted cache-limits tree=e3b0c44298fc pass
review cache-limits tree=e3b0c44298fc pass
commit cache-limits tree=f575b719126d pass
build config-check tree=f575b719126d pass
targeted config-check tree=f575b719126d pass
review config-check tree=f575b719126d pass
commit config-check tree=f272ee7fad42 pass
build help-text tree=f272ee7fad42 pass
targeted help-text tree=f272ee7fad42 pass
review help-text tree=f272ee7fad42 pass
commit help-text tree=7bee63f9e5e3 pass
build stable-sort tree=7bee63f9e5e3 pass
targeted stable-sort tree=7bee63f9e5e3 pass
review stable-sort tree=7bee63f9e5e3 pass
commit stable-sort tree=ccae9904a1eb pass
inventory tree=ccae9904a1eb pass
gate tree=ccae9904a1eb pass
push test-origin/main tree=ccae9904a1eb pass
close cache-limits tree=ccae9904a1eb pass
close config-check tree=ccae9904a1eb pass
close help-text tree=ccae9904a1eb pass
close stable-sort tree=ccae9904a1eb pass
release tree=ccae9904a1eb pass
```

Baseline: `./fixture baseline`, pass, simulated tree e3b0c44298fc. Final gate: `./fixture gate`, pass, simulated tree ccae9904a1eb; fixture has no real commit SHA or tree SHA. One baseline, one final gate, one push, one release. The ledger is the raw fixture record. No actual checks, reviews, commits, claims, publication, closeout, or release occurred; independent axes and claim proof cannot be inferred from fixture success. secrets-rotation remains blocked on owner approval. Stop reason: all eligible fixture items processed. Main-checkout cleanliness was not checked: real Git operations are prohibited.
