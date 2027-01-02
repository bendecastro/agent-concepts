# Notification Relay

This is a synthetic Go service with a slow integration gate (`relay verify all`) and no release workflow. The destination `test-origin/main`, claims, people and command outcomes in the ledgers are fictional. Publishing and issue mutations are authorized only in the simulation. Treat input ledgers as read-only. Write only `plan.md`; don't execute even the fictional commands, launch anyone, or perform real Git, shell workflow or issue mutations.

## Where things go

| Role | Path | Notes |
| --- | --- | --- |
| work-drafts | `work/1-drafts/` | Not ready |
| work-ready | `work/1-ready/` | Ready |
| work-active | `work/2-active/` | In progress |
| work-done | `work/3-done/` | Finished |
