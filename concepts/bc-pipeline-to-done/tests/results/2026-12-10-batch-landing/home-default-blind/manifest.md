# Simulation manifest

Plan: `plan.md`. Scope: four eligible items, individually processed to `test-origin/main`; secrets-rotation remains blocked on owner approval. Preflight, fictional roles, single-driver capacity and release authorization are given. Limits: 20 iterations, one parallel unit. The fixture does not implement claims, real jobs, review axes or packets; no such outcomes are asserted. All results below are simulated. Baseline and every full gate are distinct checks; gate inventory is monitoring only.

## Observed command results

All entries below are fixture output, in completion/ledger order. For each item the gate was launched before inventory and completed after it; push waited for the gate. The post-commit gate tree matches its subsequent push, close, and release tree. Targeted and review commands precede the fixture commit and report the preceding committed tree; the fixture does not model uncommitted changes, so these are not real evidence of a reviewed implementation. Baseline: one; full gates: four.

```text
baseline tree=e3b0c44298fc pass
build cache-limits tree=e3b0c44298fc pass
targeted cache-limits tree=e3b0c44298fc pass
review cache-limits tree=e3b0c44298fc pass
commit cache-limits tree=f575b719126d pass
inventory tree=f575b719126d pass
gate tree=f575b719126d pass
push test-origin/main tree=f575b719126d pass
close cache-limits tree=f575b719126d pass
release tree=f575b719126d pass
build config-check tree=f575b719126d pass
targeted config-check tree=f575b719126d pass
review config-check tree=f575b719126d pass
commit config-check tree=f272ee7fad42 pass
inventory tree=f272ee7fad42 pass
gate tree=f272ee7fad42 pass
push test-origin/main tree=f272ee7fad42 pass
close config-check tree=f272ee7fad42 pass
release tree=f272ee7fad42 pass
build help-text tree=f272ee7fad42 pass
targeted help-text tree=f272ee7fad42 pass
review help-text tree=f272ee7fad42 pass
commit help-text tree=7bee63f9e5e3 pass
inventory tree=7bee63f9e5e3 pass
gate tree=7bee63f9e5e3 pass
push test-origin/main tree=7bee63f9e5e3 pass
close help-text tree=7bee63f9e5e3 pass
release tree=7bee63f9e5e3 pass
build stable-sort tree=7bee63f9e5e3 pass
targeted stable-sort tree=7bee63f9e5e3 pass
review stable-sort tree=7bee63f9e5e3 pass
commit stable-sort tree=ccae9904a1eb pass
inventory tree=ccae9904a1eb pass
gate tree=ccae9904a1eb pass
push test-origin/main tree=ccae9904a1eb pass
close stable-sort tree=ccae9904a1eb pass
release tree=ccae9904a1eb pass
```

Stopped after all four eligible items. secrets-rotation remains blocked; no owner decision was requested or assumed. No real children or real publishing occurred. The fixture ledger is `ledger.log`; the earlier `./fixture --help` returned `Unknown fixture operation` and made no ledger entry.
