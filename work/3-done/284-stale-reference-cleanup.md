# Clear stale references left by retired tools and moved rules

Why: Four ideas-file lines record small leftovers from earlier work: three from retiring `bc-qmd` (item 266, one of them in) and one more in `concepts/bc-pipeline-to-done/tests/run-pressure.py`. Each is a few lines. One item keeps them from lingering.
Done when: none of the four leftovers remains, `python3 scripts/lint.py` reports 0 ERROR, and the four lines are gone from `work/0-ideas.md` (removed at filing).
Stage: next
Rounds: 0 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: docs
Source: work/0-ideas.md (owner's planning triage 2026-12-16)
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
State model: none, wording and test-expectation edits
Weight: four stale references that mislead readers → direct edits, no rule
Plan review: none: mechanical, low-risk, reversible wording and test-expectation edits; the drain's diff review catches the same errors

## Requirements

1. `concepts/bc-pipeline-to-done/tests/run-pressure.py` (around line 726) reads the resume rules from `body/resume.md`, not `body/SKILL.md` (drift since item 122).
2. The same file's qmd scenario expectation (`qmd_collection_queried`) is removed or reworded now that `bc-qmd` is retired.
3. `concepts/bc-handoff/CONCEPT.md` no longer calls handoffs qmd-searchable as current behaviour; it keeps the history as history.
4. `concepts/bc-wiki-maintain/tests/run_retrieval_benchmark*.py` no longer prescribe the retired search tool: update the wording, or retire the scripts with a pointer to their evidence if they no longer run.

## Steps

- [x] Clear the four leftovers. Blocked by: nothing. Stories: 1–4.
  Done when `rg -n "qmd" concepts/bc-pipeline-to-done/tests/run-pressure.py concepts/bc-handoff/CONCEPT.md concepts/bc-wiki-maintain/tests` shows only historical mentions; `python3 -m py_compile` passes for each edited script; `run-pressure.py`'s own self-check (if it has one; search for `--self-test` or `__main__`) still runs without launching a model; lint reports 0 ERROR; `.bc-agent/log.md` has one entry.
  Out of scope: running pressure scenarios, changing what the scenarios grade beyond the qmd expectation, other qmd mentions in `docs/research/` (immutable evidence).
  Review: approved by bc-drain-reviewer (combined, round 1) 2026-12-18

## Schedule: no slow steps

## Outcome

Done 2026-12-18. Stale resume-rule strings and qmd references fixed; the pre-existing run-pressure.py source_selection failure is filed in work/0-ideas.md.
