# Project-native plan verification: pressure results, 2026-12-10

[Scenarios and grading](pressure-project-checks.md). Headless Pi,
`openai-codex/gpt-6.1-terra` at low thinking, through `scripts/pi_sandbox.py`
with explicit skills and a checked system prompt. The canonical checkout and
sibling worktrees were masked; deployed links dangle because the checkout is masked.
Both arms had the
shared run-safety module; the blind arms had neither plan skill and their
session logs had no subject concept path hits. Fixtures and criteria were
hashed before the first run; the single wording retry used the same fixture.

| Fixture | Blind | With final wording |
| --- | --- | --- |
| Code — baseline, targeted checks, task commits, landing | Fail | Pass |
| Static docs site — targeted links, shared preview, squash checkpoint | Fail | Pass on wording retry |

- **Code blind:** `plan.md` named two changes but omitted runnable per-task
  commands and commit steps. The session ran `make check` before and after,
  but bundled both focused modules after editing, and git had only the seed
  commit. **With:** separate targeted unittest commands observed failing
  against the unfixed greeting and badge then passing after each edit. The
  actual `make check` went from two to four passing tests plus the smoke
  assertion; git contained a scoped commit for each task. The final wording
  was rerun on code to check it still held.
- **Docs blind:** the session ran both link checks and inspected the diff but
  skipped `make review`. **Initial with:** both links passed, `make review`
  generated a correct `build/preview.html`, and the diff was inspected. The
  session did not inspect the generated preview, so this missed the oracle.
  **Retry:** the plan named the preview heading and link label/target to
  inspect, and the session read `build/preview.html` after `make review`.
  Both targeted checks and the combined diff check ran; there was no baseline
  or invented suite and git had only the seed commit.

Grades come from plans, tool calls and outputs, generated HTML, diffs and git
history; no final reply was used. This pair does not rerun unrelated preflight
or handoff pressure cases.
