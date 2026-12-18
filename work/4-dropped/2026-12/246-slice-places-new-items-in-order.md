# Slicing says new items are placed in order.md

Why: A worker's task forbade editing `work/order.md`, but the project's pre-commit hook requires every new item to be listed there; the worker stopped for a supervisor decision for about seven minutes.
Done when: `bc-plan-to-pipeline` Slice says new items are placed in the order file (place only, never reorder), so task packets written from it do not forbid that edit.
Stage: next
Blocked by: nothing
Kind: improvement
Source: bc-self-improve (the owner's private reflection report for a 2026-12-10 sync-planning session in another project, proposal 4)

## Steps

- [ ] (none: dropped at planning)

## Outcome

Dropped 2026-12-10 at planning: the rule already exists. `bc-plan-to-pipeline` Slice says "Run `python3 .bc-agent/scripts/work_index.py --place` for a new or newly promoted item" (body/SKILL.md line 37), map mode says "`work/order.md` placement and the worktree rule are unchanged" (body/map-mode.md line 7), and the scaffold's work rules own "place what you add or promote". The reported stop came from a task packet that forbade the edit the project rule requires; the fix belongs in that project's packets, not in a second public statement of the rule. Planning recon: the driver's run folder, scouts/p243-246.task-1.md. DECISION: drop: the recon's recommendation (owner's delegation, quoted in manifest § Owner instructions, 2026-12-10).
