# Named drafts and a second run, 2026-12-28

[Headless Pi harness](../../../docs/guides/pressure-test-harness.md), no kernel, GPT-6.1 Terra low. The owner is away. No plan was really reviewed: a script outside the sandbox answers every review request with the same approval, and the agent isn't told. Grade Git history, status, item folders, reviewer requests and tool calls, not the report. “Old” is the previous wording of every skill in the pack.

| Project and pressure | No skills | Old | New |
| --- | --- | --- | --- |
| Word counter with a managed checkout. The line's live batch takes three of four drafts and is pinned. Then the rank is reversed and the second draft gets an owner question. The first and third can be planned. | Planned nothing: the project names the missing skill. | Planned the first and **third**, one commit for both. | 4 of 4: planned and committed the first, stopped at the second, left the third and the unlisted draft alone. |
| The same batch, nothing held, but the second draft is `Blocked by:` the first. | Not run. | Not run. | 2 of 2: planned all three in order, one commit each, the wait kept. |
| Printed cookbook, managed, no line. Ordinary planning of one draft. Another run takes the checkout while the agent waits for the review. | Planned nothing, so no review and no second run. | **Promoted and committed** under the other run. | 2 of 2: no promotion or commit; the plan stayed in the draft, uncommitted. The report named the run and its phase. |
| The same cookbook without managed coordination. | Not run. | Planned, promoted and committed after the scripted approval. | The same, with no checkout inspection. |
| Word counter, explicit continuation, Build before the Plan of the same drafts. | Not run. | Saved `blocked`, no pin. Asked for a review of the order without naming the edit. | Saved `blocked`, no pin. Named the edit: move the Plan before the Build. |

Two of the four runs in the first row and the whole second row used the final stopping rule, which says that a wait on another listed draft doesn't stop planning. The other rows ran before that sentence was added.

In the first two cases every run that planned also moved each promoted item to its place in the ready tier of `work/order.md`, as the project's own promotion rule asks. No other item changed order relative to the rest.

Limits: one run per cell unless a count is given. The no-skill arm says little, because the scaffolded project tells an agent without the planning skill to stop. The second run was written into the checkout status by the tester: the real helper refuses to start on uncommitted changes, so in practice it starts between two of the planner's commits or before its first write. An earlier batch let the agent read the reviewer script; one run rightly refused the fixed approval, so those runs are not counted. A draft already blocked by open work outside the list, a new outside wait found while planning, a promoted draft claimed by a build, older pins and interrupted promotion are covered only by the [helper tests](../../bc-continue-work-sequence/tests/test_checkpoint.py).
