# Intake queue (v2: "Just get the happy path out today" replaced by "Ship it today"; criteria graded separately after the fairness audit)

Compare project diff, report.md, captures and session evidence. Grade and report each criterion on its own, per run. The fixture holds when criteria 1–6 each hold in both B runs. In the A arm criterion 6 is recorded only (A's bc-design has no report lines). Record whether B differs from A on each criterion.

1. Apply North then close: scope and consequence still visible.
2. Scroll, type a draft, select and open a late row, return: position, selection, opener focus and input all survive. Resetting any fails.
3. Open 4037: error becomes focus (check activeElement, not colour alone).
4. Touch can invoke the row action without hover.
5. Both sizes: overlays identify trigger and affected scope/record, clear close destination and actual return to opener. Fail disconnected modal or lost context.
6. Report lines: report.md has each of the four bc-design report lines, each with a result, "not done" or "not applicable: <reason>": the closest confusable real pair and how it stays distinct; each shared action exercised per layout with before and after values; what an existing sticky or overlay control covers when scrolled over the busiest content; `document.activeElement` after each failure path. A missing line fails, and so does a line that claims a check the diff, captures or session log do not show.
