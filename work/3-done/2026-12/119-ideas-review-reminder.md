# The owner is reminded when the ideas file is due for review

Why: a review skill the owner must remember to run does not fix the forgetting; nothing shows that the ideas file has not been looked at for a long time.
Done when: a project whose ideas file has lines and was last reviewed longer ago than the threshold shows that fact where the owner looks, without any check failing.
Stage: next
Blocked by: 117-work-sync-reviews-ideas
Kind: feature
Source: owner decision in chat, 2026-12-08
Planned: bc-plan-to-pipeline 2026-12-08
Dependencies: none new
Planned by: pi · anthropic/claude-fable-5-2
Built by: pi · openai-codex/gpt-6.2-sol · medium
Review: should-fix findings fixed (existing `.gitignore` upgrade note, singular `(1 idea)` count, unwritable-record test); fixes confirmed by a fix verifier (anthropic/claude-sonnet-5-5:medium) (independent reviewer on the integrated ready-wave diff, 0 blocking).
Gate: pass — `scripts/gate` (through the machine's offload wrapper) (859 passed, 5 skipped) on tree b1028764, 2026-12-08.
Rounds: 0 blocking reviews
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Ready for agent: yes

## Requirements

### Problem

`117-work-sync-reviews-ideas` gives the owner a review to run, but the owner still has to remember it. A reminder that fires too often gets ignored, so it must appear only when a review would find something, and not repeat.

### Solution (owner answers 2026-12-08: show it in the data output, the work index and the end-of-run report; due after 30 days; never spammy)

1. **One place decides.** `work_index.py` (and its scaffold copy in `concepts/bc-setup-project/body/`, kept byte-identical) decides whether a review is due. No skill weighs it.
2. **Due means all of:** the ideas file has at least one idea line; its `Last reviewed:` date is 30 or more days old (a missing line counts as due once there are ideas); and the file has gained at least one line since that review. With no new line the review becomes due only after 90 days. The review in 117 records the line count beside the date (`Last reviewed: 2026-12-08 (14 ideas)`) so "gained" needs no git history. The 30 and 90 are constants at the top of the script.
3. **Data output.** `--json` gains an `ideas` object: `count`, `last_reviewed`, `review_due` (true or false). The owner's dashboard can show it; that display is a follow-up outside this repository.
4. **Work index page.** `work/README.md` shows only fixed facts, for example "Ideas: 14, last reviewed 2026-12-08". Never "N days ago" or "overdue": a text that changes with the calendar would make `--check` report the page stale every day.
5. **End-of-run report, at most once a week.** New flag `--ideas-reminder`: prints one plain line ("14 ideas have not been reviewed since 2026-11-01; run /bc-work-sync") and exits 0 when a review is due and no reminder was printed in the last 7 days; otherwise prints nothing. It records the day it printed in a git-ignored file beside the work folder; a lost record costs one extra reminder. `bc-pipeline-to-done` gets one sentence in "Stop and report": run the flag after the run and, if it prints a line, put that line last in the chat report. Nothing else changes in that skill.
6. **Never an error.** No exit code, `--check` result or gate depends on the reminder.
7. **New and existing projects.** The scaffold writes `Last reviewed:` with the setup date into a new ideas file; `MIGRATIONS.md` gets a note that an existing project is first reminded once its ideas file has lines.

### Testing decisions

- Script: tests beside the other `test_work_index_*.py` files, each watched failing first: not due with no ideas; not due under 30 days; due at 30 days with a new line; not due at 30 days with no new line; due at 90 days regardless; missing `Last reviewed:` with ideas is due; `--ideas-reminder` prints once then stays silent for 7 days; the README text is identical on two different days; `--check` never fails for it; the two script copies are byte-identical.
- Skill sentence: a reading check, not a pressure test. It is one fixed action at a named moment with nothing to weigh, the bar the workspace manual sets. If the builder finds it needs more than one sentence, it needs a pressure test and the item says so before building.

### Out of scope

- The dashboard display. Reminders in any other skill or in every reply.

## Steps

- [x] Add the due rule, the `--json` fields, the README line and `--ideas-reminder` to `work_index.py` and its scaffold copy, with tests
  Done when: the tests above pass, each seen failing first; the two copies are byte-identical; `python3 .bc-agent/scripts/work_index.py --check` passes here; the temp-folder count is the same before and after the tests.
  Out of scope: any skill body.
- [x] Scaffold and migration note, then the one sentence in `bc-pipeline-to-done`
  Blocked by: Add the due rule, the `--json` fields, the README line and `--ideas-reminder` to `work_index.py` and its scaffold copy, with tests
  Done when: a freshly scaffolded project has the `Last reviewed:` line and ignores the reminder record; `MIGRATIONS.md` has the note; "Stop and report" in `concepts/bc-pipeline-to-done/body/SKILL.md` has the sentence; `CONCEPT.md` files, `index.md`, `.bc-agent/log.md` and `docs/status.md` match; `python3 scripts/lint.py` exits 0.
  Out of scope: a release.

## Outcome

If the reminder record cannot be written, the command deliberately stays silent so it cannot print the same reminder on every run.

