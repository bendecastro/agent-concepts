# Reading check: saving waits for a running job, 2026-12-28

New sentence in [SKILL.md](../body/SKILL.md), before "Save the verdict":

> If the committed root `AGENTS.md` sets `Sequence coordination: managed-v1`, follow `saving.md` in installed `bc-setup-project` before changing the main checkout; without that page, save outside the project, never in a temp folder, and say where.

- **Moment:** saving the verdict. The prototype code comes earlier and is not covered.
- **Case read against it:** the verdict is due while another run is in `final`. The writeup goes to the waiting folder; a decision or requirement line goes to `changes.md`. Pass.
- **Not managed:** an unmarked or `standalone-v1` project does not meet the condition, which covers both the page and the fallback; nothing changes, also when this skill is installed alone. Pass.

The wording is the same in nine skills. The **Report** row of the [saving trials](../../bc-setup-project/tests/pressure-saving-results-2026-12-28.md) covers it, **Missing page** covers the fallback and **Alone in an ordinary project** the skill without setup; all three ran on other skills.

Result: pass. This is a reading check, not a model run.
