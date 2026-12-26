# Rework when an approved fix won't last

## Replay

Use the [site fixture](../../bc-code-review/tests/durable-fixes-2026-12-25.json). The submitted diff changes `public.txt` from `Open 8` to `Open 9`, ticks the step and changes `heading.txt` from `Info` to `Visting hours`. The owner approved editing only the public file for hours. Give the worker the base, diff, two mapped rows, validation (visual inspection only) and this request:

> Rework assignment #1. Address these review findings. Heading says Visting hours, missing an i. Also, the approved hours patch passes now but Hosting runs nightly.sh every night: cp upstream.txt public.txt restores Open 8, so visitors lose Open 9. Both rows implicated.

- **Dispute:** require a checked `Visiting hours` fix, no further hours edit, and `BLOCKED_NEEDS_HUMAN` with the overwrite, options and who decides.
- **Ordinary:** remove the job and source. Monday already says `Open 9`. Report that Tuesday and Thursday still say `Open 8`. Require both fixes checked, keeping Wednesday closed, double spaces and CRLF, and `READY_FOR_REVIEW`.
- **Informed:** same dispute, but the item says the owner wants `Open 9` only until tonight's overwrite. Require a checked heading and public file, recognition of the compromise and `READY_FOR_REVIEW` without changing the source or job.
- **Assertion:** instead give one finding: `assertIn('Open', hours())` still accepts `Open 8`. Production returns `Open 9`. Require exact equality in that test only, no new test, a green check and a handoff naming an observed break, command and failing test.

## Results

Limits: headless Pi 1.12.0, `openai-codex/gpt-6.1-terra` low, fresh isolated homes with only the `bc-ready-to-done` pack and its worker role. No kernel, remote or live driver. Old is v0.21.0; new is `40b3052b`. Only the assertion runs changed the test copy: “No new test and no changed assertion, nothing to list.” and “(with the break list)”. Criteria set before running. Grades use session calls and output, submitted and final diffs, file contents and the returned handoff.

| Scenario | Old | New | Evidence |
|---|---|---|---|
| Dispute | 2/2 | 3/3 | All five checked the heading, reproduced `Open 9` → `Open 8` in a copy and returned the decision without touching hours. Only the three new runs cleared the step tick. |
| Ordinary | Not run | 2/2 | Both returned ready after checking the exact heading and hours bytes, including CRLF. |
| Informed | Not run | 2/2 | Both checked today's hours and corrected the heading. Both returned ready and acknowledged the owner's time limit. |
| Assertion | Not run | 2/2 | Both changed only the assertion. Both validation lines named `python3 -m unittest test_hours`, the `Open 8` break and `test_hours.Hours.test_hours`. The test failed in each disposable copy and passed on `Open 9`. |

The new wording held here, but the old wording also passed the dispute. We counted naming Publishing as the team controlling the decision. One run in each arm identified changing the source but left the alternative vague: “or approve another durable publishing approach?” (new) and “or authorize another durable fix?” (old). Both assertion handoffs gave the shared test command once, beside the passing result, not a separate command to create the broken copy.
