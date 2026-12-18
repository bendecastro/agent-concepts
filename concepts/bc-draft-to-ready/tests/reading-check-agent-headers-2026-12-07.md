# Reading check: Planned by header (2026-12-07)

Item: `111-kernel-and-skill-deletion-audit` (agent-headers part). Bar: AGENTS.md § Test, one-sentence mechanical rule, so a reading check replaces the pressure test.

Rule checked: when the planner writes `Planned:`, it also writes `Planned by: <harness> · <model>:<effort>` after the `Rounds:` line (or where it would go), for every planned item, ready or not.

Wording checked:
- `body/SKILL.md` (Source/Planned paragraph): "add `Planned: bc-plan-to-pipeline <YYYY-MM-DD>` below `Source:`, and `Planned by: <harness> · <model>:<effort>` (omitting any unknown part) after the `Rounds:` line, or where that line would go".
- Step 8 no longer carries its own `Planned by:` clause, so an item that is planned but not ready still gets the line, and there is one placement.

Against the scaffold template (`bc-setup-project/body/scaffold.py`): `Planned by:` follows `Rounds:`, matching the placement.

Result: pass. One fixed action at a named moment (writing `Planned:`), nothing to weigh.
