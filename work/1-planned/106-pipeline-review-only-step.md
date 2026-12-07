# Support review-only steps in bc-pipeline-to-done

Why: `069-plan-models-state-first` places `**Review the state model**` first in stateful items, but `bc-pipeline-to-done` currently assumes each buildable step dispatches a builder before review.
Done when: `concepts/bc-pipeline-to-done` explicitly recognizes review-only steps (such as `**Review the state model**`), dispatches a reviewer without launching a builder, records the outcome cleanly, and passes a test or dry-run pressure check.
Stage: next
Blocked by: nothing
Kind: feature
Source: 069-plan-models-state-first

## Steps

- [ ] Inspect `concepts/bc-pipeline-to-done/body/` (`SKILL.md`, `execute-issue.md`, `roles.md`) and define how a review-only step runs without dispatching a builder.
- [ ] Update the pipeline instructions and verify with a pressure test or dry-run scenario that review-only steps skip the builder and complete review cleanly.

## Outcome

Pending.
