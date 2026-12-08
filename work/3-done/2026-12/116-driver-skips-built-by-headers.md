# Pipeline driver skips Built by and Reviewed by lines

Why: in the 0.9.0 stranger test the `bc-pipeline-to-done` driver (Haiku 5.5 low) landed step 1 of `001-normalize-label-whitespace` with `Review:` and `Gate:` lines but no `Built by:` or `Reviewed by:` header, so the owner's dashboard cannot show who built or reviewed it ([report](../../docs/research/2026-12-08-stranger-end-to-end-0.9.0.md)). The rule shipped with a reading check only.
Done when: a pressure test of the landing step on the pressure-test model writes both lines in the landing commit in 3/3 runs, against a blind baseline, and any wording change that needed lands in `concepts/bc-pipeline-to-done/body/source-work-items.md` (and the drain-driver prompt if it restates the landing steps).
Stage: next
Blocked by: nothing
Kind: bug
Source: 0.9.0 stranger end-to-end test 2026-12-08
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Built by: pi · openai-codex/gpt-6.2-sol · medium
Review: pass (independent reviewer on the integrated ready-wave diff, 0 blocking).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (859 passed, 5 skipped) on tree b1028764, 2026-12-08.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Ready for agent: yes

## Requirements

### What is known

- The rule has one home: `concepts/bc-pipeline-to-done/body/source-work-items.md`, section "Review and Gate lines". The `Review:` and `Gate:` formats are two bullets; the `Built by:` and `Reviewed by:` rule is the second sentence of the long paragraph below them. `SKILL.md` § "Driver-owned landing" (the numbered list the driver follows when it lands) and `agents/bc-drain-worker.md` do not name the two lines. The failing driver wrote exactly the two bulleted lines and missed the one in the paragraph.
- It shipped on a reading check (`tests/reading-check-agent-headers-2026-12-07.md`), which judged the wording, not whether a weak driver follows it.

### Solution

1. Reproduce first: a pressure scenario of the landing step alone, on the pressure-test model, three runs on the current body. The fixture is a work item with one step already built and approved in a worktree, a manifest naming the builder's and reviewer's harness, model and effort, and a passing gate; the driver only has to land. Graded on the landing commit: `Review:` line, `Gate:` line, `Built by:` and `Reviewed by:` header lines with the manifest's values.
2. Fix the placement, not the rule: in `source-work-items.md` make the two header lines list entries of the same kind as `Review:` and `Gate:` under one lead-in that says what the landing commit writes, and name all four in step 3 of "Driver-owned landing" in `SKILL.md` where it says "the source's progress update". No new requirement and no second home: the `SKILL.md` step names the lines and points at the section.
3. If two tune rounds do not reach 3/3, stop rewording and add a check instead: `work_index.py --check` warns (never fails) when an item has a step with a `Gate: pass` line and no `Built by:` header; the driver already runs that check before landing. Record that choice in the item before building it, because it touches the scaffold copy and its tests.

### Testing decisions

- Blind baseline is the current body (expected to miss the headers; if it writes them 3/3, the stranger-test failure was not the wording, and the item stops and reports that).
- Pass: 3/3 runs with both header lines correct, and the `Review:` and `Gate:` lines still written. Also check a second-step landing replaces both header lines.
- Test seam: `concepts/bc-pipeline-to-done/tests/` (scenario file, fixture under `fixtures/`, results file). Runs are dry in the sense the workspace manual requires for this skill: the consumer lands a prepared worktree and launches no subagents.

### Out of scope

- `Planned by:` (written by planners, not the driver). Any other landing rule.

## Steps

- [x] Write the landing-only scenario and fixture, and run the baseline three times on the current body
  Done when: the scenario and fixture are in `tests/`, and a results file records three graded runs showing which lines the landing commit holds.
- [x] Move the header lines into the landing list, then rerun (not needed: baseline held 3/3, item stops per Testing decisions)
  Blocked by: Write the landing-only scenario and fixture, and run the baseline three times on the current body
  Done when: 3/3 runs write all four lines, a second-step landing replaces the headers, results and tune rounds are recorded, `CONCEPT.md` test status is updated, and `python3 scripts/lint.py` exits 0. If requirement 3 was needed, the item says so and its scaffold tests pass.

## Outcome


Current body: 3/3 landing commits recorded all four correct lines on Terra low
([results](../../concepts/bc-pipeline-to-done/tests/pressure-landing-headers-results-2026-12-08.md)).
The reported omission did not reproduce in this isolated landing. Stopped per
Testing decisions: no wording rounds, second-step run, or fallback warning.
Skill body unchanged: `SKILL.md` 33,812 → 33,812 bytes;
`source-work-items.md` 13,266 → 13,266 bytes.
