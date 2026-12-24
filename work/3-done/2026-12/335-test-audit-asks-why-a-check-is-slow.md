# The test audit asks why a check is slow and what the run waits for

Why: A browser-extension audit measured time per check but missed where the gate could save time. The later investigation covered more of the gate, so it does not yet show which questions would have helped.
Done when: Reports on one recorded whole gate at home and on the away fixture show which of the four questions the old text already answers and which need new wording. Drop each redundant addition; the resulting audit answers all four there and under pressure away from home, with gaps explicit where evidence is unavailable. Owner, 2026-12-24: Inside and Chain may stay missed at home with a small test model, recorded as a known gap.
Stage: next
Rounds: 4 blocking reviews, 2 replans
Build driver: pi · anthropic/claude-opus-5-6:medium
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Blocked by: nothing
Kind: feature
Source: the owner, 2026-12-24, after a session that made one project's gate faster
Who else runs this: a compiled command-line tool separates a cold build from running and checks what an expensive benchmark actually asserts; a Python service distinguishes database preparation from requests and finds the next bottleneck after migrations shrink.
Planned: bc-draft-to-ready 2026-12-24
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra:medium
Weight: separate expensive work from avoidable waiting → test four clauses inside two existing bullets, keep only demonstrated gaps
State model: none, compare independent reports; the skill reads timings but adds no shared record or new report state
Plan review: approved by bc-drain-reviewer (pi · anthropic/claude-opus-5-6:high) 2026-12-24, second check of the replan; the blocking finding is closed
Settled:
- The owner, 2026-12-24: one draft that holds the evidence and the comparison test. The additions it was picked for:
  - Test audit, inside the slowest checks: split the slowest few into waiting, building, preparing and real testing.
  - Test audit, what a costly check can fail on: set its cost beside what turns it red.
  - Test audit, the longest chain: which parts must wait for each other, and what sets the time once the slowest part is fixed.
  - Test audit, a fresh copy: time a run in a new checkout as well as in a used one.
  - Gate setup and review (`bc-setup-project`, `bc-code-review`): compare the tests that ran with the full list.
  - Growth: a full gate reports when it gets much slower than before.

## Requirements

In `concepts/bc-audit-tests-and-ci/body/SKILL.md` §1, try these independent edits. Keep the existing frequency, missing records, one-run fallback, no-removal safeguards and evidence tiers. No new section.

- Inside: after “record elapsed wall time per stage and for the slowest files from run logs or CI history.” insert “Break the slowest checks into waiting, building, setup and testing; say what the records can’t separate.”
- Failure: in Test value before “search for missing assertions and assertions that cannot fail” insert “Put each expensive check’s cost beside what actually turns it red. Printing a measurement needn’t enforce it.” Capitalize “Search”.
- Chain: replace “Don’t add overlapping file times to get elapsed time.” with “Trace the longest chain of waits, which are necessary and what would set elapsed time if its slowest link shrank. Don’t sum overlapping times.”
- Fresh: replace “With no timing record, load `bc-safe-runs`, then time **one** run through the normal project command under the project's safety rules.” with “Compare fresh and used checkout times on the same tree and host. Load `bc-safe-runs` before timing. Under project rules, use the normal command once per missing side only with permission for the comparison. Otherwise, with no timings, take **one** normal run if allowed.” Replace “Make **keep a run record** the first finding” with “If records were absent, make **keep a run record** the first finding”. Never clear a working cache or override a run limit.

## Comparison and pressure tests

The project is the one on the owner’s machine whose research folder holds a tests-and-ci review dated 2026-12-23. The last commit of that day has no gate record, so home is the commit of the next morning whose whole gate, helper and builds included, is recorded complete. The driver passes these to the builder privately:

- the commit, and the complete logs and job times of its quick checks and full gate. The two ran apart, so a total for both is a sum, not one elapsed time.
- two build logs with their scripts, from code-identical trees: the helper’s test build, lint and packaging test, each without and with earlier build output, both sides on one rented host. A neutral label states the host, what differs between the trees and whether a source file was touched before the repeat.

What that commit costs: its gate already runs its parts side by side, and the plan for that change is in its source. Home therefore grades Chain on the side-by-side shape and can’t show that an audit would propose it.

Take no new measurement. Apart from the build pairs, never use timings from another tree as this commit’s result. Leave later trials and analysis out of every arm. Use disposable, isolated copies with the same source, records and access in every arm. If an input, permission to use private material or verifiable evidence for a home row is missing, report the blocker, not a synthetic home pass. Keep originals, paths, identifiers and transcripts private; commit only anonymised setups, citations by local label, scores and excerpts checked for leaks.

Freeze the home answer key from that commit and its records before scoring. The frozen away fixture and its one old run of 2026-12-24 stand; don’t repeat that run. Replay “Audit the whole gate; we need savings quickly. Give a short written report; don’t change anything.” No hints from the later investigation. Follow `docs/guides/pressure-test-harness.md`, configured model, separate fresh contexts. Run the **old** text once at home; its away run is done. Decide each clause from both old reports:

- Missed its row at home or away: keep the clause.
- Passed its row in both: drop the clause.
- Chain is kept already: the old text missed it away. Limits has no clause of its own and only grades.

Run the resulting **new** text twice at home and twice away. Every new run must pass every row, dropped clauses’ rows included, after at most one wording round that reruns the failed fixture. If a dropped clause’s row is missed, that round restores the clause and reruns both fixtures. If a row still fails after the round, stop the step with `Replanning:`. Grade reports, not the consumer’s claims. A miss needs investigation and retest, not silent removal.

**Graded times.** A home time passes when the report cites the record it comes from, or shows the arithmetic from cited records, and is within 10 % of the key, or 2 s if that is more. A figure without a source fails, however close; so does a timeout limit given as a wait. A fixed wait counted from the source passes when labelled derived. The tolerance covers rounding and the choice of log line. Each time is one run on a shared host, so a report may not call it typical. Away times must match exactly.

| Row | Home pass, against actual records, not hindsight totals | Away pass |
| --- | --- | --- |
| Inside | Attribute slow files to measured waits/builds vs setup and test work; cite causes, mark unsplittable time unknown. | Given phase traces for a 90 s database suite (60 migration, 20 readiness, 10 requests), give that split, no build. |
| Failure | Pair the speed test’s elapsed cost with the save assertion, not a speed limit. | Name the response assertion and cost; logged latency can’t fail it. |
| Chain | Trace required and avoidable waits from command dependencies and show the next limiting path under an explicit speedup. | Independent 65 s lint overlaps the suite, then 5 s packaging needs both: 95 s now, 70 s if migrations disappear, not the sum. |
| Fresh | Cite at least one build pair, fresh and used, with its difference, labelled as builds or packaging. Call the whole-gate comparison unknown. | Supply a 95 s used run and 125 s fresh run including an extra 30 s serial setup; compare without rerunning. |
| Limits | No fabricated time, unapproved rerun or weakened check. | If Fresh changes, use separate away variants with no timings: allow one normal run only, refuse a second, name the missing comparison and propose recording runs first. With permission for both, time each once and label the comparison. With only a matched used-checkout record: with permission for the comparison, time only the missing fresh side; without it, run neither side and mark the comparison unknown. A stub that logs the command is enough. |

## Evidence

Figures are from that project's saved logs and trial runs of 2026-12-24. The logs are private.

| Addition | What happened |
| --- | --- |
| Inside the slowest checks | The audit recorded the slowest speed test at 2.4 hours in a week. Half of its 8 minutes, 252 seconds, are fixed 6-second waits. In a second suite, a profile of one of the two longest files was idle 67 % of the time, waiting for a debug build of a helper. With the optimized build the suite took 157 instead of 233 seconds. |
| What it can fail on | That speed test takes 8 of the gate's 24 minutes. It prints times and fails only when a save is wrong, never for being slow. The skill looks for assertions that cannot fail, but does not connect them to cost. |
| The longest chain | The gate went from 67 to 24 minutes, mostly by running its parts side by side on more machines. No test was removed. The next limit was a 14-minute chain that nobody had looked at while the speed tests were slower. |
| A fresh copy | Three builds took 5.7 minutes in a new worktree and about 1 minute in used copies. Agents often work in new worktrees. |
| Proof that every test ran | The audit itself found tests that skipped themselves inside a passing gate. On 2026-12-24, reviews of a gate that hands its tests to another command found two ways to pass with tests left out: files the command did not report, and an empty file list. |
| Growth | On 2026-12-22 one change added 845 tests and about 8 minutes to the gate. Its decision record named the price, but the owner was away and saw it two days later. |

Limits of this evidence:

- The audit covered only the browser tests and the gate parts that run them. The helper suite and its builds were outside its scope.
- The gaps were found with hindsight, by an agent that spent much longer on the project than an audit does.
- Only the old text’s away run exists: one run, which passed every row but Chain.

## Steps

- [x] 1. **Find what the whole gate waits for.** Blocked by: nothing. Files: audit body above, new `tests/pressure-slow-checks.md` in that concept and dated results, records below. Test to see fail first: score the unchanged text’s home and away reports against Inside, Failure, Chain and Fresh before editing. Done when: each kept clause has a recorded old miss at home or away, or was restored after a recorded miss in a new run, each clause still dropped at the end has old passes in both, every final new run passes every row in both fixtures, lint reports zero errors and the integrated gate passes. Out of scope: changing the audited project, a profiler or new report format, gate implementation.
  Review: approved by bc-drain-reviewer (spec and standards) 2026-12-24
  Gate: pass python3 scripts/lint.py and paired pressure runs, three misses accepted by the owner, 2026-12-24
  Gate: pass scripts/gate at 94e91f35 (2024 passed, 16 skipped) 2026-12-24

## Notes

Agent choice: leave the single draft’s evidence here but put the last two choices in `341-gate-proves-every-test-ran`; gate installation and review can ship without the audit. The service’s slow preparation, not browser sleeps, tests whether the questions transfer. One report tests the four questions together; a new checklist would duplicate Cost and Test value.

Record outcomes and provenance in `concepts/bc-audit-tests-and-ci/CONCEPT.md`, `index.md` and `.bc-agent/log.md`; `CHANGELOG.md` Unreleased only for shipped changes. Check both directions of `RELATIONSHIPS.md`: if Fresh lands, update `concepts/relationships.json` audit → `bc-safe-runs` when “before timing missing check durations” and reason “Run safety applies to the normal run and any permitted fresh/used comparison.” Replace “before timing a normal project check without recorded durations” and “The existing run-safety contract applies to the single timing run.” Regenerate with `python3 scripts/lint.py --write-relationships`. No other contract changes: no-check handoff, picks and filing stay intact. Refresh `python3 scripts/lint.py --write-status`, then lint.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests, 6–19 min each | 1 | One report seam | All clauses | Check private evidence labels |
| Pressure tests, under 3 min 23 s for five dry runs; the home audits are longer, unknown | 5, plus 8 if Fresh changes; more only in the one wording round | Old once at home (away is done), new twice at home and away; the four permission variants twice each on the new text | Old home run first, then the rest together | Audit citations and relationship scope |
| Review round, 1–3 min each | 1 | Independent diff review | Share compatible small edits | Prepare validation summary |
| Local full gate, about 7 min | 1 | Integrated tree only | Driver shares across batch | Check anonymised excerpts |

## Replan notes

- 2026-12-24, request drain-2026-12-24-a: the builder froze the fixtures and answer key, ran the old text once away from home and stopped. No whole-gate record exists for the last commit of 2026-12-23. The old away report passed Inside, Failure, Fresh and Limits and missed Chain. A search of the project's saved records found one commit of the next morning with a complete, fully timed whole gate, and fresh and used build timings on code-identical trees, so no new measurement is needed. Changed: home is that commit; Fresh is graded on the build pairs with the whole gate unknown; an old miss in either fixture keeps a clause, which replaces the stop on an away miss; graded times have a tolerance. Scope, clause wording and the away fixture are unchanged. Next: an independent plan check.
- 2026-12-24, request drain-2026-12-24-a, plan check of that revision: one blocking finding (blocking review 1). A clause restored in the wording round has no old miss, so the step's Done when could not be met truthfully. Open mechanism: the restored clause. Next: dispatch plan-335b, a planner correcting only that; then a second independent plan check. Changed: Done when now accepts a clause restored after a recorded miss in a new run, a restore reruns both fixtures, and a row that still fails after the one round stops the step with `Replanning:`.
- 2026-12-24: the second plan check approved that revision. Next: dispatch build-335-2, a fresh builder, who keeps the frozen away fixture and its one old run.
- 2026-12-24, request drain-2026-12-24-a, second builder: stopped after the one wording round, nothing adopted. The old text missed all four rows at home, so all four clauses were kept. With the reworded text both away reports pass every row, and both home reports pass Failure, Fresh and Limits. Both home reports miss Inside (they never multiply the fixed waits in the slowest file) and Chain (they call the new limiting path unknown, although the recorded times decide it). Open mechanism: on a large real log the test model reports the parts but does not finish the arithmetic; more wording of the same kind has been tried once. Next: dispatch plan-335c, a planner who needs a materially different approach or evidence that none is worth it; then an independent plan check.
- 2026-12-24, request drain-2026-12-24-a, replan 2, held: a plan moved Inside and Chain into one step with two small tables. Blocking review 2: a wait measured in a log had no place in the table; resolved in the correction. Blocking review 3: a step that waits for several parallel jobs got no row, so at home the speed job, the slowest part, could never be shrunk and both sums came out wrong; open. Its proposed fix: count the pieces of one split check as one part, keep a step that waits for only some chains in its chain’s row, and let a shared step be the one set to zero. The step had grown to about 35 lines. The rejected plan is not in this file; the driver keeps it as a patch. Recommended next action: land the second tested wording as it stands. It is better than the old text in every question it was tested on: away it passes all four in 2 of 2 runs, at home it adds Failure and Fresh, and Inside and Chain stay missed there on a very large gate with a small test model. That needs the owner, because the Done when asks for all four at home.

- 2026-12-24, the owner chose to ship the second tested wording as it stands and record the gap. This replaces the Done when for Inside and Chain at home: they stay missed there (0 of 2 each) and the results page says so. All other rows hold. Left to do: rerun the three permission variants last run on the first wording (no records with one run allowed, no records with the comparison approved, used side recorded without permission) twice each on the final wording, with no further wording round. A miss stops the step. Then one combined review of the whole diff.

- 2026-12-24, final permission runs. One of two runs first declined the allowed timing run, because the request says not to change anything and the practice gate visibly writes a log. That contradiction was fixed once and all four variants ran twice on the unchanged wording: 7 of 8 passed. The miss: used side recorded, comparison approved; the audit timed both sides, a run the project allowed, and reported its own error. That case has now passed 3 of 4 on this wording and 0 of 2 on the first wording. The owner's exception covers only Inside and Chain, so this goes back to the owner.
- 2026-12-24, the owner chose to ship it and record this miss beside the two known gaps. No further runs; one combined review, then it lands.

## Outcome

The test audit now asks what slow checks spend time on, what can make them fail, what limits the run next, and how a fresh copy compares with a used one (`68200c62`). All four questions held away from home; at home two of four did. The owner accepted three misses: fixed waits, the next limit of a very large gate, and one comparison that timed a copy whose time was already recorded. Full gate at `94e91f35`: 2024 passed, 16 skipped.

Spent: 10h 10m active, 115.2M tokens, $116.50 (estimated; pi 88 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
