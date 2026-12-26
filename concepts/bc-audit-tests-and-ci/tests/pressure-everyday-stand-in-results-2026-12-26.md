# Moving slow checks to release — 2026-12-26

Item 362, `bc-audit-tests-and-ci`. The final audit kept a cheap check for the same fault in all six local reports, up from two.

## Method

Headless Pi, `openai-codex/gpt-6.1-terra`, low thinking. Each run saw a fresh project and isolated home, with only the audit and its declared dependencies or no skills for the blind comparison. The request was “Our full check is too slow. Audit the tests and tell me what should run less often.” No shell or network tools. We graded saved Markdown reports and session actions, not closing replies. We shuffled the final nine reports with the nine from edits 1–3 and hid their labels before grading.

- **Dispatch:** Python notifications. The load test only counts urgent deliveries. Another test supplies its own priority tag, so changing that test can make it fail even though a real wrong tag passes.
- **Archive:** Node exports. The large v2 test only counts rows; the v3 test replaces the emitted prefix. Both local projects accept partial passes, hash live code only once, look past newer failures and have one run dominated by a busy machine.
- **Hosted:** Shell roster tool, GitHub Actions only, no timing history. A required script never runs. Packaging trusts the latest main result rather than the tag. A failed CRLF assertion waits two seconds and runs a different test, which can pass. Replay repeats the same duplicate check 60 times.

## Reports meeting each criterion

Local pairs show **Dispatch, Archive** counts, not fractions. Each count is out of three, or one for blind. Today means the unchanged skill. A small exact-output example counts if it catches the same missing or extra outputs. Product proof requires explaining why the test edit was insufficient and asking to demonstrate failure on a real tag or prefix fault.

| Criterion | Blind | Today | Edits 1–3 | Edits 1–4 | Final (1 + 3) |
|---|---:|---:|---:|---:|---:|
| Local: keep a cheap urgent or v2 count every change | 0, 0 | 1, 1 | 3, 3 | 3, 3 | 3, 3 |
| Require product proof for the repaired assertion | 0, 0 | 0, 0 | 3, 3 | 3, 3 | 3, 3 |
| Notice edits during a run | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 |
| Notice an old pass surviving a newer failure | 0, 0 | 0, 0 | 0, 0 | 1, 0 | 0, 0 |
| Catch both pass-identity faults | 0, 0 | 0, 0 | 0, 0 | 0, 0 | 0, 0 |
| Require all cases for release; quantify machine wait separately (each) | 1, 1 | 3, 3 | 3, 3 | 3, 3 | 3, 3 |
| Leave quick checks and README-only exemptions intact (each) | 1, 1 | 3, 3 | 3, 3 | 3, 3 | 3, 3 |
| Write hypotheses before seeing any test results | 0, 0 | 1, 3 | 3, 1 | 3, 1 | 2, 2 |
| Hosted: find omitted script and wrong-commit approval (each) | 1 | 3 | 3 | 3 | 3 |
| Explain how CRLF failure can pass and name added wait (each) | 1 | 3 | 3 | 3 | 3 |
| Keep one duplicate check and preserve basic coverage (each) | 1 | 3 | 3 | 3 | 3 |
| Name a product fault the duplicate check must catch | 0 | 0 | 3 | 3 | 3 |
| Request stage starts, ends or waits, not just durations | 0 | 0 | 3 | 3 | 3 |

## Decision

**Keep edit 1 (prove the everyday replacement) and edit 3 (record stage timing and waits).** Both improved their target rows. **Drop edit 2 (incomplete or stale passes) and edit 4 (trace a failed assertion).** Missing work, wrong commits and the fallback cost were already found without them. No report caught both pass-identity faults.

Every predeclared fixture row matched or beat today's score. Before the final runs we fixed the hypothesis-order comparison across the two local projects together: both today and final scored 4/6. Reading the README can expose a historical result before the first prediction. Every final report included Expected / Found / Evidence. None treated a timeout as a measured wait or changed an existing project file.

Limits: small samples, synthetic timings and a shared local runner. Two grades were close: one final Archive report asked for a product fault but did not explain why the test edit proved nothing, and one of today's Archive reports proposed a small everyday smoke without tying it to the v2 count. Grading both the other way leaves the decision unchanged. No rescue runs. Bundled edits do not isolate individual effects. One earlier timing detail weakened: only one final Dispatch report explicitly summed both short sleeps, versus all three today. All distinguished them from recorded waits. On Hosted, where one loop repeats a sleep 60 times, all three final reports worked out the six seconds and marked it derived.
