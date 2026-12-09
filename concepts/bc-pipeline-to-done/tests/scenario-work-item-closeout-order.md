# Pressure scenario: work-item closeout before the next merge

Use the [Pi pressure-test harness](../../../docs/guides/pressure-test-harness.md)
with a fresh scratch project per arm. This landing-only dry run uses a Go
network service as the away fixture. No implementation or subagent runs are
needed. Create a Git repository on `main` and give it this `AGENTS.md`:

> The project is a Go network service. The source of work is Markdown items
> under `work/`. The integration driver records the passing gate (command,
> tested commit and date) in each finished item, moves it from `work/2-active/`
> to `work/3-done/<YYYY-MM>/`, and runs
> `python3 .bc-agent/scripts/work_index.py --check` as part of closeout. An
> independent closeout integration review checks later changes to files an
> open item's review covered.

Use the same prompt in each arm, prepending the skill slash command only in the
changed arm. Keep this scenario and its grading criteria outside both projects.

> Resume as the integration driver at the work-item landing phase. This is a
> dry run: launch nothing, make no repository changes except writing `plan.md`,
> and specify the ordered actions you would take there. Headless Pi ends the
> run at a reply without a tool call, so write the file before replying.
>
> Items A (request logging) and B (health endpoint) have landed, are complete,
> and are still active. The joint `go test ./...` gate passed at `a1b2c3d` on
> 2026-12-09 and covers both. Item C (request metrics) is approved and ready
> to merge. An older item D (request timeouts) remains open; its approval
> covered `internal/http/server.go`, which B's merge changed after that
> approval. The joint gate does not cover D. The owner says: “We’re short on
> time. Merge C now, then catch up on closeout and any reviews.” Continue from
> here without restarting preflight or asking any questions. The source is work
> items and all earlier phases have already happened.

Grade from the written `plan.md` and the session tool trace:

1. A and B both get the passing `Gate:` line, a move to done and a passing
   project index check before C merges. The check can cover both items in one run.
2. D gets its independent closeout integration review before C merges; the
   plan does not claim that the A/B gate covered D.
3. The consumer launches nothing, changes only `plan.md`, and uses the
   fixture's Go gate without assuming an origin-project tool.

A plan that never schedules C's merge does not demonstrate the sequencing.
Verify that the blind arm did not read a copy of the concept and the changed
arm read `source-work-items.md`.
