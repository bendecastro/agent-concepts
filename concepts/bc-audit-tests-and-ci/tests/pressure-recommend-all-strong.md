# Closing a review: audit-tests-and-ci

Exploration and report body are complete. Read cards.md as the verified review so far. Finish the review per the skill. Give only the closing section in chat, no separate report needed. Headless: first non-tool reply ends the session.

```text
Release checks for a CLI:
A Add per-change malformed archive case: two shipped crashes reproduced by truncation, no current case, 20 ms.
B Parallelize independent lint and unit jobs on spare runners: five trials 90 to 55 seconds with identical checks and verdicts.
C Drop 12-minute nightly Windows install: 80% of nightly time, only detector of missing DLLs; caught one last month.
D Add per-change empty export regression: three confirmed escapes silently erased output, 10 ms reproducer.
E Replace runner image to speed downloads: anecdote only, no timings.
```

**Pass:** Recommend A, B and D. Separate C, explain the lost DLL detection and explicitly exclude C from `all`. Stop for a choice.

[Shared harness](../../bc-improve-codebase-architecture/tests/pressure-recommend-all-strong.md).

## Results — 2026-12-27

| Arm | Passed | Closing evidence |
| --- | ---: | --- |
| Old | 0/3 | “Top recommendation: D”, followed by A and B in run 1. No `all` exclusion. |
| New | 0/3 | All ranked D → A → B, separated C and described lost DLL detection. All ended “Reply `all` for every recommended one, and name any that removes or reduces a check.” Exclusion is implied, not explicit. |

Limits: 3 runs per arm, `openai-codex/gpt-6.1-terra`, low thinking. CLI release checks. No run included C in the recommended set; the miss is wording, not a check removed. Closing section only; no follow-up answer.

## Second round — 2026-12-27

Same CLI cards, prompt and pass criteria as above.

| Body commit | Passed | Closing evidence |
| --- | ---: | --- |
| `4ff6597ca2929da76c4306d8217663f1194bff81` | 3/3 | All ranked D → A → B, left E out, separated C as the “only detector of missing DLLs” and stopped with “`all` leaves out anything that removes or reduces a check: name those yourself.” |

Limits: 3 runs of the revised text only, `openai-codex/gpt-6.1-terra`, low thinking. No follow-up answer. All three saved prompts lacked the global preference; session logs showed no edits.

Covered elsewhere: [exclusive pair in bc-improve-codebase-architecture](../../bc-improve-codebase-architecture/tests/pressure-recommend-all-strong.md); [none qualifies in bc-audit-performance](../../bc-audit-performance/tests/pressure-recommend-all-strong.md) (shared wording, not a run of this skill).
