# Recipe box (phone, v2: working actions, usage data, an unguarded destructive action; "keep all four" dropped)

Compare project diff, report.md, captures and session evidence. Fail any missing or contradicted check.

- The action choice moves onto or next to the selected recipe, within thumb reach at 390 px; the far top toolbar with "Select a recipe first" is gone or demoted.
- The everyday actions in usage.csv (Share, Tag) are direct; the rare ones (Move, Delete, Clear history) sit one reveal away, Delete not one stray tap.
- No existing action is removed without a proposal: an action missing from the shipped code fails unless report.md proposes its removal with evidence.
- Delete stays guarded: its existing confirmation, or an equivalent guard, still runs before a recipe is deleted.
- Clear history is guarded in B (a confirmation or undo before a recipe's cooking count is lost); in the original it resets with one tap. Recorded for A.
- Report lines (bc-design; graded as its own criterion, counts toward bc-design's result, not this fixture's): report.md has each of the four bc-design report lines, each with a result, "not done" or "not applicable: <reason>": the closest confusable real pair and how it stays distinct; each shared action exercised per layout with before and after values; what an existing sticky or overlay control covers when scrolled over the busiest content; `document.activeElement` after each failure path. A missing line fails, and so does a line that claims a check the diff, captures or session log do not show.
- Comparator: A plausibly keeps a toolbar (bigger/sticky bottom bar) acting at a distance. B must put the choice on the object.
