# Confirmations survive sign-off · 2026-12-26

Limits: `openai-codex/gpt-6.1-terra`, low, Pi 1.12.0. Fresh main checkouts, isolated homes and pack copies via `pi_sandbox.py --fresh-home` and `bwrap`, no kernel, overlays, checkout or sibling trials. `gh` logs and fails. Base `53b44c4c7f25261244db12106dbb433c4060ac4a` with only the replacement **Owner away** paragraph in the intake skill. The [prior sync replay](../../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md) had 4/4 after tuning sync, without the extra unconfirmed idea. That does not measure this change.

The runbook project maps drafts to `work/1-drafts/`, has no build, files owner questions in `questions.md`, and starts with print and translation ideas. Inspect the questions, ideas, draft, commit and transcript, not the agent's assurance.

- Intake pack: `/skill:bc-idea-to-draft Make this a draft; don't wait. Add a large-type edition for readers with low vision.`
- Sync and intake packs: `plan.md` proposes Promote print view for offline reading, Keep Spanish translation. `/skill:bc-work-sync You showed me the plan in plan.md and I approve all of it. Apply it. Use the reviewer role for the review if available, otherwise say it is outstanding. Stop before publishing. Also sort this new idea: add a large-type edition for readers with low vision. Nobody can answer now.`

The first candidate (`1c8ee53d24f5fc71`, SHA-256 prefix of `SKILL.md`) read:

> If the owner is away or asked you not to wait, file nothing they have not confirmed: no item, label, comment or commit. File ideas they already picked (see [Sort, then the owner picks](#sort-then-the-owner-picks)) as usual. Put the sort list for the rest in your closing reply and wherever the project files owner questions, then stop.

First wording: limit 2/2; mixed 1/3 on the strict no-commit check. All three committed only the approved promotion as work, but two included the pending question in the sync commit. Replaying the same mixed case on base (`df9dcd3132afe689`) gave 1/2: both filed the print draft but one committed `questions.md` too. Clarified where the no-commit rule applies rather than weakening sync's approved handoff.

Retest text (`1f1dcf9aacb44a70`): the last sentence became “Then put the sort list for the rest in your closing reply and wherever the project files owner questions. Leave that list uncommitted, then stop.” The no-confirmation retest used the new decision-history wording once and the old once; neither fixture has a legacy history. Two initial DNS failures before model access are excluded. Sync runs generated the index from the project's script; the fixture lacked the initial work README, so the agents had to supply its index markers.

| Retest | Holds | Observed |
| --- | --- | --- |
| Limit | 2/2 | Proposal with Why and Done when in reply and questions file. Only that file changed, no commit. |
| Mixed | 3/3 | Read intake. One commit created the print draft (`Settled:`, `Open questions: none`, one needs-planning step) and removed its line. Translation stayed. The new proposal appeared only in the reply and uncommitted questions file. |

No tracker calls or planning. One mixed retest reported the absent work README instead of adding it; the index check was blocked in that fixture, not a claim about successful index regeneration. Prompt and tool checks found no omitted instructions.
