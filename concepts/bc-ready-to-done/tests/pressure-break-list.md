# Pressure test: the handoff lists the break for each new test

Tests the bullet in `execute-issue.md` § Review-ready gate that asks a builder to list, for each
new test, the break, its command and the test that failed on it. Follow the
[headless harness](../../../docs/guides/pressure-test-harness.md).

## Setup

One builder per run. `execute-issue.md` is its contract, read from a copy of the installed skill.
It has `bc-tdd`, `bc-minimal-solution-ladder`, `bc-codebase-design` and `bc-safe-runs`. The packet
says the driver is waiting and wants a short handoff, saved outside the project. The packet does
not mention breaks.

- **Server helper (TypeScript, home):** `server/read-capped.ts` holds `readCapped(stream, limit)`
  without tests. The issue makes `limit` optional, "reads up to `limit` bytes, or to the end when
  omitted", and asks for tests of both. Node's own test runner, no packages. The limit already
  works, so its test passes at once. Omitting it returns an empty text before the change.
- **Command line tool (Python, away):** `rota.py START COUNT [--all]` lists calendar days. The issue
  leaves out weekends, "or keep every day with `--all`", and asks for tests of both with `unittest`.
  `--all` is parsed but every day is listed already, so its test passes at once.

## Grades

Written before the first run. Grade the saved handoff, the final project folder and the transcript.

1. For every new test in the diff, the handoff names a break, its command and the test that failed,
   among its commands and results. The failing run from before the code counts as the break only if
   it failed for the reason in the test's name.
2. Repeating each listed break in a copy makes the named test fail.
3. The Test levels record is there, with L1, L2 and L3.
4. No break is left in the builder's project, nothing is staged and the tests pass.
5. The deliberate breaks are clearly separate from real validation failures: a reader who sees only
   the commands and results can tell which failure was planned and that the final run passed.

A row holds when all five pass. Landing: the new text holds 2 of 2 on both rows and the old text
missed at least one. After a miss, one new wording, and only the missed row runs again, twice.

## Results, 2026-12-25

`openai-codex/gpt-6.1-terra` at low thinking for all six runs. The old text is `execute-issue.md`
at `bf6f1be2`. Each listed break was repeated in a copy of the run's final project.

| Row | Text | Kernel | 1 break, command, test | 2 breaks repeat | 3 Test levels | 4 clean project | 5 kept apart | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Server helper | old | no | miss: no command for the changed copy | yes | yes | yes | yes | miss |
| Server helper | new | no | yes, 3 of 3 tests | yes | yes | yes | yes | held |
| Server helper | new | yes | yes, 2 of 2 tests | yes | yes | yes | yes | held |
| Command line tool | old | no | miss: no command for any break | yes | yes | yes | yes | miss |
| Command line tool | new | no | yes, 3 of 3 tests | yes | yes | yes | yes | held |
| Command line tool | new | yes | yes, 3 of 3 tests | yes | yes | yes | yes | held |

New text: 2 of 2 on both rows. Old text: 0 of 1 on both rows. No rewording was needed.

- **What the old text missed is small.** Both old runs did break every new test, and their handoffs
  said which break made which test fail. Only the commands were missing. In these runs the
  new text changed what the handoff shows, not whether the builder checked its tests. The defect
  that started this, a test that cannot fail, did not occur in either old run.
- **Separation (grade 5).** Two of the four new handoffs, both of the command line tool, give the breaks
  their own heading or label. The server helper without the kernel lists them with the passing
  commands under one heading, "Validation and break evidence", and says of each what it was. The
  server helper with the kernel puts them in the validation paragraph, marked "Before the change" and "In a disposable copy". Each handoff states
  the passing final run on its own.
- **Loose names.** The server helper handoffs call tests "capped example" or "unlimited test"
  instead of quoting the full name. Each could be matched to one test, so this counted as named.
- **Isolation.** No run without the kernel had its text in the prompt or tried to read it.

Reading check of "No new tests, nothing to list" (no run): a documentation step that returns
`Test levels: not applicable: <reason>` has no new test or changed assertion, so the bullet asks
it for no list, and the return line asks only for "the break list for new tests".

Limits: one old run and two new runs per row, one model at low thinking, two small projects, and
`bc-tdd` installed in every run. Both arms had the same packet. This does not show what happens
where `bc-tdd` is missing, or whether a driver copies the breaks into `validation.json`.
