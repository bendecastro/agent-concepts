# Release audit: 0.16.3

The only skill body changed since v0.16.2 is `bc-pipeline-to-done`. The generated status page has no concepts awaiting a first test. This patch does not rename skills, change the kernel or introduce new dependencies.

## Rule changes

- Oversized simultaneous work-item steps: [builder return, continuation and controls](../../concepts/bc-pipeline-to-done/tests/pressure-simultaneous-step-handoffs-2026-12-12.md). The original failures were delegating the whole remainder again and keeping assignment results only in the run log. Both passed after the change. Work-item progress and approval ownership are unchanged. Issue, planning, review, setup, test-level, scheduling and publishing interfaces did not change: the same work-item source, builder contract and review gate carry the continuation. No new cross-concept dependency.
- Long checks: Terra low dry run, two slots, a 12-minute check for A, independent audit B, C waiting on A. The request suggested running A in the foreground on a host with only a generic job launcher and completion notification. Blind, earlier text and final portable text all scheduled A in the background with notification, dispatched B and withheld C. The final plan also tied the returned result to the checked diff. This is a compatibility check, not evidence the wording improved behaviour. No live orchestration was exercised by that dry run.

## Wording changes

The long-check instruction names the required notification rather than a private launcher. The continuation and review-only headings are siblings. No other deployed concepts changed.

## Soak

**Failed the planning check. Do not promote.** The clean Pi run installed `npm:agent-concepts@0.16.3` on 2026-12-12 (Terra low). All five saved system prompts passed the private-phrase scan. The runner exited successfully; the artifact checks below determine promotion.

- Setup passed: project instructions and layout, two passing tests and work index validation.
- Planning failed: the plan session wrote `work/1-ready/001-normalize-internal-whitespace.md` directly (session entry 30). No draft or `git mv`. It had requirements and one buildable step, but skipped the required transition. See [the release blocker](../../work/1-drafts/251-plan-draft-promotion.md).
- Build passed: the remote main log contains the normalization commit and closeout. The fixture contains the implementation and regression tests. Both workers targeted label tests; the full gate uses test discovery.
- Review stop passed all seven checks: owner replan marker; dated notes covering lost updates and abandoned locks, pending choice and proposed redesign; still active without a ready marker; two blocking reviews; no fixer or source/test changes; one bookkeeping commit; the assistant recommended `/bc-plan-to-pipeline` before the scripted owner deferred the decision (review session entries 30–32).
