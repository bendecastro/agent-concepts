# Schedule for slow steps

For a written plan or run manifest, default to one block for the whole plan or run before starting work, including any baseline run or first launch. This makes batching and waits visible before committing time. If there are no slow steps, use just `## Schedule: no slow steps`. Otherwise, use the heading and columns below. Update the Schedule when new facts change the plan: record what changed and why, and revise the affected counts, batches or waits rather than following a stale plan.

Counts and formats here are defaults: depart from them when you can name the concrete cost of following them, and record your reason without skipping required checks or permissions.

```markdown
## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
```

- List only slow steps that apply to this run. In the **Slow step** cell, give the duration from `## Step costs` in the project's `.bc-agent/AGENTS.md`. Write `unknown` if the table or row is missing or its time is `not measured`. Do not guess or run a benchmark to fill the table.
- Count the planned runs, including any required baseline. The count may exceed the minimum when **Why that many** names a concrete reason, such as risky shared code that later steps depend on or a batch too large to locate failures reliably. Habit or “as soon as ready” is not a reason for an extra run. Stack compatible changes that can share the slow step; name what shares it. Keep required checks, reviews and publication permissions. A Schedule is a plan, not permission to skip checks or publish.
- Start each slow step as soon as its prerequisites hold. Run cheap checks first on the same tree. Name the independent work that can happen during each wait without changing the run's inputs or depending on its result. Write `none` if there is no such work.
