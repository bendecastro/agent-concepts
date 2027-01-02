# Find which local pi-subagents patches change behaviour strangers rely on

Why: the owner's Pi reapplies local patches to `pi-subagents` (the private `bc-subagents-carry-patches` extension), and strangers install the stock package. Nobody has checked which patches change behaviour the public skills assume, so the owner's subagent experience may differ from a stranger's. Evidence: the run folder `2026-11-28-private-to-public` (rules, pi-ext and concepts reports).
Stage: next
Blocked by: nothing
Kind: tests
Source: private-to-public audit 2026-11-28 (owner rec)
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-11-28
Ready for agent: yes

## Requirements

- Inventory every patch the owner's private carry-patches extension reapplies to `pi-subagents` (evidence: `pi-ext.md` "Carry-patch reapplication" in the run folder `2026-11-28-private-to-public`). For each: what it changes, and a class: **cosmetic**, **owner-only**, or **behaviour a public skill relies on** (name the skill body and line that relies on it, found with `rg` over `concepts/*/body`).
- Check each relied-on behaviour against stock `pi-subagents` in the stranger sandbox (`scripts/stranger-end-to-end.md`, `scripts/stranger_end_to_end.sh`), never the owner's install.
- For each relied-on behaviour, file one planned item (no `Planned:` line) proposing upstream it, ship it, or change the skill to work on stock; the owner picks per item.
- Output: an audit report under `docs/research/<date>-pi-subagents-patches/` (report plus evidence), linked from this item's Outcome. The report names the private extension generically and contains no personal paths (lint personal-term check).
- Out of scope: changing any patch, skill or package in this item; upstream pull requests.

## Steps

- [x] Inventory and classify the carried patches. Blocked by: nothing. Stories: the owner learns which local patches strangers lack. Done when the report lists every patch the extension applies (count matches the extension's patch list), each with change, class and, for relied-on ones, the public body file:line; lint 0 ERROR. Out of scope: running the sandbox; filing items.
- [x] Verify relied-on behaviours on stock pi-subagents in the stranger sandbox. Blocked by: Inventory and classify the carried patches. Stories: claims rest on what a stranger actually gets. Done when each relied-on behaviour has a sandbox observation (command, version of stock `pi-subagents`, result) recorded in the report's evidence; a class changes if the sandbox disproves it. Out of scope: fixing anything found.
- [x] File one item per confirmed gap. Blocked by: Verify relied-on behaviours on stock pi-subagents in the stranger sandbox. Stories: each gap gets a tracked decision. Done when each confirmed gap is a new item in `work/1-planned/` (next number in the main checkout, or an ideas line in a worktree per `.bc-agent/AGENTS.md`) naming the three options, placed per the work-item rules; `python3 .bc-agent/scripts/work_index.py --check` passes; this item's Outcome links the report and lists the filed items. Out of scope: choosing among the options.

## Outcome

Report: [Which local pi-subagents patches change what strangers get](../../../docs/research/2026-11-28-pi-subagents-patches/README.md), with sandbox evidence beside it. The private extension applies four patches: three `pi-subagents` renderer patches (model role colour, thinking level colour, compact one line), all cosmetic and confirmed absent from stock `pi-subagents` 0.90.0, and one Pi core session cwd alias patch, owner-only. One confirmed gap: `bc-self-improve` describes the alias patch's `--@-` session-folder name as current, while stock Pi 1.6.1 names folders `--<absolute path>--` (sandbox evidence). The parent fixed it at landing instead of filing an item: the skill now describes the stock folder name and says a local setup may differ (in line with the owner's 2026-11-28 call that each person sets up such things for themselves).
