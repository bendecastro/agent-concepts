# The owner is reminded when the ideas file is due for review

Why: a review skill the owner must remember to run does not fix the forgetting; nothing shows that the ideas file has not been looked at for a long time.
Done when: a project whose ideas file has lines and was last reviewed longer ago than the threshold shows that fact where the owner looks, without any check failing.
Stage: next
Blocked by: 117-work-sync-reviews-ideas
Kind: feature
Source: owner decision in chat, 2026-12-08
Needs owner: where the reminder appears and after how many days (asked in chat 2026-12-08)

## Steps

- [ ] Plan with `bc-plan-to-pipeline` once the owner has answered. Settled so far: `work_index.py` (and its scaffold copy in `concepts/bc-setup-project/body/`, kept byte-identical) reads the ideas file's `Last reviewed:` line and line count; `--json` carries them with an overdue flag; `work/README.md` may show only fixed facts (count and date, never "N days ago"), because a text that changes daily would make `--check` report the index stale every day; a new project's ideas file is scaffolded with `Last reviewed:` set to the setup date; existing projects get a note in `MIGRATIONS.md`; tests go beside the other `test_work_index_*.py` files; the reminder is never an error.

## Outcome

