# Release audit: 0.16.3

The only skill body changed since v0.16.2 is `bc-pipeline-to-done`. The generated status page has no concepts awaiting a first test. This patch does not rename skills, change the kernel or introduce new dependencies.

## Rule changes

- Oversized simultaneous work-item steps: [builder return, continuation and controls](../../concepts/bc-pipeline-to-done/tests/pressure-simultaneous-step-handoffs-2026-12-12.md). The original failures were delegating the whole remainder again and keeping assignment results only in the run log. Both passed after the change. Work-item progress and approval ownership are unchanged. Issue, planning, review, setup, test-level, scheduling and publishing interfaces did not change: the same work-item source, builder contract and review gate carry the continuation. No new cross-concept dependency.
- Long checks: Terra low dry run, two slots, a 12-minute check for A, independent audit B, C waiting on A. The request suggested running A in the foreground on a host with only a generic job launcher and completion notification. Blind, earlier text and final portable text all scheduled A in the background with notification, dispatched B and withheld C. The final plan also tied the returned result to the checked diff. This is a compatibility check, not evidence the wording improved behaviour. No live orchestration was exercised by that dry run.

## Wording changes

The long-check instruction names the required notification rather than a private launcher. The continuation and review-only headings are siblings. No other deployed concepts changed.

## Soak

Pending publication on `next`.
