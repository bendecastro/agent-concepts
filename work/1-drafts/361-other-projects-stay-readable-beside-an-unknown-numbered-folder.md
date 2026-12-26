# Other projects stay readable beside an unknown numbered work folder

Why: an item that waits for another project's item shows "unavailable" when that project keeps an extra numbered folder in `work/`, such as `work/0-brainstorming/`, even when the item it waits for is finished.
Done when: a registered project with an extra numbered folder that holds no work items can still be read, and a layout that could hide items is still refused.
Stage: next
Blocked by: nothing
Kind: bug
Source: owner
Who else runs this: a team whose service waits for a library's item, where the library keeps notes in its own numbered folder.

## Evidence

Checked 2026-12-26 with a registry of three projects:

- `external_snapshot` in `concepts/bc-setup-project/body/work_index.py` raises for any folder in `work/` whose name starts with a number and a hyphen and is not a known stage.
- Two of the three projects have `work/0-brainstorming/`, and both raised at that check. The third has no such folder and was read (57 items).
- The local index of a project with that folder works; only reading it from another project fails.

## For planning

- The refusal looks deliberate: an unknown stage, such as one from an older layout, could hold the item asked for, and a wrong "missing" would mislead. Find the reason in its tests and history before changing it.
- Decide what tells a notes folder from an unknown stage, for example whether it holds numbered items. Weigh naming the folder in the reason, instead of "Cannot verify registered project or work data".
- Copies of the script in other projects need the fix too.

## Steps

- [ ] needs planning

## Outcome
