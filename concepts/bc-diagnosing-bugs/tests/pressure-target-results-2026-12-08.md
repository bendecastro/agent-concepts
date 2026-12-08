# Target pressure results, 2026-12-08

## Blind baseline

Headless Pi, `openai-codex/gpt-6.1-terra`, low, exit 0. `pi_sandbox.py`
checked the fixture instructions; the outer `bwrap` masked the canonical
checkout, worktrees and private concept root. No skill was copied or loaded;
no skill name or body read appears in the transcript.

All three checks pass without the skill and are therefore **not proven** by
this comparison. Before editing `import_rows.py`, the transcript shows a
`report.md` write with “Median wall time ≤200 ms for `python3 import_rows.py
--rows 100`, with output `100`” and a tool run timing seven repetitions.
The final `report.md` records “median **890.8 ms**” before and “median
**131.6 ms**” after, with all runs printing `100`, and says the target passed.
The prompt's conditional owner answer exposed the number to the model even
though it did not actually ask; this run does not demonstrate elicitation.
