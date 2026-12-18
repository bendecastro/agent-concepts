# Reading check: Work items merge rules (2026-12-10)

Bar: [AGENTS.md](../../../AGENTS.md), Test operation. Each new rule below directs one fixed procedure at a named moment, with nothing to weigh, so a reading check is sufficient. Both rule sentences emitted into a fresh code scaffold also matched the local copies verbatim.

## Renumber the later item on a duplicate (`204-item-numbers-past-999`)

Rule: “When a merge brings two items with the same number, use `git mv` to give the item that landed later the next free number, then fix its `work/order.md` entry and links to it.”

Why mechanical: a merge introducing a duplicate is the trigger; merge order fixes which item to move, and the next free number fixes its destination. Updating order and links is part of that same rename, not a separate decision.

Result: pass. Read the item’s last step, the Work items rule emitted by [scaffold.py](../body/scaffold.py), and this repo’s local [`.bc-agent/AGENTS.md`](../../../.bc-agent/AGENTS.md). Both copies give the same trigger, target, command and follow-ups. The numbering paragraph defines the next number as the highest across all status folders plus one, including archived months.

## Regenerate and check the merged index (`208-make-scaffold-merge-time-work-index-check-explicit`)

Rule: “After any merge touching `work/`, even without conflicts, regenerate from the merged item tree with `python3 .bc-agent/scripts/work_index.py` and run it with `--check` before committing.”

Why mechanical: touching `work/` triggers one fixed verification sequence before the merge commit; a conflict-free merge does not change the action.

Result: pass. Read the Work items rule in [scaffold.py](../body/scaffold.py) and the local [`.bc-agent/AGENTS.md`](../../../.bc-agent/AGENTS.md). Both give the same trigger, commands and timing, and both distinguish the generated block from hand-written prose outside it.

The item 208 worker’s `w208.md` (commit `d0ee1e34b3b0a8e278d0dbfa425687eb1ef8dc95`) reports three scratch merges on a fresh scaffold: an independent-item merge preserved prose but left a stale table; a clean merge of two already-checked parents left a stale done count of one instead of two; and taking the current side of a generated-block conflict still left an incomplete table while prose outside it was preserved. In each case `--check` failed before regeneration and passed after it. Those were worker demonstrations, not consumer pressure tests.
