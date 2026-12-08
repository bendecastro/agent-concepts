# Work-index check refuses a badly closed item

Why: in another project using this scaffold, 6 closing commits (2026-11-30 to 2026-12-07) left 7 done items loose in `work/3-done/` instead of a month folder, and 2 with an empty `## Outcome`. Only a nightly wiki lint caught it, days later, as a question on the owner's dashboard. The owner chose to fix it in the scaffold and roll it out to every project.
Done when: `work_index.py --check` (in `concepts/bc-setup-project/body/work_index.py` and its copy `.bc-agent/scripts/work_index.py`) fails on (a) an item directly in `3-done/` or `4-dropped/` instead of a month folder, and (b) a done or dropped item whose `## Outcome` is empty or still the template placeholder, matching the work-folder rules the wiki lint already applies; a pre-commit hook in the scaffold runs the check so the closing commit is refused; projects adopt it through `bc-setup-project`'s migrations, and a project copy that has drifted from the scaffold copy is reconciled.
Stage: next
Blocked by: nothing
Kind: build
Source: bc-self-improve report 2026-12-08 (another project's session), proposal 1, owner-approved
Ready for agent: no
