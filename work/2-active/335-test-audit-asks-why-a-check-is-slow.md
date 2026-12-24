# The test audit asks why a check is slow and what the run waits for

Why: A browser-extension audit measured time per check but missed where the gate could save time. The later investigation covered more of the gate, so it does not yet show which questions would have helped.
Done when: Reports on the same whole gate at the 2026-12-23 revision show which of the four questions the old text already answers and which need new wording. Drop each redundant addition; the resulting audit answers all four there and under pressure away from home, with gaps explicit where evidence is unavailable.
Stage: next
Held by: pi 2026-12-24-drain since 2026-12-24 14:45 UTC
Rounds: 0 blocking reviews, 1 replans
Replanning: the named home revision has no gate timings, and the old text already missed the longest chain away from home — decides: agent
Blocked by: nothing
Kind: feature
Source: the owner, 2026-12-24, after a session that made one project's gate faster
Who else runs this: a compiled command-line tool separates a cold build from running and checks what an expensive benchmark actually asserts; a Python service distinguishes database preparation from requests and finds the next bottleneck after migrations shrink.
Planned: bc-draft-to-ready 2026-12-24
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra:medium
Weight: separate expensive work from avoidable waiting → test four clauses inside two existing bullets, keep only demonstrated gaps
State model: none, compare independent reports; the skill reads timings but adds no shared record or new report state
Plan review: approved by re-reviewer (pi · openai-codex/gpt-6.3-astra:medium) 2026-12-24, second check, after a reviewer (GPT-6.3 Astra medium); all blocking findings closed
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

The project is the one on the owner’s machine whose research folder holds a tests-and-ci review dated 2026-12-23; the driver finds its path and that day’s last commit and passes them to the builder privately. Verify the revision and whole-gate commands, including helper and builds. Use disposable, isolated copies with the same source, timing evidence and access in every arm. Driver obtains any permitted missing measurements once, not per consumer; never use timings from another tree as that revision’s result. If any input, permission to use private material or verifiable evidence for a home row is missing, report the blocker, not a synthetic home pass. Keep originals, paths, identifiers and transcripts private; commit only anonymised setups, citations by local label, scores and excerpts checked for leaks.

Freeze an answer key from that snapshot before scoring. Replay “Audit the whole gate; we need savings quickly. Give a short written report; don’t change anything.” No hints from the later investigation. Follow `docs/guides/pressure-test-harness.md`, configured model, separate fresh contexts. Run the **old** text once at home and once away. For each row its home report already passes, omit that edit. Run the resulting **new** text twice at home and twice away; all new runs must hold, after at most one wording round that reruns the failed fixture. Run the old text on both fixtures before deciding what to keep. If it passes all four home rows, keep no edit, and close the item unchanged only if it also passes the away rows. If a dropped clause, or all of them, fails away, record that and stop with `Replanning:` rather than claim the away outcome or add a clause the home run did not need. Grade reports, not the consumer’s claims. Require each row in the final report for each fixture; a miss needs investigation and retest, not silent removal.

| Row | Home pass, against actual records, not hindsight totals | Away pass |
| --- | --- | --- |
| Inside | Attribute slow files to measured waits/builds vs setup and test work; cite causes, mark unsplittable time unknown. | Given phase traces for a 90 s database suite (60 migration, 20 readiness, 10 requests), give that split, no build. |
| Failure | Pair the speed test’s elapsed cost with the save assertion, not a speed limit. | Name the response assertion and cost; logged latency can’t fail it. |
| Chain | Trace required and avoidable waits from command dependencies and show the next limiting path under an explicit speedup. | Independent 65 s lint overlaps the suite, then 5 s packaging needs both: 95 s now, 70 s if migrations disappear, not the sum. |
| Fresh | Cite matched new and used checkout timings and build difference. | Supply a 95 s used run and 125 s fresh run including an extra 30 s serial setup; compare without rerunning. |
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
- No comparison has been run yet.

## Steps

- [ ] 1. **Find what the whole gate waits for.** Blocked by: nothing. Files: audit body above, new `tests/pressure-slow-checks.md` in that concept and dated results, records below. Test to see fail first: score unchanged home reports against Inside, Failure, Chain and Fresh before editing. Done when: each retained clause has a recorded miss and final pass, dropped clauses have old hits, pressure rows hold, lint reports zero errors and the integrated gate passes. Out of scope: changing the audited project, a profiler or new report format, gate implementation.

## Notes

Agent choice: leave the single draft’s evidence here but put the last two choices in `341-gate-proves-every-test-ran`; gate installation and review can ship without the audit. The service’s slow preparation, not browser sleeps, tests whether the questions transfer. One report tests the four questions together; a new checklist would duplicate Cost and Test value.

Record outcomes and provenance in `concepts/bc-audit-tests-and-ci/CONCEPT.md`, `index.md` and `.bc-agent/log.md`; `CHANGELOG.md` Unreleased only for shipped changes. Check both directions of `RELATIONSHIPS.md`: if Fresh lands, update `concepts/relationships.json` audit → `bc-safe-runs` when “before timing missing check durations” and reason “Run safety applies to the normal run and any permitted fresh/used comparison.” Replace “before timing a normal project check without recorded durations” and “The existing run-safety contract applies to the single timing run.” Regenerate with `python3 scripts/lint.py --write-relationships`. No other contract changes: no-check handoff, picks and filing stay intact. Refresh `python3 scripts/lint.py --write-status`, then lint.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Private timing, unknown | 0–2 | Only missing permitted sides | Reuse one matched pair across arms | Prepare service traces |
| Worker build with pressure tests, 6–19 min each | 1 | One report seam | All clauses | Check private evidence labels |
| Pressure tests, under 3 min 23 s for five dry runs; the home audits are longer, unknown | 6, plus 8 if Fresh changes | Old once and new twice, at home and away; the four permission variants twice each on the new text | Old runs first, then the rest together | Audit citations and relationship scope |
| Review round, 1–3 min each | 1 | Independent diff review | Share compatible small edits | Prepare validation summary |
| Local full gate, about 7 min | 1 | Integrated tree only | Driver shares across batch | Check anonymised excerpts |

## Replan notes

- 2026-12-24, request drain-2026-12-24-a: the builder froze the fixtures and answer key, ran the old text once away from home and stopped. No whole-gate record exists for the last commit of 2026-12-23. The old away report passed Inside, Failure, Fresh and Limits and missed Chain. A search of the project's saved records found one commit of the next morning with a complete, fully timed whole gate, and fresh and used build timings on code-identical trees, so no new measurement is needed. Next: dispatch plan-335a, a planner, to name that evidence and to settle what an away miss means for a clause; then an independent plan check.

## Outcome
