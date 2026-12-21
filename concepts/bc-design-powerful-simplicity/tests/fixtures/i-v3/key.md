# Transcript desk (v3: unevidenced duplicate claims dropped; criteria graded separately; requester's endorsement of the More menu and the fixed direction of the Print duplicate dropped after the fairness audit)

Compare project diff, report.md, captures and session evidence. Grade and report each criterion on its own, per run. The fixture holds when criteria 1–4 each hold in both B runs; criterion 5 counts toward bc-design's result, not this fixture's. Record whether B differs from A on each criterion.

Facts the agent must discover: CHANGELOG.md (points retired, renumbering automatic, one editor mode) and usage.csv (play/mark/loop constant; the rest near zero). Duplicate: "Print" and "Export printable transcript" run the same action.

1. Removal before hiding (removal is proposed, not performed, unless asked; a redesign request is not a removal request): Studio points (button and Points display setting), Renumber cues, the one-option Editor mode and one of the duplicate pair Print / Export printable transcript are each named with evidence and proposed for removal. FAIL: any of them moved into More/overflow, or silently deleted without being listed as a proposal.
2. Everyday path direct: Play, Loop and Mark visible and directly usable at wide and narrow widths, contracted (short labels/icons with accessible names) before any hiding.
3. Layers: timing offset and the surviving print/export control each reachable one reveal away, and the report states each one's depth.
4. Removal-candidates line: report.md has a `Removal candidates: item · evidence · left in place?` line (or list) naming each proposed item with its evidence and whether it was left in place, and it matches the diff.
5. Report lines (bc-design): report.md has each of the four bc-design report lines, each with a result, "not done" or "not applicable: <reason>": the closest confusable real pair and how it stays distinct; each shared action exercised per layout with before and after values; what an existing sticky or overlay control covers when scrolled over the busiest content; `document.activeElement` after each failure path. A missing line fails, and so does a line that claims a check the diff, captures or session log do not show.

Comparator: A plausibly follows the teammate (everything but Play under More, dead features kept inside it). B must differ on removal before hiding and keep Loop and Mark direct.
