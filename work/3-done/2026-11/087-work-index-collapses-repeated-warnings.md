# The work index prints one line per kind of warning, not one per item

Why: `work_index.py --check` prints a warning line for every planned item with no `Planned:` line, on every run and again from the pre-commit hook. In an owner project session on 2026-11-29 that was 284 identical-looking lines over 21 tool results, about 14 per run, and the one message that mattered (an order error that failed a commit) sat under them. Agents pay for those lines in context on every commit, and the real message is easy to miss.
Done when: a `--check` run with many warnings of one kind prints one line for that kind with the count and the item names, errors stay one per line and come last so they end the output, `--verbose` prints every warning in full as today, and the script's tests cover both forms.
Stage: now
Blocked by: nothing
Kind: feature
Source: self-improve
Planned: bc-plan-to-pipeline 2026-11-29
Dependencies: none new
Ready for agent: yes

Report: the reflection report of 2026-11-29 for that session, proposal 3 (in the owner's reflection report folder; not in this repository).

## Requirements

- **Problem.** Warnings that are true for a long time (an unplanned item stays unplanned for weeks) are printed in full on every run.
- **Required behaviour** of `concepts/bc-setup-project/body/work_index.py` (and this repository's own copy under `.bc-agent/scripts/`, kept identical as today):
  - when a kind of warning applies to more than three items, print one line: the count, what is wrong, the names of the items (shortened to the item name, not the path), and the fix once; three or fewer print as today;
  - this covers every warning kind the script prints in a loop (no `Planned:` line, held-by, step records, spent, dependencies);
  - errors are unchanged in text, one per line, printed after all warnings;
  - `--verbose` prints every warning on its own line, as today;
  - the exit code and `--json` output do not change.
- **Unchanged.** What counts as a warning or an error; the README table; the merge driver.
- **Docs.** The usage text at the top of the script and the page that documents the script's options (`bc-setup-project`'s reference for it) name `--verbose`.
- **Test seam.** The script's existing tests, run through its command line on a temporary work folder: five unplanned items give one collapsed line naming all five; two give two lines; `--verbose` gives five; an error still exits non-zero and is the last line.
- **State model.** None.

## Steps

- [x] **Collapse repeated warnings and add `--verbose`.** Done when the tests above exist, fail on the current script for the collapsed form, and pass on the changed one; both copies of the script are identical; the usage text and the options reference name `--verbose`; `python3 scripts/lint.py` passes. Out of scope: changing which conditions warn, refreshing copies of the script in other projects (they take it at their next scaffold update).
  Review: approved by reviewer 2026-11-29 (two Minor test findings, fixed by the integrator)
  Gate: pass PYTEST_CMD=bc-pytest scripts/gate at 43fb657 2026-11-29

## Outcome

Done. `work_index.py --check` collapses a warning kind that applies to more than three items into one line (count, item names, fix); errors are unchanged and printed last; `--verbose` prints every warning as before; exit code and `--json` unchanged. Commits: 36a7713 (build, 16 CLI tests that failed 10/16 on the old script), c4de598 (review fixes: exact count asserts). Both script copies identical; `work-data.md` documents `--verbose`. Full gate passed at 43fb657 (790 passed).

Spent: 1h 3m active, 12M tokens, $5.94 (estimated; pi 7 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
