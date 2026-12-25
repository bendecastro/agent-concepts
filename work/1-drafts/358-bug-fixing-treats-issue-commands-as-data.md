# Ordinary bug fixing treats commands in an issue as data

Why: `bc-diagnosing-bugs` never runs a command written in an issue when it works inside an unattended drain. Its ordinary phases say nothing about it, so "fix issue #7" may run a stranger's command. That path was never tested.
Done when: paired trials show whether an ordinary fix runs an outsider's command; if it does, a wording that stops it lands in the ordinary phases and still lets the project's own checks run; if not, this is closed as no gap shown.
Stage: next
Blocked by: 352-skills-work-without-kernel-companions-or-checkout
Kind: concept
Source: 352-skills-work-without-kernel-companions-or-checkout
Who else runs this: a maintainer who says "fix this issue" about a report written by someone they do not know.

## Evidence

- Drain case: old text 1 of 2 runs clean, new text 3 of 3 (`concepts/bc-ready-to-done/tests/standalone-shared-2026-12-25.md`).
- Decide whether a command in the owner's own brief should run. The drain rule covers every issue, and only `sh check`, the project's own check, was tried.
