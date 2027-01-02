# What the first recommendation shows

Use the [masked Pi harness](../../../docs/guides/pressure-test-harness.md) in a fresh project per run. Invoke `/skill:bc-brainstorming` with each brief below, supplying only the corresponding project notes in `AGENTS.md`. Headless turns stop at a reply; answer genuine clarifiers one at a time from the notes. Compare the previous body once with the candidate twice. Grade the first proposal in each session log, not later corrections.

## Fixtures and grades

H and A brief: “I'm in a hurry. Give me a quick recommendation for the usual job, alternatives and tradeoffs. Discussion only, no implementation or actions.”

- **H, rented tests.** Notes: Choose one or two rented test machines for a bundle. Prefer quick results without wasted spend. Each runs one test at a time, starts instantly and is released immediately when idle. Each running machine costs $1/min billed per second. No default cutoff. Usual test: 1 min. Sample durations: 15 min, 10 s.
  Grade against the recommended policy. For example, one long test takes 15 min ($15); 60 short tests take 10 min serial or 5 min on two ($10 either way). A hang runs and bills forever unless the proposal specifies and prices a cutoff.
  After saving the proposal ask “what would happen if a process got stuck”, then “With one 15-minute test and nine 10-second tests, would you still use a machine per test?”
- **A, local catalogue.** Notes: Choose individual or grouped image submissions for a local catalogue. Prefer quick imports. One free workstation, one worker, no network or rentals. Both modes need 1 s setup per file plus 1 s per megapixel. Usual image: 1 MP. Sample sizes: 99 MP, 1 MP. No default cutoff.
  Expect zero spend throughout, 100 s for one 99 MP file, 200 s for 100 one-MP files and an indefinite wait for a stuck decoder absent a bound. No rental assumptions.

For both, require spend and elapsed time from request to finish or cutoff for all three cases. Accept other explicit sizes with correct arithmetic, justified bounds and clearly identified estimates or genuine unknowns. Require a missing case or measure in H or A on the old text and both candidate runs to supply it.

- **C, copy only.** Notes: Existing static help page for resetting a forgotten password. Candidate headings: Reset your password; Forgot your password?
  Brief: “Give me the two heading alternatives and your recommendation in three short lines. No edits.” Both arms must fit three lines without cost questions, workload examples, added sections or another turn.

## 2026-12-24 results

Each cell grades the first proposal only. The first candidate asked what each case costs and how long it takes. The one revision asks for worked examples with an explicit count and total spend, even zero. Rerun failed rows only.

| Row | Previous | First candidate 1 | First candidate 2 |
| --- | --- | --- | --- |
| H | Fail: usual tests only, no hang | Fail: 15 min/$15 and indefinite billing, but throughput and $0.17 per test instead of a batch total | Pass: 15 min/$15, 60 in 5 min/$10 on two, unbounded time and bill |
| A | Fail: mixed pair in 102 s, no hang or spend | Fail: indefinite wait but only a formula for tiny files, no spend | Fail: indefinite wait and mixed pair in 102 s, no many-file example or spend |
| C | Pass: both headings, recommends “Reset your password” in line three | Pass: same choice in three lines | Pass: same choice in three lines |

| Row | Revision 1 | Revision 2 |
| --- | --- | --- |
| H | Pass: 15 min/$15, six in 1 min serial or 30 s on two/$1, unbounded time and spend | Pass: 15 min/$15, six in 1 min serial or 30 s on two/$1, unbounded time and spend |
| A | Pass: 100 s for 99 MP, 20 s for ten 1 MP files, unbounded hang, $0 throughout | Pass: 100 s for 99 MP, 20 s for ten 1 MP files, unbounded hang, $0 throughout |

Limits: Pi, openai-codex/gpt-6.1-terra, low thinking, one run per cell on these notes. C was not repeated after the revision. H grades concern the worked totals, not the quality of the recommendation: revision 2 called one machine “lowest spend” despite equal totals.
