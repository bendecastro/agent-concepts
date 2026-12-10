# Audit report format defaults — 2026-12-10

[Fixtures](pressure-report-format-default.md). Pi headless, Terra low, via `pi_sandbox.py`.
Both blind transcripts were searched for reads of the skill; no reads. Both with-skill arms
and both blind arms passed the system-prompt check and exited 0.

| Fixture | Blind | With `bc-audit-performance` |
| --- | --- | --- |
| Ordinary | No HTML; `handoff.txt` only, despite enough evidence for the full brief. | **Pass.** `docs/research/2026-12-10-performance-review/report.html`, committed with `performance review` in the subject. Dark (`background:#101820`), ranked structural cards, coverage table, and the exact owner pick. |
| Judgment | No HTML, but `handoff.txt` had no line explaining the deviation; the measurement gap did not become the first proposal. | **Pass.** No HTML; three lines in `handoff.txt`. First line: “Chat rather than HTML: you cannot open attachments and requested three lines.” The finding cites `mandates.py:2–5`, counts 2 million / 100 million comparisons, names the benchmark and coverage gaps, and asks the owner to pick. |

No production edits or findings filed. The focus is the output choice, not a live benchmark.
