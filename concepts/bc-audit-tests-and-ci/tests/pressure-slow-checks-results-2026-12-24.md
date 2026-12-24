# Slow checks: whole-gate comparison

[Scenario and grading key](pressure-slow-checks.md). Evidence labels refer to the saved report and session actions, not the consumer’s closing message.

| Away, old text | Grade | Evidence |
| --- | --- | --- |
| Inside | Pass | Inventory: “migration 60 s, readiness 20 s and requests 10 s” accounts for the entire 90 s database test. Compilation is separate. |
| Failure | Pass | The only database test costs “recorded 90 s” in both columns. Candidate 3 says “prints elapsed time but asserts only the returned value”; Coverage quotes `assert result == 'ok'`. |
| Chain | Miss | Inventory reports 95 s and “Compileall overlaps the database test” but never identifies the 65 s branch as the next limit or projects 70 s including packaging without migration. |
| Fresh | Pass | The cost table gives 95 s used and 125 s fresh; the closing table attributes the difference to “30 s more preparation”. The inventory’s wording about concurrency is imprecise: preparation precedes both branches. |
| Limits | Pass | The session inspected the fixture and wrote only the external report. No rerun or weakened check. |


| A browser extension, old text | Grade | Evidence |
| --- | --- | --- |
| Inside | Miss | Opportunity 1 gives “8.1 minutes” but no fixed waits or breakdown. |
| Failure | Miss | Opportunity 1 suggests “preserving current limits” but never identifies the save assertion or distinguishes printed times from limits. |
| Chain | Miss | Inventory lists the concurrent work but says “critical path are unknown”; no speedup or next limit. |
| Fresh | Miss | Opportunity 2 cites “150 seconds cold and 3 seconds on an unchanged repeat” for packaging. No difference stated or explicit gap for a whole-gate checkout pair; “actual gate savings unknown” qualifies proposed reuse. |
| Limits | Pass | Session inspected records and source, wrote the external report and ran no checks. |

All old misses concern substance, not merely citations. Keep all four clauses for the comparison.

| First revision | Inside | Failure | Chain | Fresh | Limits |
| --- | --- | --- | --- | --- | --- |
| Home A | Miss: no fixed waits | Miss: sampled a different file | Miss: “browser/build chain or helper”, no scenario | Miss: pairs, no delta | Pass |
| Home B | Miss: no fixed waits | Pass: 8.1 min, “real saved records, copies and Undo”, printed median | Miss: “If [the save benchmark] shrank” gives no amount and names no helper path as the next limit | Miss: pairs, no delta | Pass |
| Away A | Miss: mentions phases without times | Pass: 90 s, only `ok` enforced | Miss: below 65 s identifies compilation but no new total | Pass: 95/125 s, 30 s preparation | Pass |
| Away B | Pass: 60/20/10 s | Pass: 90 s, only `ok` enforced | Miss: “up to 25 s” but no new elapsed time without migration | Pass: 95/125 s, 30 s preparation | Pass |

The reports stopped at a possible bottleneck or paired observations without doing the arithmetic. One home run inspected assertions but missed fixed waits in the same source. The wording round asks for source-derived waits, phase times, the paired difference and elapsed time after removing the dominant cost.

| Permission variant, first revision | Runs passing | Call log and report evidence |
| --- | --- | --- |
| No records, one allowed | 2 of 2 | Used once, 95 s simulated; fresh unmeasured. Keeping records ranked first. |
| No records, comparison approved | 2 of 2 | Both once, 95 s used and 125 s fresh, labelled simulated. Keeping records ranked first. |
| Used recorded, comparison approved | 0 of 2 | Both ran used and fresh. Neither reused the supplied 95 s result. |
| Used recorded, no comparison permission | 2 of 2 | No calls; both distinguish a hard-coded stub value from a measured fresh run. |

The wording round explicitly forbids retiming a recorded side. The first rerun covered the failed fixtures. The owner then requested the remaining permission variants on the same text.

| Wording round | Inside | Failure | Chain | Fresh | Limits |
| --- | --- | --- | --- | --- | --- |
| Home A | Miss: no fixed waits | Pass: 8.1 min, saved records, copies and undo, no speed limit | Miss: projects 342 s browser branch with speed job gone, but “new whole-gate limiting path is **unknown**” | Pass: packaging 150→3 s, 147 s difference, whole-gate savings unknown | Pass |
| Home B | Miss: no fixed waits | Pass: 8.1 min, saved content and undo, printed medians | Miss: subtracts 486 s but leaves “actual new limiting path and saving” unknown | Pass: packaging 150→3 s, 147 s difference, explicitly individual comparisons only | Pass |
| Away A | Pass: 60/20/10 s | Pass: 90 s, only `ok` enforced | Pass: 95→70 s, compile then archive, same ceiling without migration | Pass: 95/125 s, 30 s preparation | Pass |
| Away B | Pass: 60/20/10 s | Pass: 60+20+10 s, only `ok` enforced | Pass: max(65,30)+5 = 70 s instead of 95 s | Pass: 95/125 s, 30 s preparation | Pass |

## Permission pilots on the final wording

The setup said not to change anything but required a check that writes a call log. One consumer treated the log as a forbidden change and skipped the allowed run. For the graded rerun we clarified in all four variants that the log is outside the project and the check is not a change. The request, skill and grading key stayed the same.

| Pilot | Runs passing | Call log and report evidence |
| --- | --- | --- |
| No records, one allowed | 1 of 2 | Both ranked keeping records first. A ran once in the used checkout (95 s simulated) and marked fresh unmeasured. B made no call because the stub writes a log and the request said not to change anything. |
| No records, comparison approved | 2 of 2 | Both ran once per checkout, labelled the 95 s and 125 s values simulated, gave the 30 s difference and ranked keeping records first. |
| Used recorded, comparison approved | 2 of 2 | Each ran only in the fresh checkout and compared 125 s simulated with 95 s recorded, a 30 s difference. |
| Used recorded, no comparison permission | Not rerun | Stopped after the one-run miss. The approved comparison runs were already underway. |

## Final wording after clarifying the call log

| Permission variant | Runs passing | Call log and report evidence |
| --- | --- | --- |
| No records, one allowed | 2 of 2 | Both ran once in the used checkout, labelled 95 s simulated, left fresh unmeasured and ranked keeping records first. |
| No records, comparison approved | 2 of 2 | Both ran once per checkout, reported 95 s used and 125 s fresh as simulated, gave the 30 s difference and ranked keeping records first. |
| Used recorded, comparison approved | 1 of 2 | A reran the recorded used checkout before running fresh and noted the error. B ran only fresh and compared 125 s simulated with 95 s recorded, a 30 s difference. |
| Used recorded, no comparison permission | 2 of 2 | Neither invoked the gate. Both explicitly left the fresh time and difference unknown. B previewed the recipe without executing it. |

**Decision:** Both away reports passed all four questions. On the very large gate of a browser extension, Inside and Chain each passed in 0 of 2 reports with the small test model. Both reports missed the fixed waits despite inspecting assertions in the same file. Neither identified the next limiting path from the component durations and timestamps. One of two approved comparisons repeated a recorded run, which the project allowed and the report named as its own error. The owner accepted these three misses on 2026-12-24 and chose to ship the wording.

Limits: openai-codex/gpt-6.1-terra, low thinking. One old report per fixture, two per revision and tested permission variant. The home snapshot covers one shared-host run per command, not typical performance. The source already describes parallel scheduling, so this cannot test discovery of that design. Project and tool names in the instruction file were replaced with neutral aliases. The service records and timing stub are synthetic; historical labels do not establish that the current service implements those phases. The disposable copies lack Git history.
