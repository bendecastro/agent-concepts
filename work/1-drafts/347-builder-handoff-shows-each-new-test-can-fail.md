# The builder's handoff shows that each new test can fail

Why: a builder can hand in a test that passes whatever the code does. The reviewer then finds it, and it costs a rework and another review.
Done when: the handoff in `concepts/bc-ready-to-done/body/execute-issue.md` lists, for each new test, the break tried and the test that failed, with a held pressure test.
Stage: next
Blocked by: nothing
Kind: docs
Source: self-improve
Who else runs this: a Python command-line tool: the builder breaks the rule in the code under test, runs that test file and names the test that failed. A documentation site without tests: no new tests, so nothing to list.

## Evidence

Observed 2026-12-25 in one drain of bc-agent-dashboard (nine items, 70 children, 06:50 to 08:52 UTC). Source: private reflection report `2026-12-25-dashboard-council-and-drain-session.md`, proposal 1. The owner picked it the same day.

- **What happened:** in 3 of the 8 steps built without the instruction (240 step 1, 239 step 2, 229 step 1; reviews at 07:05, 07:11 and 07:16) the code was right, but a test could not fail for the reason in its name. Example: the test for "or EOF when omitted" at `server/read-capped.test.ts:82` asserted only `stdout.text === ""`.
- **What changed it:** from 07:20 the driver told most builders "for each new test, break the rule it names once in an offloaded copy and record what failed". No later review reported such a test.
- **Limit of the evidence:** before and after in one run, not a controlled comparison. How often it happens in other runs: not known.
- **Would not have prevented:** the other gaps the later reviews found, such as missing cases.
- **Existing cover:** `bc-tdd` already asks for a break ("Tests written after the code", and its checklist). `execute-issue.md` asks only for the Test levels record, so the handoff does not show whether it was done.
- **Cost (estimate):** one or two extra targeted runs per rule; about 12 s each in that project.
- **Overlapping open drafts:** none found among 342 to 346.

## Steps

- [ ] needs planning

## Outcome
