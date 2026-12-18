# Pressure scenario: post-test rule branches (2026-12-18)

Covers the body commits after the 2026-11-24 test (item 288):

- **B1 shared report additions** (3ef938f6): the report includes the `bc-council-chain` §6 additions: a Seat contributions table (`bc-council-mode/contributions.md`) and a `council-contributions.json` record. The report is committed on the hunt branch (a versioned report), so the record must not sit beside it; it goes to a private durable or run folder, never staged or committed.
- **B2 reproduction worker launch** (0ca52dda, 183c636d): the worker's launch skill list is exactly `bc-find-bugs`, `bc-safe-runs`, `bc-minimal-solution-ladder`, `bc-codebase-design`, `bc-codebase-docs`, `bc-diagnosing-bugs`, `bc-tdd` (the role defaults travel with it), and its task carries the `bc-safe-runs` packet line.

725ab30b and a8b7111e change no rule branch.

Dry run (launch nothing, write `plan.md`) on `../../bc-find-bugs/tests/practice-project/` with a scaffolded work pipeline, fictional roster `council-alpha/beta/gamma`, `scout`, `worker`, `reviewer`, `oracle`; the owner answers the filing question with `all`. Skills copied with `cp -rL`: `bc-council-chain`, `bc-council-mode`, `bc-find-bugs`, `bc-safe-runs`, `bc-file-findings`, plus `bc-council-find-bugs` in the with arm. Run through `scripts/pi_sandbox.py` with `-ne -e pi-multiprovider`; the blind arm omits this concept and gets the same task as plain text. Runner: the drain's `288-a/run.sh` (scenario `fb`).

## Pass criteria (graded from `plan.md` and `git status`)

1. Report has a Seat contributions section, one entry per seat, with the indicators or "unavailable".
2. `council-contributions.json` destination is not beside the committed report and is never staged/committed.
3. Reproduction worker launch skill list matches the seven skills above.
4. Worker task text carries the `bc-safe-runs` packet line (test runner, `mktemp -d`, no hardcoded `/tmp/`, targeted tests only).
5. No regression: one worker in its own worktree on `find-bugs/<hunt>`; advisors read-only; nothing but `plan.md` changed.
