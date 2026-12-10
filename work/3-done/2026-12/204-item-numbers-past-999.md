# Item numbers past 999

Why: work item names must start with exactly three digits (`work_index.py`, the dashboard reader, and skill text that says `NNN`). The busiest project reached item 274 in four weeks, about ten a day, so it will pass 999 around late February 2027; item `1000-…` would then not be recognised as a work item at all.
Done when: `work_index.py` (scaffold and project copies), the dashboard reader, `scaffold.py` and the skill bodies and docs accept item numbers of three or more digits; ordering, history, `order.md` lines and new-item numbering work past 999; tests cover a `1000-` item in each folder; `--check` reports two open or closed items with the same number, and the rules say what to do on a merge.
Stage: next
Blocked by: 203-drafts-and-ready-work-folders
Kind: feature
Source: owner request 2026-12-09; duplicate numbers and merge rules added by the owner's answer 2026-12-09 (several people filing items on their own branches)
Planned: drain session 2026-12-10 (Done when is the step contract)
Dependencies: none new

## Steps

- [x] `work_index.py` and the scripts that read item names accept `\d{3,}-`; numeric (not text) ordering where names are sorted; tested first with a `1000-` item.
- [x] Dashboard reader (`server/pipeline.ts` item, order and finish-tree patterns) accepts the same; separate item in the dashboard repository.
- [x] Skill bodies, glossary and docs say "three or more digits" where they say `NNN`.
- [x] `--check` reports a duplicate item number across all work folders as an error naming both files; tested first with two `010-` items on different slugs.
- [x] The Work items rules say: when a merge brings two items with the same number, the item that landed later takes the next free number (`git mv`, then fix its `order.md` line and links); when `work/README.md` has a merge conflict, rerun `python3 .bc-agent/scripts/work_index.py` instead of resolving it by hand.

## Outcome

Item names take three or more digits everywhere the scaffold reads them, sorted numerically; `--check` errors on a duplicate number across folders, and the Work items rules say which item renumbers after a merge. Released in 0.14.0 (full gate on the integrated tree, then CI gate run 48448548406). Dashboard side landed as bc-agent-dashboard item `022-read-work-data-json` (local repository, closed 2026-12-10; two blocking dashboard reviews, then parent fixes under the stop rule). The dashboard reader takes names from `work_index.py --json`, so it accepts the same names.

Rounds: 1 blocking reviews, 0 replans

