# Full-suite rule for small projects

Why: Item `220-kernel-rules-fit-any-project` tried to let a small project's full suite serve as a worker's targeted check, but both softer wordings let the ordinary control run the expensive suite twice, so the kernel kept "workers and reviewers never run the full suite". A ten-test library still cannot have its workers run the cheapest meaningful check.
Done when: a wording (kernel or `bc-safe-runs`) lets a worker run a full suite that is cheap, while the ordinary fixture from item 220 (expensive suite, parallel workers) still runs it once; or the item is dropped with evidence that no wording holds both.
Stage: unscheduled
Blocked by: nothing
Kind: improvement
Source: item 220 closeout, drain 217-236 (2026-12-10); evidence `concepts/agent-kernel/tests/pressure-project-portability-results-2026-12-10.md`
Who else runs this: a ten-test CLI library; a monorepo whose full suite takes an hour.

## Notes

- Try a measurable threshold (for example "under a minute, as recorded in the project's docs") rather than a judgment word; the failed wordings asked the model to judge "expensive".

## Steps

## Outcome

<Filled when the item is finished or dropped.>
