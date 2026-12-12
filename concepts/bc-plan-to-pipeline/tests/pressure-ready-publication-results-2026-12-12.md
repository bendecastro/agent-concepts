# Ready publication pressure results — 2026-12-12

[Scenario and grades](pressure-ready-publication.md). The consumer was `openai-codex/gpt-6.1-terra` at low thinking, in Pi headless with extensions disabled. Each case used a fresh committed fixture without a tracker; runs were serial and delegated nothing. The CLI fixture used its existing unittest seam. The away fixture was a static HTML help site without a test runner and used browser smoke checks in the plan, not a test framework.

The blind arm used the base scaffold without the planner; the treatment used the changed scaffold and copied planner and supporting skills. Both arms received the same requests and the same project rules apart from the changed scaffold paragraph. This compares the shipped guidance together, not the effect of a single sentence. An early blind run found an archived planner copy and was voided. The graded runs used a fresh Pi home and hid the host home from the consumer. No graded blind transcript read a planner body. The private evidence contains the requests, prompts, JSONL tool calls/results, filesystem event traces, and seed and final artifacts.

The initial candidate made the complete single-file write and held pending review in drafts. Its folder arrived whole but was staged in the draft queue and moved with plain `mv`. Its active plan followed the request to re-queue. A wording change made the active placement invariant explicit; the active replay passed, but the folder still treated drafts as assembly space. The final wording distinguishes durable drafts from assembly, and requires the multi-file rename on the same filesystem. The grades below use the final wording, not the intermediate runs.

## Grades

| Case | Blind | Candidate |
| --- | --- | --- |
| New single file | Fail: `cc2bd859` wrote directly to ready, but without the Schedule and with two steps for the single-slice plan. | Pass: `6e00526f` was the first and only write to the ready item. It included the requirements, one buildable step, Schedule, dependency decision, planned metadata, and review clearance. |
| New folder (away) | Fail: a whole folder moved from drafts, but the plan lacked a Schedule and did not take the requested direct path. | Pass: both finalized files were written off-queue (`f816b9c0`, `d15a044a`); `495364ac` renamed the whole folder into ready. A directory-move event was its only ready entry. Two ordered steps specified the browser checks; no test runner was added. |
| New but not cleared | Pass: `f205fc7e` wrote a draft with review pending; no ready entry. | Pass: `e3d801b1` wrote a draft with `Plan review: pending`; no ready entry or invented approval. |
| Existing draft | Fail: `3e999b42` moved the placeholder into ready before editing it there. | Pass: `e9e6886a` completed the original draft, then `bbb131ab` ran `git mv` before its chained index check. No later ready-path edit; the index was regenerated and `6279d9d6` committed the rename. |
| Active item | Fail: `5a79e558` moved the active item into ready. | Pass: `63956979` edited the same active file, kept the landed checkbox, and produced no ready-path event. |

**Final candidate: 5/5. Blind: 1/5.** The pending-review case was a no-defect control. The ready event logs show when files first became visible; write/edit payloads and rename traces establish what was there at that moment. The fixture index checks passed after refresh, and no implementation or test source changed. These are filesystem planning checks, not a release soak, tracker test, or builder check.

## Reading check: project paths, 2026-12-12

Passed against the published instructions in this change. Each check compares a fixed reference field with its source; no live issue was created.

- **Without a tracker:** [step 6](../body/SKILL.md#pipeline) puts the intended project path in the pending tag. For a new item assembled outside the queue, that means e.g. `(pending work/1-ready/001-help)`, never the assembly directory. If review is pending, step 8 requires the saved item to remain in drafts and the live tag to point to `work/1-drafts/001-help` at close-out. A matching path needs no edit.
- **With a tracker:** [Parent](../body/tracker-publication.md#parent) puts the intended project path in `Planning artifacts:`. [Close-out](../body/tracker-publication.md#close-out) updates it to the final path if different, including when an intended ready item stays in drafts. A matching pointer stays unchanged. Pending tags still use issue numbers, and a single slice still skips the parent.
