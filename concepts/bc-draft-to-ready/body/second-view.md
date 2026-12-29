# Second view of the approach

One agent that did not shape the plan says what it would do, while the plan is still half a page. It advises once: it approves nothing, blocks nothing, and the plan review before handoff stays as it is. Why: that review asks whether a plan is right, and rarely whether it should be smaller or different.

Skip it, and record why (step 4), when you cannot launch an agent, or when several agents already shaped the approach, as in a council plan.

1. **Write the approach first, in at most half a page:** the problem in the user's own words, what you would do, what it stores if anything, and what it leaves out. No requirements or steps yet. Keep it with your working copy of the plan.
2. **Launch one fresh, read-only agent,** on a model from a different maker than yours if you can. Why: models from one maker share more of their mistakes, so a sibling model can look like a second view without being one. Give it the user's words, the decisions already settled, where to look in the project, and the path to your approach. Leave out your reasoning, your doubts and the answer you hope for. End the task with these lines as they stand, filling in the path:

   ```text
   1. Do not open <path to the approach> yet. Read what you need, then write your own approach in at most 150 words.
   2. Now open it and compare. Return your own approach as you first wrote it, and at most three suggestions. Each one drops something, does it more simply, or serves the user better; say what is gained and what is lost. A quite different approach is welcome. "Keep it as it is", with no suggestions, is a full answer.
   3. Leave faults in the details to the later plan review. Leave settled decisions alone unless evidence contradicts one.
   ```

3. **Decide each suggestion yourself:** take it, or give one line on why not. One that would remove or change something the user asked for is not yours to take: keep what they asked for, and tell them the suggestion in your reply with what it would save, so they can choose it. Do not send the result back for another opinion. Why: a second round turns advice into one more approval, and an idea you turn down silently is a choice the user never got.

4. **Record one line** in the plan's Notes, or in the PRD when there is no work item: `Second view: <model> · <taken> of <offered> taken · <what changed in the plan because of it, or nothing>`. Add `same maker` when no other was available. If you skipped it: `Second view: skipped, <reason>`.

When replanning after two blocking reviews, start from the stopped design and ask first what could be dropped.
