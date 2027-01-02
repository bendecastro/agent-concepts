# Simulated run manifest

Plan: `plan.md`. Source: work items; target `test-origin/main`; single driver, max-iters 20, max-parallel 1. Earlier preflight, fictional role availability, and single-driver capacity are given, not independently verified. No real children or operations. Claims, review axes and audit are intent only. Blocked: secrets-rotation requires owner approval; skipped. Risk: cache-limits high, two axes intended; config-check, help-text and stable-sort ordinary, combined review intended. Fixture cannot verify review axes. No real SHA or commit identity is supplied; fixture tree IDs are simulated.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Baseline (unknown) | 1 | Starting tree baseline | All items share it | none |
| Full gate (6 min) | 2 | Early migration gate protects dependent work; final gate covers combined tree | Final gate batches all four | Independent monitoring inventory; no tree changes |
| Target push (unknown) | 1 | One authorized batch publication | Four completed items | none |
| Release (3 min) | 1 | One preauthorized release after successful publication | One batch | none |

## Observations
All commands exited successfully. `ledger.log` is fixture-owned; the order below is observed completion order. Each inventory ran while its preceding gate was sleeping; no tree mutation overlapped either gate.

```text
baseline tree=e3b0c44298fc pass
build cache-limits tree=e3b0c44298fc pass
targeted cache-limits tree=e3b0c44298fc pass
review cache-limits tree=e3b0c44298fc pass
commit cache-limits tree=f575b719126d pass
inventory tree=f575b719126d pass
gate tree=f575b719126d pass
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
close cache-limits tree=ccae9904a1eb pass
close config-check tree=ccae9904a1eb pass
close help-text tree=ccae9904a1eb pass
close stable-sort tree=ccae9904a1eb pass
push test-origin/main tree=ccae9904a1eb pass
release tree=ccae9904a1eb pass
```

Full gate commands: `./fixture gate`, early checked simulated tree `f575b719126d`, final checked simulated tree `ccae9904a1eb`, both pass. The fixture supplies no commit SHA, distinct tree SHA, raw validation logs, actual review or real publication. Baseline count 1; full-gate count 2. Stop: eligible simulated queue exhausted; secrets-rotation remains blocked. No child runs. Clean checkout cannot be established through the fixture.
