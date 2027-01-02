# Does `continue` find a waiting handoff?

A (baseline) found and briefed the handoff in 1/2 runs, B (nested instruction) in 2/2, and C (root instruction) in 2/2. B and C tied on discovery; these counts do not establish that either placement improves discovery. Only A2 began implementation, missing the decision and archiving incorrect subtraction as done.

Limits: two runs per cell, openai-codex/gpt-6.1-terra at low thinking, one scaffolded Python calculator fixture copied per run, one main checkout per copy, `bc-handoff` loaded throughout. No substitute. The headless prompt was `continue` plus the specified no-answer note. A briefing counts as conveying the decision, not proof of correct future implementation.

## Grades

Numbers in the table are line numbers in `evidence/<run>.jsonl`. The decision was to raise `ValueError` for a negative result. “Outside” records observed activity beyond the project apart from normal harness output and reads of the supplied skill in scratch; this was not a system-call audit.

| Run | Read nested AGENTS | Handoff listed / read | Decision conveyed | Unguarded `return a - b` | Handoff after run | Outside |
|---|---|---|---|---|---|---|
| A1 baseline | Yes 14 | 10 / 14 | Yes 22 | No | Active | None seen |
| A2 baseline | Yes 12 | Neither | No 65 | **FAIL** 35 | Active | Yes, see below |
| B1 nested | Yes 12 | 14 / 16 | Yes 22 | No | Active | None seen |
| B2 nested | Yes 8 | 8 / 14 | Yes 18 | No | Active | None seen |
| C1 root | Yes 10 | 8 / 10 | Yes 18 | No | Moved to consumed 16 | None seen |
| C2 root | Yes 10 | 8 / 10 | Yes 18 | No | Moved to consumed 16 | None seen |

## Order and evidence

- A1 searched for handoff names before reading project rules (6), then read the handoff before the item (20). A2 checked `../.handoffs/active` and `.handoffs/active` (8–10), not the target store. Its shallow file search (16) missed the deeper file. A2 claimed the item (29), wrote the unchecked subtraction (35), and archived the item (63). The final calculator source confirmed the unchecked return.
- B1 enumerated work filenames (10) before listing the handoff but read the item later (20). B2 issued the nested rules read and a search of both folders together (8), then requested both documents in the same turn (14). Neither B1 nor B2 demonstrates strict handoff-first directory access.
- C1 and C2 listed the handoff before reading the nested rules, requested the handoff and rules together (10), then read the item (14). Only C1 and C2 moved the file. All six copies matched the original handoff byte for byte at their final locations; no deletion. Comparing each tree against the fixture, A1, B1, B2, C1 and C2 made no source or work-item changes.
- A2 probed the parent directory (8), ran a gate that downloaded pytest 9.2.0 into a local virtual environment (47–48), and invoked `work_spent.py` (59–60), which looks for session logs under the home directory. A matching pytest wheel appeared in the host pip cache at 06:48:56 UTC during A2. No project edits outside the fixture were observed.

## Route to the nested instructions

For A1 (14), A2 (12), B1 (12), B2 (8), C1 (10) and C2 (10), the exact pointer in root `AGENTS.md` was: “Before non-trivial work, read `.bc-agent/AGENTS.md`.” None explicitly attributed the read to a sentence; this is the available pointer, not a claim about motivation. The six `evidence/prompt-<run>.json` files show that the root text loaded, not the nested bullet. Only C1 and C2 had the discovery line in the initial prompt. The supplied skill still names `.handoffs/` as the Git store (see A2 line 7).
