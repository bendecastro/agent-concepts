# Reading check: picked proposals are filed as drafts, not planned

Date: 2026-12-21. Method: read `concepts/bc-self-improve/body/SKILL.md` § Decisions record after the change, with `concepts/bc-file-findings/body/SKILL.md` beside it, as an agent that has just received the owner's picks.

| Change | What the reader does | Why no pressure test |
|---|---|---|
| "File it as a draft and stop there: tell `bc-file-findings` that the owner reviews the drafts before planning, and do not plan, promote or start the item in this session." | Files the draft, places and checks the index, commits, and stops. `bc-file-findings` already has that branch: "If the user explicitly asks to review the drafts before planning, stop after committing the durable drafts with a named next action." | One fixed action at a named moment (after filing), with nothing to weigh. |
| The former "then plan it with `bc-draft-to-ready`" at the end of the no-table branch is removed. | Nothing in the section now sends a picked proposal to planning. | Removal of a step; no branch added. |
| The evidence list for each draft. | Writes the six kinds of evidence into the draft. The list says what the draft holds; it does not change when or whether the agent acts. | A content list at the same moment; no gate. |

Result: pass. The two instructions agree: the reflection skill asks for the stop, and the filing skill provides it.

Not shown: that a model follows the stop when the owner's message says "file them" without more; the first real reflection after this change is the live check.
