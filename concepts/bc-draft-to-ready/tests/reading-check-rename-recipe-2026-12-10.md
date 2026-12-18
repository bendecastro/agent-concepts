# Reading check: Plan the rename recipe (2026-12-10)

Source: owner-directed commit `7834ab10` (2026-12-09).

Rule: “When the plan renames or retires a term, plan the steps of its rename recipe, including the scan for the retired term in scripts, docs and skill text.”

Why mechanical: a rename or retirement in the plan triggers one fixed planning action, putting the named recipe into the plan. The pointer does not ask the planner to decide whether to include the recipe or to execute it during planning. This meets the one-sentence mechanical rule bar in [AGENTS.md](../../../AGENTS.md), Test operation.

Result: pass. Read [planning step 3](../body/SKILL.md#pipeline) against the commit: both renaming and retiring trigger the same planning action, and the scan explicitly covers scripts, docs and skill text. Read the [naming skill](../../bc-naming-things/body/SKILL.md#audit-or-rename) and its [recipe](../../bc-naming-things/body/rename-recipe.md): the existing-project pointer leads to step 5's retired-name scan, including strings and messages. The [relationship view](../RELATIONSHIPS.md) already names both triggers. This checks the pointer and its target, not consumer adherence or execution of a rename.
