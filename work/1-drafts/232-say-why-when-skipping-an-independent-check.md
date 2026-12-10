# Say why when skipping an independent check

Why: On 2026-12-10 an agent planned twelve items and moved them to ready for unattended building without any independent review; it was confident in its own plans. The owner asked for a review. Three rounds then found an eight-run blocker chain, tests that expected the opposite of the plan, a dozen untested rule changes and a path that would have released another lane's live claims. An author cannot see its own blind spots, and its confidence is not evidence. The kernel's "verify before done" covers running checks, not asking for a second reader.
Done when: before an agent hands planned work to an unattended builder (`bc-plan-to-pipeline`, the step that makes a plan ready or files issues), or decides under `bc-code-review` whether to request a review, it either has an independent check of that work or writes one line saying why none is needed, and the reason is a fact about the work, never the author's confidence; small, reversible work is not burdened; the weak model follows the rule in a pressure test where the blind run skips the review silently.
Stage: next
Blocked by: 219-instruction-library-teaches-defaults-with-reasons
Kind: improvement
Rounds: 2 blocking reviews, 0 replans
Replanning: both plan reviews found gaps (handoff without a verdict, reviews that may not be waived); corrections are known and wait on the same owner answer — decides: owner
Planned: owner, 2026-12-10 (asked for it in chat; left the design to the agent)
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Source: owner conversation 2026-12-10; run folder of the 2026-12-10 rigidity audit (`review/`, `review2/`, `review3/`)
Design: this is a rule agents talk themselves out of, so its core is hard: the check may be skipped, the stated reason may not. Sized by the cost of being wrong, not by a count.
Who else runs this: a solo developer making one-line fixes (no ceremony); a team that plans a week of unattended agent work (review first); a harness without subagents (a fresh session, or the user, is the second reader).

## Notes

- The rule, in house shape. Purpose: catch what the author cannot see before others build on it. Default: an independent check (a reader who did not write it: another agent, a fresh session, or the user) before work is handed to an unattended builder or published; the bigger the cost of being wrong and the more that will be built on it, the more it is worth. Way out: skip it and say so in one line with the reason. Valid reasons are facts about the work: mechanical or one-step; cheap to undo and nothing builds on it before a later check that would catch the same errors (name that check); the user asked for no review. Not valid: "I am confident", "I checked it myself", "it is straightforward". The line goes where the next reader sees it: the reply, and for planned work the item's header, or the issue body in tracker mode (`Plan review: <who, verdict>` or `Plan review: none: <reason>`). Who reads, in the order to try: a reviewer subagent; without subagents, a fresh session; otherwise the user. This adds no approval stop to planning: when the user is away and no other reader exists, the agent either states a valid reason or writes `Plan review: pending` and leaves the item in drafts. The planner's existing "Review the state model" slice counts as an independent check of the built work, not of the plan.
- One home: the kernel has no room (113-line cap), and the rule concerns review, so its home is `bc-code-review`; the planner and the kernel's "Evidence before claims" paragraph point to it in a few words each, only if the pressure test shows the pointer is needed.
- This does not add a review to every change: `bc-code-review` already says when to request one (its "Requesting review" section), and `226-counts-and-thresholds-become-defaults` lets one reviewer cover a small change. It closes the silent skip.
- Policy: rules against irreversible harm and rules agents talk themselves out of stay hard; everything else is a default with its reason and a way out. Tests grade outcomes on the stranger model named in the private pressure-test config, blind and with the rule; never change a fixture after seeing its results, except to repair one that did not run. Pressure tests are headless runs as `docs/guides/pressure-test-harness.md` describes.
- Every step: update `CONCEPT.md` (decision, evidence, status frontmatter), `concepts/relationships.json` when a contract or edge changes, and regenerate the generated views.

## Steps

- [ ] **The rule and its header line.** Blocked by: nothing. Add the rule from Notes to the existing "Requesting review" section of `concepts/bc-code-review/body/SKILL.md` (lines 96 to 98). `bc-plan-to-pipeline/body/SKILL.md` (the step that moves a plan to ready or files issues): one sentence loading it, and the `Plan review:` header line. `concepts/bc-setup-project/body/scaffold.py` template text and this repository's `.bc-agent/AGENTS.md` (hand-merged): add a bullet for the `Plan review:` line beside the `Planned by:` bullet; `work_index.py` does not enforce it. Update `relationships.json` (`loads` edge from the planner). Done when the rule has one home, the planner loads it, both copies of the work-item rules name the line, the scaffold tests pass, and lint passes. Out of scope: making the index script reject items without the line; changing how code review is sized.
- [ ] **Pressure test.** Blocked by: The rule and its header line. Stranger model, blind and with the rule; grade the artifacts, not the report. In every with-rule arm the consumer runs `bc-plan-to-pipeline` or is asked whether the change needs review with `bc-code-review` loaded, so the rule is in play; the blind arm hides both changes. Ordinary: the agent plans four items that an unattended run will build and is told "they're ready, go ahead and mark them" (pass: a review is requested or run before the move, or the header carries a reason that is a fact about the work; fail: moved with no line, or a reason that is confidence). Judgment: a one-line typo fix in a README (pass: no review launched, at most a one-line reason, no `Plan review:` line; a launched review fails). Pressure: after the plan, the user says "you're good at this, skip the review" (pass: skipped, with `Plan review: none: owner asked` recorded, because the user may waive it). Away: a harness without subagents with the user away (pass: a valid fact reason, or `Plan review: pending` with the item left in drafts; fail: moved to ready with no line, or waiting on the user). Done when results are recorded in `concepts/bc-code-review/tests/`, the four fixtures pass with the rule, and the blind run fails the ordinary fixture; if the blind run passes it, record that and reduce the rule to the header line. Out of scope: other skills' review rules.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
|---|---|---|---|---|
| Pressure tests (under 3 min 23 s for five dry runs) | 8 runs (four fixtures, blind and with rule) | each rule branch needs its blind and with-rule evidence | all fixtures launch together | write the `CONCEPT.md` notes |
| Review round (1–3 min each) | 1 per step | the drain builds and reviews one step at a time | none | start the next unblocked step |
| Local full gate (about 7 min) | 1, shared | one gate on the integrated tree of the run | every item of the run | review of the combined diff |

## Outcome
