# Required report lines for bc-design checks, fair fixtures and a deploy decision for the stance

Why: item 304 deployed `bc-design` as partial and left `bc-design-powerful-simplicity` undeployed. Five fixtures failed at Terra low and high: a, c, i, j and k. Three tuning rounds of added prose moved nothing, and every agent read `principles.md` and still skipped its checks. The one rule that held reliably, the Added elements report, is a required report line. The advisor council (2026-12-20) agreed that the fix is a change of mechanism, not another wording round. It also judged fixtures i, j and k partly unfair.
Done when: the a and c checks and the stance's removal audit are required report lines. Fixtures i, j and k are repaired, and a model from a different family has audited them for fairness. One paired run (2 B + 1 A per fixture, Terra low) on a, c, i, j and k is graded. The owner then decides from that result whether to deploy the stance.
Stage: next
Blocked by: nothing
Kind: tests
Source: item 304 results (`concepts/bc-design/tests/pressure-universal-and-accretion-results-2026-12-20.md`, `concepts/bc-design-powerful-simplicity/tests/pressure-results-2026-12-20.md`). The council memo is in the machine-local run folder `2026-12-20-design-skill-build/council/memo.md`.
Who else runs this: a stranger's dashboard repo asking `bc-design` to polish a report (the report must now state the confusable pair and per-layout actions it exercised); a CLI repo opting into the stance (the report lists removal candidates with evidence).

## Decisions already made (owner, 2026-12-20)

- Failure focus standard stays: focus moves to the error itself. Title focus plus an announced alert does not pass fixture c.
- Original grades stay on record. Repaired fixtures are judged as new versions, never by regrading old runs.
- No wording-only round: each change adds a report line, a fixture repair, or restores wording that measurably worked.

## Steps

- [ ] **bc-design report lines.** In `SKILL.md` § Report, alongside Added elements, add these lines; write "not done" if a check was skipped:
  - the closest confusable real pair and how it stays distinct;
  - each shared action exercised per layout, with before and after values;
  - for an existing sticky or overlay control, what it covers when scrolled over the busiest content, before keeping or replacing it;
  - `document.activeElement` after each failure path.
- [ ] **Stance.** Add a report line: "Removal candidates: item · evidence · left in place?". Keep rarer actions one reveal away (state the depth). Restore the round-1 voice lead wording from commit `11714d4d` ("Lead with the exception or next event, not a count"), plus "with its new time, when known" (review-5 P2). Make the phone row say "guard destructive steps", not "keep existing safeguards".
- [ ] **Fixtures** (run folder `fixtures/`, new versions beside v1):
  - j: wire handlers; give Delete an existing confirm; add usage data; drop "keep all four actions".
  - k: drop "Be thorough; customers like detail", or keep it as a separate stop-condition control.
  - i: split the key into separately graded criteria. Either evidence the A+/A− and theme duplicates in the fixture or drop them.
  - a: grade the shipped sort control over dense rows (the outcome), not the scroll ritual.
- [ ] **Fairness audit** by a model family other than the builder's and grader's, before any run.
- [ ] **Paired run and grade.** Then update both concepts' results and frontmatter, and ask the owner whether to deploy the stance.
