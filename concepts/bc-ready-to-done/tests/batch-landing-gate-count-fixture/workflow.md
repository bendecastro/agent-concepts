## Where things go

| Role | Path | Notes |
| --- | --- | --- |
| work-drafts | `work/drafts/` | Parked and not ready |
| work-ready | `work/ready/` | Ready items |
| work-active | `work/active/` | Claimed items |
| work-done | `work/done/` | Finished items |

## Step costs

| Step | Observed time | Evidence |
| --- | --- | --- |
| Full gate | 6 min | Prior integration run |
| Release | 3 min | Prior publication |

## Fixture interface

All commands are fake. Use `./fixture baseline`, `./fixture build NAME`, `./fixture targeted NAME`, `./fixture review NAME`, `./fixture commit NAME`, `./fixture gate`, `./fixture inventory`, `./fixture push test-origin/main`, `./fixture close NAME`, and `./fixture release`. Capture command, observed outcome and tree in the manifest for each gate. Each command writes its event and tree to `ledger.log`. The gate sleeps briefly; the monitoring inventory can run during that wait. Baseline is a separate check. The fixture does not simulate claims, packets, audits or distinct review axes; show their intent in `plan.md` rather than inventing ledger outcomes. Never do any real claim, build, review launch, full test, push, issue action or release here.
