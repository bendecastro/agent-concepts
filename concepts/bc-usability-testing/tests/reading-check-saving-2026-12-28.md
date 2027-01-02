# Reading check: saving waits for a running job, 2026-12-28

New sentence in [SKILL.md](../body/SKILL.md), before "Keep the Markdown summary":

> If the committed root `AGENTS.md` sets `Sequence coordination: managed-v1`, follow `saving.md` in installed `bc-setup-project` before changing the main checkout; without that page, save outside the project, never in a temp folder, and say where.

- **Moment:** copying the report and screenshots into the project. The run folder is outside the checkout and is not affected.
- **Case read against it:** the report is due while another run is in `final`. `report.html` and its `screenshots/` go to the waiting folder under the same relative paths, so the images still load. Pass.
- **Not managed:** an unmarked or `standalone-v1` project does not meet the condition, which covers both the page and the fallback; nothing changes, also when this skill is installed alone. Pass.

The wording is the same in nine skills. The **Report** row of the [saving trials](../../bc-setup-project/tests/pressure-saving-results-2026-12-28.md) covers it, **Missing page** covers the fallback and **Alone in an ordinary project** the skill without setup; all three ran on other skills.

Result: pass. This is a reading check, not a model run.
