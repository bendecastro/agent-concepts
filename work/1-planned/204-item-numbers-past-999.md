# Item numbers past 999

Why: work item names must start with exactly three digits (`work_index.py`, the dashboard reader, and skill text that says `NNN`). The busiest project reached item 274 in four weeks, about ten a day, so it will pass 999 around late February 2027; item `1000-…` would then not be recognised as a work item at all.
Done when: `work_index.py` (scaffold and project copies), the dashboard reader, `scaffold.py` and the skill bodies and docs accept item numbers of three or more digits; ordering, history, `order.md` lines and new-item numbering work past 999; tests cover a `1000-` item in each folder.
Stage: next
Blocked by: 203-drafts-and-ready-work-folders
Kind: feature
Source: owner request 2026-12-09

## Steps

- [ ] `work_index.py` and the scripts that read item names accept `\d{3,}-`; numeric (not text) ordering where names are sorted; tested first with a `1000-` item.
- [ ] Dashboard reader (`server/pipeline.ts` item, order and finish-tree patterns) accepts the same; separate item in the dashboard repository.
- [ ] Skill bodies, glossary and docs say "three or more digits" where they say `NNN`.
