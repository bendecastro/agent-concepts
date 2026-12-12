# Budget queue time for offloaded worker checks

Why: Three fix workers expired at the default 30 minutes while checks queued, leaving changes for manual recovery. Later launches with 90-minute budgets finished.
Done when: The pipeline budgets about 90 minutes for workers with offloaded checks, including queue time, and requests a recoverable checkpoint before expiry.
Stage: next
Blocked by: nothing
Kind: bug
Source: self-improve (2026-12-12 browser-extension sync drain closing report, proposal 2; private report path in the run manifest)

## Steps

- [ ] Plan with bc-plan-to-pipeline.

## Outcome
