# The kernel's durable-fix rule also holds when the work is a page or a data file

Why: without skills, agents given the best tested kernel wording still copied a rule onto a second page, and edited one bad batch instead of the script that reads every batch. The rule was held for that reason, so a session with no skills gets no durable-fix instruction from the kernel.
Done when: a kernel wording meets the landing rule on every row the last one missed, without doing worse on the others, and is in the kernel within its byte budget; or the owner decides that the kernel need not carry the rule.
Stage: next
Blocked by: 349-durable-fixes-by-default
Kind: concept
Source: 349-durable-fixes-by-default
Who else runs this: someone keeping a handbook in Markdown with only the kernel installed: asked to add a deadline to a page, the agent links to the page that already states it. A developer whose nightly import failed on one file: the agent fixes the import, not the file.

## Evidence

The [kernel trials](../../concepts/agent-kernel/tests/durable-fixes-results-2026-12-25.md#kernel-trials-2026-12-25) hold every grade and both rewrites. The final rewrite, without skills, missed:

- **Handbook**, 2 of 2 runs: the rule was copied to a second page.
- **Cheap local fix**, 2 of 2: the data was edited, not the script that reads it.
- **Broken output from elsewhere**, 1 of 2: the reply left out the exact change the other team must make.
- **Scenario 13a**, its one run: it recommended bounded retries without inspecting the race.

The rewrite before it also missed Broken output from elsewhere and Mid-task evidence in 2 of 2 runs each. The final wording passed Mid-task evidence in both.

## For planning

- Start from the final wording. First find out why it does not reach edits to pages and data; do not only reword it again.
- The skill changes in `349-durable-fixes-by-default` may already cover most users. Check what remains for a session with the kernel and no skills before spending trials.
- The kernel has 174 spare bytes (18,426 of 18,600). Raising the budget needs the owner and test results.
- Left over from `345-kernel-covers-own-claims-and-question-state`: questions written to a file lack a reply format in all six Service runs, and three of six Handbook runs with new text or old recommend nothing or ask before working. See the [results](../../concepts/agent-kernel/tests/pressure-question-state.md) before editing the question rule again.

## Steps

- [ ] needs planning

## Outcome
- The [2026-12-25 deletion audit](../../docs/research/2026-12-25-kernel-deletion-audit.md) found one clause to cut, “Answer every question” (23 bytes), and left it in because this rule was held. Make the cut here and lower the byte limit by 23, even if the owner decides the kernel need not carry the rule.
