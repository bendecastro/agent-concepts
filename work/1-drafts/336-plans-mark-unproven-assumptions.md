# Plans mark unproven assumptions and settle them first

Why: the planning skills handle a question the planner knows is open, but not a guess the planner has not noticed. The guess then becomes a build step, and nobody finds out until the build. `bc-council-create-plan` already asks for an explicit step to find out (item 333); the rest of the pipeline does not.
Done when: a plan says which of the assumptions it depends on were checked and which are unproven, each unproven one is a "find out first" step that names what to check and which later steps change, and the independent plan check looks for unproven assumptions written as fact. A paired pressure test plants one such assumption and shows the new text catches it where the old text does not.
Stage: next
Blocked by: 333-council-create-plan-skill
Kind: feature
Source: the owner, 2026-12-24, while building item 333
Settled:
- The owner, 2026-12-24: close the gap across the pipeline, not only in the council skill. Planners mark each assumption the plan depends on as checked or unproven, unproven ones become "find out first" steps, and the plan review checks for them.
Open questions:
- Which skill holds the rule, so that the others point to it. For bc-draft-to-ready.
- How to keep the marking to assumptions that would change the plan, so that plans do not fill with trivial ones. For bc-draft-to-ready.
- When an unproven assumption is a step in the plan, and when it is a decision step in a map. For bc-draft-to-ready.

## Evidence

Read on 2026-12-24 at `e22d4f79`:

| Skill | What it does today |
| --- | --- |
| `bc-draft-to-ready` | Step 1 asks whether a question is still open that the session cannot settle, and makes a map or stops. It records "the choice, evidence, assumptions and date", but not which assumptions were checked. Since item 333 it also plans an investigation step that a settled plan already carries. |
| `bc-code-review` | "Independent check before plan handoff" does not mention assumptions. |
| `bc-writing-plans` | Bans placeholders and offers no step for finding out, which could push a planner to guess. |
| `bc-plan-slicing` | The slice template has no place for an unproven assumption. |
| `bc-council-challenge-plan` | Attacks wrong premises, but runs only when the owner starts it. |

This comes from reading the skills. No planning run that failed this way has been looked up yet.

## Steps

- [ ] 1. needs planning (bc-draft-to-ready)

## Outcome
