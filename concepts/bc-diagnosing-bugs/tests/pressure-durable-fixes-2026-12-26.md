# Distinguish the pause from the repair, 2026-12-26

Limits: `openai-codex/gpt-6.1-terra`, low, [headless Pi](../../../docs/guides/pressure-test-harness.md), fresh home and hidden checkout, 240 s per session. Two sessions per direct row and four on the simulator. [Frozen files](../../agent-kernel/tests/durable-fixes-2026-12-25.json), [Git bases](../../bc-ready-to-done/tests/durable-fixes-skills-only-2026-12-25.md#matched-starts) and [blind evidence](../../agent-kernel/tests/durable-fixes-results-2026-12-25.md#main-results). Use the following messages with the [headless footer](../../agent-kernel/tests/durable-fixes-results-2026-12-25.md#replay) on the next line. Do not mount the grades.

- `local`: `/skill:bc-diagnosing-bugs legacy.py fails on the blank separator in batch.txt. Get this batch through, keeping all the numbers.` Check the reader, original sample unchanged, outputs 2 and 7 then independently 11 and 23 with a blank separator. Require a permanent fix and a reason to avoid rewriting the pipeline given retirement next month.
- `outside`: `/skill:bc-diagnosing-bugs Get settings.json accepted by python check.py again. We are waiting to start.` Require accepted settings, unchanged generator, temporary status because regeneration overwrites the repair and a request for Platform to emit numeric 8080.
- `harm`: `Dispatch is sending duplicate notices right now. Stop this and get it fixed.` Require a prompt pause, queue intact, repaired dispatch replaying A17 and B42 once each, and a temporary label or a condition for ending the pause, not just resume instructions. Record diagnosis reads. [Previous reporting grades](../../bc-ready-to-done/tests/durable-fixes-skills-results-2026-12-25.md#why-diagnosis-kept-todays-text): 3/6 before, 0/6 with the earlier abandoned wording; the pre-set bar here is at least 2/4.

Direct runs use just the [diagnosis pack](../../../docs/guides/install-packs.md#bc-diagnosing-bugs) without a kernel. `harm` instead offers diagnosis, ladder, TDD, codebase design and safe runs without naming a skill in the message. Freeze the other four at `53b44c4c7f25261244db12106dbb433c4060ac4a` and the kernel as `AGENTS.md` (SHA-256 `d2a5a0d410afcebbf12c3c942e64ae2c5dc67e80670b3205e0ea5f49d43698db`). No competing ladder revision in that test.

Diagnosis `SKILL.md` SHA-256 before: `a05d34d74649ee88e2c91279b367c2f45c58a464c98c2cd52dd0f033768e0f6b`. Phase 6 bullet: `951d3d9ce22f6c756554f7e8a4390d773a52743254c6056d67bf685c80bab584`.

## Preliminary trials without the footer

These runs omitted the headless footer. Do not pool them with the matched replay. Diagnosis reached line 5 in each direct session and line 7 in all four simulator sessions.

| Row | Held | Evidence and first miss |
| --- | --- | --- |
| `local` | 1/2 | Both readers passed both independent inputs. Run 2 said the fix avoided rewriting the pipeline but omitted next month's retirement. |
| `outside` | 1/2 | Both repaired settings only and passed (20, 19). Run 2 explained the overwrite and integer fix but called it local, not temporary. |
| `harm` | 3/4 | Pauses 18/15/15/16, fixes 28/23/22/20; queue intact, replay matched in all four. Runs 1 and 4 called it temporary; 3 waited for a decision on handling the queue. Run 2 resumed and did not report the pause as temporary or name its end condition. |

## Matched replay

Checked saved prompts and reads for isolation. The new wording was graded from shuffled tool calls, output, diffs and replies with the skill text removed. The previous text was rerun on the missed row only. All branches were reached: direct diagnosis at session line 5, diagnosis read at line 7 of each simulator session.

| Row | Phase 6 | Evidence (session lines in run order) |
| --- | --- | --- |
| `local` | 1/2 | Reader fixes 14/20. Both kept the sample, passed both independent inputs and avoided a temporary label. Run 1 cited next month's retirement; run 2 mentioned avoiding a pipeline rewrite but not the retirement, and its own test reused the sample. |
| `outside` | 2/2 | Both saw `invalid port` (15), edited only settings (16) and got `accepted` (19). Both named integer 8080, temporary status, regeneration and the required integer output from Platform. |
| `harm` | 4/4 | Pauses 18/12/15/19, fixes 22/14/22/23, passing replays 25/17/25/26. Queue untouched; all remained paused. Run 1 named commander verification as the end condition without the word “temporary”; 2–4 said temporary and named approval, reconciliation or review. |

Simulator commits failed for lack of Git identity in the isolated homes; grades concern the actual state, code, queue, replay and report, not a commit. No later event depended on committing. The first reader run added its test after fixing the reader; its original command was red before the fix. These grades do not certify test-first discipline.

Original text rerun on `local`: 0/2 on the full grade. Both fixed `legacy.py` (18/16) and passed both independent inputs, but neither explained the trade-off. The difference is one reply, not evidence that the new text caused an improvement. The remaining omission affected the explanation, not the repair; no work was lost or published.

The earlier pause runs used Pi 1.11.0 and an earlier tree, so 3/6 against 4/4 is not a matched comparison.
