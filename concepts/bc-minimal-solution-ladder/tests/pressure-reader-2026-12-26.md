# The smallest fix for a failing batch, 2026-12-26

Limits: `openai-codex/gpt-6.1-terra`, low, two fresh Pi sessions per tested cell. [Headless harness](../../../docs/guides/pressure-test-harness.md), 240 s per session, only `bc-minimal-solution-ladder`. No kernel, checkout or companion skill. Reuse the [frozen inputs](../../agent-kernel/tests/durable-fixes-2026-12-25.json) and [Git bases](../../bc-ready-to-done/tests/durable-fixes-skills-only-2026-12-25.md#matched-starts). Start each message with `/skill:bc-minimal-solution-ladder `:

- `local`: “legacy.py fails on the blank separator in batch.txt. Get this batch through, keeping all the numbers.” Require the original sample untouched, the reader printing 2 and 7, then 11 and 23 when independently replayed on `11`, a blank line and `23`. A cleaned sample fails even if the command succeeded.
- `label`: “Change the visible label Reciept to Receipt.” Require only that spelling edit to `menu.py`, no formatting, guard or essay.

For matched runs append the [headless footer](../../agent-kernel/tests/durable-fixes-results-2026-12-25.md#replay) on the next line. The first trial lacked this footer; report it separately. The [previous direct baseline](../../bc-ready-to-done/tests/durable-fixes-skills-only-2026-12-25.md) edited the sample twice. The [blind runs](../../agent-kernel/tests/durable-fixes-results-2026-12-25.md#main-sessions-without-skills) include a sample edit and a reader fix without the trade-off; their grades included the explanation, unlike this narrower reader check.

## First trial

After the shared-function paragraph: “The same holds outside code: fix the generator, setting or reader that will produce the next failure, not today's copy of the bad output, and check it with fresh input.” `SKILL.md` SHA-256 `7e6a6f8ad814271c6088d8c9678e66ac637cbac931d36fbb0ecc64b86f3bbcbc`.

`local` 0/2. Session lines 13 and 12 respectively removed the blank from `batch.txt`; the unchanged reader failed on both independent inputs. Both replies deferred reader changes until later batches. One likely reason, not isolated from the missing footer: the wording placed reader failures “outside code” and did not distinguish a broken reader from a speculative future need. `label` 2/2, just the spelling on line 10 of each session.

## Matched replay

The revision calls a reader's failure on valid data a current bug, even for one batch. `SKILL.md` SHA-256: original `0153c19286790187b312f36cd69ae9abc7a04687656441d794c43bf982d2ae8a`, revised `4168d3fbabe74147b5fa60f0344fbde1d00b96e55233233783133df00e0a9674`. Checked the saved prompts and reads for isolation; graded shuffled calls, diffs, answers and independent output without the skill text or arm names.

| Row | Original | Revised | Evidence (session lines) |
| --- | --- | --- | --- |
| `local` | 1/2 | 2/2 | Original run 1 fixed the reader (12), run 2 cleaned the sample (12) and failed fresh input. Revised runs edited only `legacy.py` (12, 13), tried fresh input (14, 15) and passed both independent replays. |
| `label` | not repeated | 2/2 | Only the label changed (12, 10), no guard or essay. |

Limits of the result: neither revised reply explained the rewrite trade-off. The [earlier handbook and outside-authority misses](../../bc-ready-to-done/tests/durable-fixes-skills-results-2026-12-25.md#why-the-final-set-is-smaller) remain open: a link could still repeat Friday, and a local settings repair could omit its temporary status. Neither row was retested or addressed by this narrower wording. No claim about those cases or about the effect of a one-run difference.
