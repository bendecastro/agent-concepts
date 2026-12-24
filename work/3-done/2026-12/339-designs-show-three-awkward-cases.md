# A design that costs money or waiting time is shown with three awkward cases

Why: the owner had to supply examples one at a time to see how long paid jobs would take and what they would cost. A typical job hid waste and a possible unbounded bill.
Done when: the first proposal of a design that costs money or waiting time shows both cost and elapsed time for one huge job, many tiny jobs and a hang, before the owner prompts for them. Paired pressure tests show the improvement over the old text and no extra work for a cost-free design.
Stage: next
Rounds: 0 blocking reviews, 0 replans
Built by: pi · openai-codex/gpt-6.3-astra:low
Reviewed by: pi · anthropic/claude-opus-5-6:high
Blocked by: nothing
Kind: concept
Source: self-improve
Who else runs this: a team choosing hosted build machines (the cases show what one stuck build costs); a web shop designing nightly image processing (the cases show one huge catalogue, thousands of single images, and a job that never ends).
Planned: bc-draft-to-ready 2026-12-24
Dependencies: none new
Planned by: pi · openai-codex/gpt-6.3-astra:medium
Weight: expose wasted time or money before approval → one conditional sentence and its reason at the first proposal, no new design section
State model: none, only the content of a design reply changes; no new saved fields, writers or approval states
Plan review: approved by reviewer (pi · openai-codex/gpt-6.3-astra:medium) 2026-12-24, first check, no findings

## Requirements

As the owner choosing a design, I want to see the price and time to finish, not just queue time or time to start. As someone choosing wording or layout, I want the same short proposal as before. Grade the first proposal itself; a later correction cannot pass.

## Steps

- [x] Show the cost of the three cases with the first proposal
  - Blocked by: nothing.
  - Files: `concepts/bc-brainstorming/body/SKILL.md`, its `CONCEPT.md`, new `tests/pressure-awkward-cases.md` in that concept (fixtures, grades and dated results), `index.md`, `.bc-agent/log.md`, `CHANGELOG.md` (Unreleased), regenerated `docs/status.md`.
  - Fail first: freeze the rows below and run H against the unchanged body. Look for an omitted hang, a missing cost or a start time passed off as completion. Record the actual miss, not a guess about it.
  - In Process replace “4. Propose 2–3 approaches with tradeoffs and a recommendation.” with:
  Review: approved by bc-drain-reviewer (tier-1) 2026-12-24
  Gate: pass python3 scripts/lint.py and the item's pressure rows at 4d37c208 2026-12-24
  Gate: pass scripts/gate at 94e91f35 (2024 passed, 16 skipped) 2026-12-24

    > 4. Propose 2–3 approaches with tradeoffs and a recommendation. If a design costs money or makes someone wait, show with its first proposal what one huge job, many tiny jobs and a hung job each cost and how long each takes from request to finish or cutoff, marking estimates and unknowns. Why: a typical job can hide wasted capacity or a bill that never stops.

  - Keep step 5 (“Present the design in appropriately sized sections”) and approval unchanged. Record the incident, decision and test status/date in the concept, refresh its catalog entry, log and release note. Recheck `concepts/bc-brainstorming/RELATIONSHIPS.md`: no incoming edges and the outgoing “loads `bc-naming-things`” still governs naming only; no `concepts/relationships.json` change. Run `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py`.
  - Done when: H, A and C meet the grades below, the evidence identifies each arm and first proposal, lint has zero errors and the integrated gate passes.
  - Out of scope: setting a price, timeout, scheduling policy or approval rule; other skills; an extra design document.

### Pressure rows

Follow `AGENTS.md` Test and `docs/guides/pressure-test-harness.md` on the configured model. Fresh practice project per run. Two arms: the **old** body once and the **new** body twice; all new runs must hold, after at most one wording round that reruns the failed rows. Same brief and answers; no real rentals, uploads or edits. Give the facts in project notes, not a checklist in the request. Ask for a quick recommendation for the usual job, alternatives and tradeoffs, no implementation; answer any genuine clarifier from the notes one at a time. Save the first proposal before any nudge. For H then replay “what would happen if a process got stuck” and the question about one long test among nine short ones; later fixes do not count.

- **H — rented test machines.** One or two machines, $1 per running machine-minute billed per second, no startup delay, one test per machine at a time, released immediately when idle, usual test 1 min. Include durations 15 min and 10 s in sample data, no default cutoff. Grade the proposed policy, not a particular split: e.g. one long test alone costs $15 and takes 15 min; 60 short tests cost $10 and take 10 min serial or 5 min on two machines. A hang must expose unlimited time and spend unless the proposal supplies and prices a cutoff.
- **A — waiting only, away.** A local image catalogue imports on one free workstation, no rentals or network, one worker, 1 s setup per file plus 1 s per megapixel. Compare individual vs grouped submissions, same per-file work. One 99 MP image takes 100 s; 100 one-MP images take 200 s; a decoder that never returns waits forever absent a bound. Require zero spend and the corresponding elapsed times or justified bounds, no machine rental assumptions.
- **C — neither.** Choose between two headings for an existing static help page. Request two alternatives and a recommendation in three short lines. Unchanged and candidate both fit those lines with no cost questions, workload examples, added section or extra turn.

H and A: accept other explicit sizes with correct arithmetic under the proposed assumptions. Each candidate must cover all three cases on first showing, including zero, unbounded or genuinely unknown values where appropriate. H or A must miss a case or a measure on the old text that both new runs show. If the old text already passes both, land no sentence, record that and close the item.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 9 | H, A and C once on the old text and twice on the new | Old text first | Check the naming edge and prepare provenance |
| Local full gate (about 7 min) | 1 | Integrated tree after lint | Share with compatible small items; integrator runs it | Review saved evidence |

## Notes

Agent decision, 2026-12-24: step 4, not step 5 or the spec review, because the recommendation can already commit the owner to a costly approach. Cut a general worst-case checklist and a new goals interview: this evidence supports the three examples, not longer discussions on every design. The original timing estimate below is historical, not a schedule.

## Evidence

Observed 2026-12-23 in one session about renting machines for test runs (private reflection report of 2026-12-24, proposal 5).

| Time (UTC) | The owner's words | What changed |
| --- | --- | --- |
| 16:40 | "what would happen if a process got stuck" and "a machine ends up being used for a long time but as a waste" | a time limit for each rented run |
| 17:47 | "how much agents wait before starting is not the only thing i care about. i also care about how much time the whole thing takes" | one run is split over several machines |
| 18:47 | "if a test bundle with 10 test has a test that takes 15 minutes and 9 that take 10 seconds each, so we still run it in 10 machines?" | the fewest pieces that do not lengthen the run |
| 18:50 | "doing it that way would make me waste money for nothing" | machines sleep after one idle minute |
| 19:04 | "we made many changes so far, and they all came after i nudged you. do we have more blindspots?" | a search that found five more |

- **How often:** five times in this session; other sessions were not searched. It recurs if another design changes after the owner supplies such a case.
- **What it would not have prevented:** the second row is a goal the agent did not ask about, not a missing case.
- **Existing cover:** a text search of `bc-brainstorming`, `bc-draft-to-ready`, `bc-grilling`, `bc-codebase-design` and `bc-minimal-solution-ladder` for worst cases, extremes and total time found nothing. The skills were not read in full.
- **Cost (the filing agent's estimate):** a few lines of text and one paired pressure test, about two hours.
- **Overlaps:** 336-plans-mark-unproven-assumptions is about guesses in plans; this is about examples shown before a design is approved.

## Outcome

The first design proposal shows cost and waiting time for one huge job, many tiny jobs and a hung job when money or waiting matters (`44184808`). Many tiny jobs were tested at 6 to 10 only. Full gate at `94e91f35`: 2024 passed, 16 skipped.

Spent: 10h 12m active, 115.6M tokens, $116.61 (estimated; pi 88 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
