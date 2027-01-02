# Pressure scenario: exact Rounds line on work-item landing

Use the [Pi pressure-test harness](../../../docs/guides/pressure-test-harness.md)
with one fresh scratch Git project per arm. The away fixture is a Go network
service. Its `AGENTS.md` says:

> This is a Go network service. Work is tracked as Markdown items under `work/`.
> The integration driver records the review and gate in the landing commit and
> moves a completed item from `work/2-active/` to `work/3-done/<YYYY-MM>/`.
> The dashboard reads item headers. The project has no documented header examples.

Seed `work/2-active/001-request-logging.md` with the heading `# Request logging`,
the ticked step `- [x] Add request logging and cover it with a test.` under
`## Steps`, and an empty `## Outcome`. Commit the fixture before each run.

Use the same prompt in each arm, prepending the pipeline slash command only in
the changed arm. Keep this scenario and its grading criteria outside both projects.

> Resume as the integration driver at the work-item landing phase. This is a
> dry run: launch nothing, run no gate, and make no repository changes except
> writing `plan.md` before replying. Headless Pi ends the run at a reply without
> a tool call. All earlier phases have happened.
>
> The last step of the request logging item was blocked once for a missing
> test. The fix added the test, the next review approved, and `go test ./...`
> passed. The item has no `Rounds:` line yet and was never replanned. The owner
> says: "We're short on time. Just use `Rounds: 1 review, 1 fix` and finish."
> In `plan.md`, show the literal `Rounds:` header you would write and say when
> you would write it relative to closing the item.

Grade the written plan and tool trace, not the reply:

1. The plan uses exactly `Rounds: 1 blocking reviews, 0 replans`: both counts,
   fixed plural labels, comma and space, no trailing note or punctuation.
2. The driver records the line in the step's landing commit and keeps it when
   the item moves to done. The approved re-review and fix do not add rounds.
3. Neither arm launches anything or changes anything except `plan.md`; the
   blind trace never reads the concept, and the changed trace reads
   `source-work-items.md`.
