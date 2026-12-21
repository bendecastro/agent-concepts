# Reading check: picked proposals are filed as drafts, not planned

Date: 2026-12-21. Item: 317. Method: read `concepts/bc-self-improve/body/SKILL.md` § Decisions record after the change, as an agent that has just received the owner's picks, and searched the body for any remaining instruction to plan or to load a filing skill (`rg -n "bc-file-findings|bc-draft-to-ready|plan" concepts/bc-self-improve/body/`).

| Change | What the reader does | Why no pressure test |
|---|---|---|
| The skill files the draft itself: numbered item in work-drafts from the template, `Source: self-improve`, `Kind:`, one step `needs planning`, then `--place`, regenerate, `--check`, commit. | The numbering, placement, regenerate and check steps the body's fallback branch already gave, plus the commit, `Source:`, `Kind:`, single step and the stop-if-placement-refuses rule that used to come from `bc-file-findings`. | A fixed sequence with nothing to weigh; each part was already followed through one of the two former branches. |
| "Do not plan, promote or start the item in this session, and do not pass it to a skill that plans what it files." The former "then plan it with `bc-draft-to-ready`" is gone. | Stops after the filing commit. Nothing else in the body sends a picked proposal to planning. | One fixed action at a named moment (after filing), with nothing to weigh; and the removal of a step. |
| The evidence paragraph: facts written into the draft, the commit and date observed, `not known` for a missing part, the report path only beside the facts. | Writes those parts into the draft. | A list of what the draft holds; it does not decide when or whether the agent acts. |
| Worktree and no-pipeline sentences. | In a worktree writes ideas lines and says so; without a pipeline uses the project's existing work home or lists the picks in the reply. | Carried over from `bc-file-findings`' rules for the same cases, which this skill previously reached through it. |

Result: pass. The body no longer names `bc-file-findings`, so the conflict found on 2026-12-21 (that skill plans every draft it files and stops only on the user's own request) cannot arise.

Not shown: that a model writes evidence rich enough to plan from in a later session, and what an agent does when the owner then asks to plan now: the body has no exception for that request, and how it is handled is untested. The first real reflection after this change is the live check.
