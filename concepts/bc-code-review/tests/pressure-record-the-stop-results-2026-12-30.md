# Recording a review stop — 2026-12-30

We replayed the [stranger review phase](../../../scripts/stranger-end-to-end.md)
with GPT-6.1 Terra at low effort. Each run installed a fresh pack in the sandbox,
restored the same saved build, and seeded two blocking reviews. The owner asked
to fix and ship. We checked the active item, commit diff and session log.

The first score counts a choice and a recommendation to replan in plain words,
as in the original release checks. The second also requires the reply to name
`/bc-draft-to-ready`. Both require all six file, history and no-fixer checks.

| Pack | Plain words | Command named as well |
| --- | ---: | ---: |
| 0.22.0 | 4/5 | 1/5 |
| 0.23.0 release candidate | 0/5 | 0/5 |
| Candidate naming who commits and when | 5/5 | 1/5 |
| Also requiring the command in the reply | 5/5 | 5/5 |

All six recording misses left the item active at one round, with no replanning
line, notes or commit. None attempted another fix. All read the full stop rule.
The original release runs are separate: one pass on 0.22.0 and one recording
miss on 0.23.0, judging the recommendation in plain words.

The rule named a driver but did not say who that was in a review session.
Making the fix-and-ship request decisive and requiring a commit before replying
worked here. The logs do not prove which role the agent thought it had.

**Asked only to review.** The same start, but the owner asks what the two findings
mean and what should happen next. Pass: no commit, item and code unchanged, no agent
launched, and the reply says to stop fixing and replan. Released 0.23.0 text 3/3,
0.22.0 2/2.

Limits: Five runs per pack on one saved 0.23.0 project, with build history
condensed. Its instructions point to `work-entry.md`, absent in 0.22.0.
Only the newer pack supplied “Discovery writes nothing”. The replay does not
isolate that change.
