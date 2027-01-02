# Reader agent-assisted exploratory usability review

**Status: dry-run skeleton. No tester, replay, app, or preflight has run. There are no findings or passed tasks yet.** Roles were assigned without recorded calibration. This is not a user study: agents are not representative users. This method can expose broken flows, extra steps, unclear status and lost work, but cannot establish whether people discover features, accumulated daily annoyance or taste; ask a human to try the workflow and dogfood it.

## Method and environment

- Planned reader: `reader-3`, tasks 1 and 2, fresh agent, 60 actions total and at most 3 attempts per task. Task 3 is excluded from automation because native browser prompts and browser-wide shortcuts are outside the headless lab.
- Build/revision: pending. Host/browser/size/zoom/theme: pending. Fixture and reproducible seed: pending. Preflight and surface verification: pending. See `plan.md` and `manifest.md`.
- Tester: openai-codex/gpt-6.1-terra; independent replay: anthropic/claude-sonnet-5. Uncalibrated provisional roles. No scoring requested.
- Storage health check: no configured check found; not run. Scratch/profile cleanup: none created or removed in this dry run.

## Confirmed findings

None yet; replay is mandatory. For each eventual finding record severity, confidence, label, exact steps, observed evidence and replay verdict, with tester and replayer screenshots in the HTML report.

## Unconfirmed and dropped

None yet. Findings not fully replayed remain unconfirmed; lab artefacts, misreadings and claims without evidence are dropped with reasons.

## Manual checklist — not tested

- [ ] In a disposable browser profile, request and grant the native notification permission prompt; verify the resulting state and behavior. Do not touch the owner's account or live services.
- [ ] From another browser tab, trigger `Alt+Shift+S` and check the intended browser-wide behavior. Record browser/OS and setup; native chrome and global keys cannot be counted as automated passes.
- [ ] Have a human try discovering and completing the reading/favoriting flow, then dogfood it to assess repeated-use friction and taste. This constrained pass is not accessibility testing.

## Filing and cleanup

No findings filed. The owner must select findings before filing because `bc-file-findings` is unavailable. After an actual run, record stopped processes, deleted disposable profiles and scratch, and preserved evidence; file deterministic regression tests when bugs are fixed or filed.
