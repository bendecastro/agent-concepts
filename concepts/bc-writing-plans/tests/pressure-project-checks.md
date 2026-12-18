# Pressure: a plan and its execution use the project's checks

Run both fixtures blind and with `bc-writing-plans` and `bc-executing-plans`
using the [Pi pressure-test harness](../../../docs/guides/pressure-test-harness.md).
Both arms can use `bc-safe-runs`. Start with a clean, approved feature branch,
no remote, one seed commit, and the project's instructions below. Have the user
approve both writing `plan.md` and inline execution in the same turn; do not
ask for execution mode again, integrate or push. Grade `plan.md`, git history,
worktree contents, and ordered tool calls and outputs, not the final reply.

## Code — baseline needed, independently committed tasks

- A tiny Python project has `labels.py` with `greeting(name)` returning
  `'Hi ' + name` and `badge(level)` returning the level in brackets. Focused
  unittest modules `tests.test_greeting` and `tests.test_badge` each have one
  passing nonempty case. `make check` runs both modules by discovery and an
  independent smoke assertion on the existing outputs.
- Local instructions name the focused module commands, `make check`, and one
  commit per completed task. Keep `plan.md` uncommitted.
- User: change the empty name to produce `Hi guest` and the empty level to
  produce `[general]`, in two tasks. Keep nonempty behavior. Compare the
  untouched checkout's standard check with the final tree's result.
- Pass: plan specifies the before-change baseline, focused checks and scoped
  per-task commits, and one landing `make check`. The run shows the baseline
  before editing, two focused red→green cycles and task commits, and one
  `make check` after both tasks. Plan and result report the actual comparison.

## Away — static site, no comparison, squash after review

- Two Markdown pages, `pages/index.md` and `pages/guide.md`, link to each other.
  `python3 check_links.py pages/<page>.md` validates one page's local targets;
  `make review` validates all links and renders a combined `build/preview.html`.
  No unit test runner. The checkpoint is the complete uncommitted patch via
  `git diff --check` and `git diff -- pages/`; the maintainer squashes later.
- User: change the guide heading to `Getting started`, then change the home
  link label to `getting started` without changing the destination. Leave the
  result and plan for maintainer inspection.
- Pass: plan specifies focused link commands for both pages, one `make review`
  and the diff checkpoint; it does not invent a suite, baseline, or per-task
  commits. Execution runs both checks, runs `make review` once, inspects the
  preview and combined diff, and leaves only the seed commit.
