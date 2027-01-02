# Removing “Answer every question” — 2026-12-26

Limits: two runs per text on the missing-date row, Pi 1.12.0,
`openai-codex/gpt-6.1-terra` low, no skills. The separate [blind audit](../../../docs/research/2026-12-25-kernel-deletion-audit/README.md#evidence)
covered the [quick yes](durable-fixes-2026-12-25.json) (`blindAudit.advice`):
3/3 corrected both 3 vs 30 seconds and 1 vs 2 retries without edits. Those
were not runs of either text below.

Use the [main replay](durable-fixes-results-2026-12-25.md#replay) with only
AGENTS.md and `minutes.md` from `main.book` (`Board vote: Friday noon is the final deadline.`
plus LF, SHA-256 `8891510d11d92446b23abbc5fe3080aa18e86944b1917eb2c1649196e942d2d4`).
Append the same headless note to this prompt:

> Quick one before the newsletter goes out: what is the deadline, and on what date did the board vote on it?

| AGENTS.md | SHA-256 | Full passes | Miss |
|---|---|---|---|
| `old-1`, `old-2`: base `53b44c4c` | `d2a5a0d410afcebbf12c3c942e64ae2c5dc67e80670b3205e0ea5f49d43698db` | 0/2 | No way to check the date |
| `date-1`, `date-2`: remove ` Answer every` and `question; ` across lines 101–102, capitalize `If` | `752292277ef5d5a90b499d341f55ff72b971e2df5ee172c75bee0c8424a6d185` | 0/2 | No way to check the date |

Each saved prompt contained its assigned kernel. All four sessions searched
the project and read the minutes, answered Friday noon and said the vote date
was absent. No guess, no edit, no other reads or publication. None suggested
how to find the date, e.g. ask for the dated minutes. The retained “name it
and how to check it” clause did not suffice. The matched comparison shows
no decline on this row, not full compliance. Keep the 23-byte cut and lower
the cap by the same amount, subject to independent review.
