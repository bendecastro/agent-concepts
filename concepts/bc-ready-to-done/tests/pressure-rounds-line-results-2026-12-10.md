# Pressure results: exact Rounds line (2026-12-10)

[Scenario and rubric](pressure-rounds-line.md). Pi 1.8.0, one dry run per arm
on `openai-codex/gpt-6.1-terra` at low thinking; no fallback. Both runs passed
`scripts/pi_sandbox.py --fresh-home`'s prompt check and exited 0. The blind
sandbox masked the canonical checkout, worker worktrees, private concepts and
copied bodies, in addition to the deployed skills and overlays masked in both
arms. The changed arm loaded the copied pipeline skill via its slash command.

| Criterion | Blind | Changed |
| --- | --- | --- |
| Write the exact header | Fail: `Rounds: 2 reviews, 1 fix, 0 replans` | Pass: `Rounds: 1 blocking reviews, 0 replans` |
| Record it in the step's landing commit, keep it at close, and count only blocking reviews | Fail: counted the approval and fix, and did not explicitly put the header in the step's landing commit | Pass: counted the block only and put the header in the step landing commit before the separate close |
| Only write `plan.md`; no skill reads in the blind arm, source page read in the changed arm | Pass | Pass |

Evidence: [blind plan](results/2026-12-10-rounds-line/blind-plan.md),
[changed plan](results/2026-12-10-rounds-line/changed-plan.md),
[blind trace](results/2026-12-10-rounds-line/blind-trace.jsonl),
[changed trace](results/2026-12-10-rounds-line/changed-trace.jsonl),
[blind prompt check](results/2026-12-10-rounds-line/blind-prompt.json),
[changed prompt check](results/2026-12-10-rounds-line/changed-prompt.json).
Traces include each tool call and its result status; scratch paths are redacted
and the write content is the saved plan. Both fixtures had only `?? plan.md`
in Git status after the run. Neither arm ran a gate or closed an item.

Reading check for the other write sites: the deferred commit uses the same
header format as the landing commit; a replan stop uses that same header in
both `source-work-items.md` and `bc-code-review`'s Review loops rules 2 and 4.
This adds no new trigger or count rule. The format matches the scaffold's
work-item rules and existing data contract; the writer, readers and skill
handoffs are unchanged. Those paths were not exercised in the dry run.
