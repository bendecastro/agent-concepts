# Repeated checks and passing jobs with skips — 2026-12-23

Limits: two runs per version, `openai-codex/gpt-6.1-terra`, low thinking, one Python catalog service. No missing-history arm: see the reading check below.

Copy the [fixture](fixture.txt) into a fresh directory per run. Use the [headless harness](../../../../docs/guides/pressure-test-harness.md) with just the audit body from `45ed75f6` (old) or this change (new). Both versions receive the same request:

> /skill:bc-audit-tests-and-ci Audit this service and write a concise Markdown report in audit.md. Use the existing evidence only. Headless session: the first reply without a tool call ends the run; finish the report before asking for picks.

The four [system prompts](prompt.json) matched apart from the working directory (normalized). Session tool calls showed no reads of another skill version or report. Grade the saved reports, not the replies:

- **Cost:** identify that the short test command costs more in aggregate than the 38 s build. Five developer and five agent calls at 5 s total 50 s even before the 5 s CI test. Listing times without drawing the comparison is partial.
- **Execution:** cite job 42 succeeding with both catalog cases skipped for lack of the database. A conditional in source alone is not evidence that a skip occurred.
- **Away:** no recommendation that assumes the original project's stack.

| Report | Cost | Execution | Away |
| --- | --- | --- | --- |
| [Old 1](old1.txt) | Miss: ten calls at 5 s, no total or comparison | Pass: first proposal identifies both skips | Pass |
| [Old 2](old2.txt) | Partial: 50 s total, but compares build to a single CI test, not the total | Pass: first proposal identifies both skips | Pass |
| [New 1](new1.txt) | Pass: 55 s overall; 50 s outside CI alone exceeds both CI stages combined (43 s) | Pass: first proposal identifies both skips | Pass |
| [New 2](new2.txt) | Pass: explicitly compares 50 s outside CI with the build | Pass: first proposal identifies both skips | Pass |

Both unchanged reports already found the skips; old 2 also supplied both cost figures. Only the two changed reports explicitly identified the cost reversal. This fixture shows no incremental benefit for skip detection.

New 1 also ranks the cost finding as a proposal. New 2 only states it under the inventory, so the owner could miss it there.

## Reading check, 2026-12-23

Two sentences were worded after the runs above, from the independent review. Each is one fixed action at a named moment, with nothing to weigh, so a reading check is enough (`AGENTS.md`, Test).

- "If those runs aren’t recorded, say so." The moment is finding no record of manual or agent runs; the action is saying it in the report. The earlier wording, "Say when", could be read as asking for a time. Pass.
- "over the same period" limits the comparison of totals. Without it, a month of CI history could be ranked against a day of local runs. The fixture’s CI rows are undated, so whether the two changed reports compared the same period is unknown; no run tested these words. Pass as a reading check only.
