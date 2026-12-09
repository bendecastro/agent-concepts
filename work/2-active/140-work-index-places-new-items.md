# Work index places new items in order.md itself

Why: `work_index.py --check` names where a new or wrong-tier item belongs in `work/order.md` ("add it directly below 136-…", "at the top") but leaves the edit to the agent. In the 2026-12-08 session the agent placed 135–138 with `sed` and renumbered every list line with `awk`, rewriting more than 100 lines of the owner's ranking each time (`67e677f6`: 107+/106-), where one wrong pattern would have reordered it.
Done when: `work_index.py --place` inserts every open item the order check reports as missing, and moves every wrong-tier item, to exactly the position the check names, changes no other line's relative order, and afterwards `--check` reports no order errors; the change is in `concepts/bc-setup-project/body/work_index.py` and its byte-identical copy `.bc-agent/scripts/work_index.py`, with the skill text that tells agents to place items pointing to `--place`.
Stage: now
Blocked by: nothing
Kind: feature
Source: self-improve (report on the owner's machine, 2026-12-09 agent-concepts release 0.11.0 session, proposal 3)
Planned: self-improve 2026-12-09
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Ready for agent: yes

## Requirements

1. **One computation.** `--place` reuses the placement the order check already computes (the `where` positions in its order-error function); do not write a second placement algorithm.
2. **Minimal edit.** Insert or move only the reported lines. Keep every non-list line (headings, notes) where it is. Renumber the numbered list consecutively only if the file already numbers its lines consecutively; otherwise number the new line like its neighbours. Without `work/order.md`, `--place` does nothing and says so.
3. **Output.** Print one line per item placed ("placed 138-… at the top"), and nothing when nothing was missing. Exit nonzero, changing nothing, when order.md has an error placement cannot fix (unknown or repeated names, an item above its blocker).
4. **Pointers.** Where `bc-setup-project`'s body (and any skill that tells agents to add a line to order.md, found with `rg -n "order.md" concepts/*/body`) tells an agent to place an item by hand, point it to `work_index.py --place`. Update the usage docstring.

### Testing decisions

- Tests next to the existing work-index tests in `concepts/bc-setup-project/tests/`: a missing item lands at the reported position; a wrong-tier item moves; other lines and notes keep their order; a non-consecutive file is not renumbered; an unknown name makes it exit nonzero with the file unchanged; `--check` is clean afterwards. Watch each fail first.
- [Placement pointers reading check](../../concepts/bc-setup-project/tests/reading-check-place-pointers-2026-12-09.md): each changed mechanical branch compared with the old wording; starter-items grading key synced without rerunning the pressure test.

### Out of scope

- Changing where items should go (the placement rules themselves).

## Steps

- [x] Add `--place` with its tests, sync the `.bc-agent/scripts/` copy, and update the pointers.
- [x] Record the placement reading check, add the migration, and sync the placement rule in this repository.

## Outcome

<!-- Fill when done or dropped. -->
