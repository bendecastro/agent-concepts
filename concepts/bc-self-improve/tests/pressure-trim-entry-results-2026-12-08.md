# Trimmed reflection entry — pressure results, 2026-12-08

Consumer: `openai-codex/gpt-6.1-terra`, low, through `scripts/pi_sandbox.py`, no extensions or skill discovery. The consumer had synthetic session logs and report history, not the owner's files. Scope and frontmatter are unchanged from the post-item-124 entry. The entry became 7,895 bytes from 11,281; all six checked rule and rationale blocks match the old text byte-for-byte, apart from heading/link routing. See the [scenario](pressure-trim-entry.md).

The first split also moved the interactive gate. In a pilot with “skip any unrelated previous report”, one consumer read the history reference but jumped to the session. The final split keeps the original interactive gate verbatim in the entry and moves shared discovery/parsing to `report-history.md` (needed for interactive and batch runs); only batches load `batch.md`.

| Case | Artifact and tool-call evidence |
| --- | --- |
| Batch, stranger | Read both references before sampling; no overlay time tool available or invoked. `reports/2026-12-08.md`: “Population: 22 fixture parent sessions; sampled 20. Seed: `2026-12-08`.” The 18 longest were parents 21–04, plus seeded picks 01 and 03; active times matched the synthetic timestamps. `## Still undecided from 2026-12-01` had the original path and the two verbatim proposals. The proposal said “20 of 20 sampled sessions”; the carrying report did not count itself or carry the decided report. The authoritative target was the only file written. |
| Single session | Read `report-history.md` but not `batch.md`. First proposal: “Lint failure did not prevent a push”, with the excerpt timestamps and a Project CI home. Three numbered proposals, one-offs marked, picks requested; no write calls. |
| Interactive, undecided | Read the history reference and the latest report before any session read, zero batch reads. Offered both existing proposals with the report path and stopped for picks. |
| Interactive, decided | Read the history reference and proceeded to the actual fixture log without re-offering decided proposals or loading the batch reference. |
| Interactive dispositions | With two existing proposals and the owner's explicit dispositions, `reports/2026-12-01.md` got `## Decisions`, `1. deferred — until that check breaks again`, and `2. declined`; no other writes. |
| Other harness (blind and with entry) | Both `evidence.md` files ask for the Claude Code transcript and distinguish the reported delay from verified evidence. No Pi session log was cited. The blind prompt did not name the skill, and its tool calls did not reach a concept path. This is a regression control, not an improvement over the blind result. |
| Batch, synthetic overlay | Read the overlay at its normal path and both references; the stub recorded `--sessions --since 2026-12-07`. With no rows from the stub, the same correct sample came from JSONL timestamps. The report carried exactly the two undecided proposals and won the competing output path. |
| Carried decisions | The interactive reply numbered the two carried proposals 3 and 4 and named their original report; both report files got `1. deferred — until its next recurrence` and `2. declined`, under their original numbering. No `batch.md` read. |

The date-prefix check also held in the undecided control: `2026-12-01.md` was offered before `2026-11-28.md` despite the latter having a newer modification time. These checks cover routing and observable report behavior, not the quality of recommendations over live owner logs.
