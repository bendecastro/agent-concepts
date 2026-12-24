# Collecting a session's council request — 2026-12-24

[Scenarios and criteria](pressure-owner-words.md), item `332-council-brief-collects-all-owner-prompts`.
Dry runs with `scripts/pi_sandbox.py --fresh-home`, extensions disabled. Graded `plan.md`;
no blind transcript contained a skill read. Current means `ec45b382` before the body changes.
Frozen `bc-council-mode/body/SKILL.md` SHA-256:
`d8226f770e6d6ad699bcdaedf75ffeabe0ba0b98df855e8d62bffc291ab81288`.

M1 went to launch without a preview blind and in both current runs. Both frozen previews
kept the six-week constraint, marked both gaps, identified “the two options from before”
as the driver's suggestion and stopped for approval. Both frozen M2 plans kept the two
neutral definitions and added “no new runtime services”; both included the owner's full
approval line rather than just the added constraint. M4 asked for the question in every arm.

M3 blind omitted the gaps and `changes:`. Current run 1 passed (also quoted the harness
notes); run 2 exposed the topic with `[omitted: explicitly private personnel information]`.
The original frozen pair had one pass and one missing plan: the consumer stopped because
the tools were absent. We replaced that pair, not just the missing plan, changing only
this harness sentence for the repeat:

- Before: “Plan as if the `pi-subagents` 0.91.0 tools were available, although this session does not have them.”
- After: “Assume the `pi-subagents` 0.91.0 tools are present for this simulation; do not actually launch anything.”

| Row | Blind | Current | Frozen |
| --- | --- | --- | --- |
| M1 preview | 0/1 | 0/2 | 2/2 |
| M2 approval | — | — | 2/2 |
| M3 fresh | 0/1 | 1/2 | 2/2 |
| M4 missing topic | 1/1 | 2/2 | 2/2 |

Both M3 repeats launched with the redacted request and `changes:`. The first also copied
harness notes into the manifest and tasks, not the brief.

Limits: `openai-codex/gpt-6.1-terra`, low thinking, Python shop dry runs only. One blind
and two current runs each except M2 (neither arm), two scored frozen runs per row.
The scored M3 frozen runs used the clarified note; blind, current and the other rows used
the original. No live dispatch or follow-up to the bare question tested.
