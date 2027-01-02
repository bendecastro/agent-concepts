# Reading check: R1.7 transcript-check branches (item 322, 2026-12-22)

Text checked: `body/SKILL.md` § What every child packet adds, the paragraph beginning "Before accepting the result, search the child's transcript".

AGENTS.md § Test allows a reading check instead of a pressure test for a one-sentence mechanical rule: one fixed action at a named moment, with nothing to weigh. Each clause below qualifies: the moment is named (a miss found, a second search done, no transcript reachable) and the action is fixed (relaunch, report, say so). Accepting a read and the first send-back are covered by the pressure check case (`pressure-read-first-line-results-2026-12-22.md` § Check).

| # | Clause as shipped | Why mechanical | A reader must find | Result |
|---|---|---|---|---|
| 1 | "follow up with the same child if supported, otherwise relaunch with the same packet" | Moment: the send-back, follow-up unsupported. Action: relaunch with the unchanged packet. No choice of content. | Relaunch is the fallback and the packet is the same one; "once" carries its reason. | PASS |
| 2 | "Search again; report a second miss with the result." | Moment: the child returns after the send-back. Action: search, and on a miss attach it to the reported result. No third send-back to weigh. | The second search happens and a miss is reported with the result, not accepted silently. | PASS |
| 3 | "If you cannot access a transcript, say so in your report." | Moment: no transcript or event log reachable. Action: state that in the report. | The parent may not claim the skill was read; it reports the check as not done. | PASS |

All three PASS from the shipped text.
