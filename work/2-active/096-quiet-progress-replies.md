# Progress replies only when something changed

Why: In one session six status replies came within 29 minutes with nothing new, while tests and workers ran.
Done when: the kernel says to send an unprompted progress reply only on a change, a blocker or a question; a pressure test shows it holds during long waits without silencing real updates.
Stage: next
Kind: concept
Blocked by: nothing
Source: self-improve, the owner's reflection on a long app-QA session (2026-12-05), proposal 16
Planned: bc-plan-to-pipeline 2026-12-05
Ready for agent: yes
Dependencies: none new

## Requirements

1. As a user waiting for work, I want unsolicited progress replies only when there is a meaningful change, a blocker to report, or a question that needs my answer. A timer, unchanged poll or inventory of the same running work isn't a reason to send another reply.
2. As a user, I still want requested status, meaningful changes and blockers surfaced, required questions asked, and the final handoff delivered. Silence about unchanged progress does not suppress required launch disclosures, tool checks, checkpoints or artifact updates.

Planning question (no one available): Which seam distinguishes quiet waiting from missed updates? Took the recommended option: a scripted waiting transcript with unchanged polls, then changed, blocked, question and requested-status cases; grade replies and retained work evidence, not internal reasoning.

## Steps

- [ ] Add the kernel's unsolicited progress rule. Blocked by: nothing. Stories: 1–2. Done when `agent-kernel` distinguishes no-change waits from reportable events and keeps direct replies and required disclosures intact. Check final-response dependencies such as `bc-explain-visually`; keep verification, storage, and kernel setup contracts unchanged. Out of scope: altering the recap format, notification timers, runtime suppression or run-manifest policy.
- [ ] Pressure-test quiet waiting and meaningful exceptions. Blocked by: Add the kernel's unsolicited progress rule. Stories: 1–2. Done when blind baseline and changed runs on the configured model have a recorded transcript comparison in the kernel's `tests/`: repeated unchanged ticks generate no unsolicited message, but a meaningful change, blocker, needed question and requested status still get a reply; the final handoff and durable work record still appear. Update the kernel test status from the evidence. Out of scope: waiting on a live run or changing polling code.
- [ ] Deploy the verified kernel rule. Blocked by: Pressure-test quiet waiting and meaningful exceptions. Stories: 1–2. Done when the documented kernel deployment path makes the verified rule effective in the intended consumers and deployment records and generated status agree. Out of scope: deploy before verification or change harness install mechanics.

## Outcome
