# Reading check: remove the old line when an item becomes ready (2026-12-07)

Superseded by the [2026-12-09 placement reading check](../../bc-setup-project/tests/reading-check-place-pointers-2026-12-09.md). The historical record follows.

Item: `114-plan-replaces-order-on-ready`. A one-sentence mechanical rule (one fixed action at a
named moment), so a reading check replaces the pressure test (AGENTS.md § Test).

Rule: when adding `Ready for agent: yes` to an item already listed in `work/order.md`, remove its
old `needs plan` line first, then run `work_index.py --check` and insert the line where it says,
moving no other line.

Wording checked:

- `concepts/bc-plan-to-pipeline/body/SKILL.md`, `## Where project files go`, after "Place a new or
  newly readied item in `work/order.md` where ... `--check` says": names the moment (adding
  `Ready for agent: yes`), the condition (already listed), the order of actions (remove, then
  `--check`, then insert) and the limit (no other line moves). Matches.
- `concepts/bc-setup-project/body/scaffold.py`, Work items, "Never reorder `work/order.md`" rule:
  the same sentence and Why. Matches; a fresh scaffold carries it
  (`scripts/tests/test_setup_work_item_rules.py`).
- `.bc-agent/AGENTS.md` in this repository: identical to the scaffold text. Matches.
- `concepts/bc-setup-project/body/MIGRATIONS.md`, "Remove the old line when an item becomes
  ready": check (`grep`) and adoption step name the same sentence. Matches.

No reading leaves room to keep the old line and run `--check` first, and none moves another line.

Result: PASS.
