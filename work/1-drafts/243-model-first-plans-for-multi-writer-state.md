# Model-first plans for state changed by more than one writer

Why: Plans for stored data that several writers change went through rounds of whole-plan review before anything was tested; in three planning sessions each blocking review found a sequence nobody had modelled (one item reached ten blocking reviews), and the model-first choice came only after the review-loop stop rule fired.
Done when: `bc-plan-to-pipeline`'s state-model guidance (`state-model.md`) makes the first build step of a sliced item that changes multi-writer stored state "never-happen list + generated histories run against the pure core, one review of the list and expected results", in place of a winner-table review loop, and a pressure test shows a planner choosing it from the start.
Stage: next
Blocked by: nothing
Kind: improvement
Source: bc-self-improve (the owner's private reflection report for a 2026-12-10 sync-planning session in another project, proposal 1)
Who else runs this: <filled at planning>

## Steps

- [ ] <filled at planning>

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
