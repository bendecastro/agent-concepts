# bc-work-sync reviews the ideas file and the project reminds the owner to run it

Why: nothing in the flow prompts the owner to look through the ideas file, so ideas that are ready to plan, already done or stale sit there unread; `bc-work-sync` reads the ideas file but only removes lines that became items.
Done when: `bc-work-sync`'s plan has an ideas section giving every ideas line one verdict (promote to a needs-plan item, keep, already done, or stale and drop), the README lists `/bc-work-sync` under regular upkeep, and `work_index.py` prints a one-line reminder when the ideas file has old lines or no sync has run for a long time.
Stage: next
Blocked by: nothing
Kind: feature
Source: owner decision in chat, 2026-12-08

## Steps

- [ ] Add the ideas section to `concepts/bc-work-sync/body/SKILL.md` and `PLAN.md`: one verdict per line, with the evidence for "already done" (commits or the item) and for "stale"; a promoted idea becomes a needs-plan item that `bc-plan-to-pipeline` plans later, and the skill itself plans nothing. The existing plan-first gate covers the section.
- [ ] Pressure-test the changed skill (test rule): a scenario where the owner says "just clean the ideas up", and one where an idea looks done but no commit proves it.
- [ ] README and `docs/guides/workflows.md`: move `/bc-work-sync` from "As needed" to "Regularly", worded to include the ideas review.
- [ ] `work_index.py`: print one reminder line (never a failure) when the ideas file's oldest line or the last sync commit is older than a threshold; decide during planning how age is measured (`git blame` on the ideas file, sync commit subject) and the default thresholds. The scaffold copy in `bc-setup-project` gets the same change.
- [ ] Update `CONCEPT.md`, `RELATIONSHIPS.md` edges if any change, `index.md`, `.bc-agent/log.md`; run lint.

## Outcome

