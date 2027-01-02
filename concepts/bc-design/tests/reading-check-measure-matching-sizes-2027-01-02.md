# Reading check: matching sizes are measured — 2027-01-02

Work item `396-three-small-rules-from-the-private-setup`. One sentence added to item 4 of the
[screenshot checklist](../body/SKILL.md#screenshot-checklist):

> When two sizes should match, measure both in pixels (cells in a terminal text capture) on the full-resolution capture before saying they match.

Moment: before saying that two sizes match. Action: measure both on the capture. Nothing to weigh,
so a reading check is enough under root `AGENTS.md` § Test. No model ran.

| Case | What the sentence says | Result |
| --- | --- | --- |
| D1: the checklist read inside the skill | "measure both … before saying they match": a match may not be claimed after measuring one, or none | pass |
| D2: the checklist copied alone into a worker's task, as the skill's delegation paragraph asks | The sentence holds the trigger, the action, the units and where to measure. It has no link; the link later in item 4 concerns grouping | pass |
| D3: two heights that should match measure 20 and 21, in pixels or in cells | The measurements differ, so "they match" would be false. No tolerance is offered | pass |
| D4: the same two heights measure 20 and 20, in pixels or in cells | Both are measured and equal, so the match can be reported | pass |
| D5: no capture, or only values from the source code | Nothing was measured "on the full-resolution capture", so no match can be claimed. The skill already says to "report the work **visually unverified**" | pass |

Compare the same rendered dimension of both elements (height with height). `surfaces.md` already
accepts a "screenshot or text capture" for a terminal, which is where cells apply.

Limits: a reading of the text. Whether an agent measures without being reminded was not tested.
