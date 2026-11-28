# Setup offers a starter item for seeing your work, and the scaffold stops citing "the owner's dashboard"

Why: the scaffold justifies about six work-item rules (`Needs owner:`, `Changes UI:`, `Held by:`, review results, costs, order placement) with "the owner's dashboard shows it" (`concepts/bc-setup-project/body/scaffold.py` work-item rules), but setup never mentions a dashboard or helps build one, so a stranger reads reasons that point at nothing and the lines look like overhead. The data already exists: `work_index.py --json`, documented in `work-data.md`.
Stage: next
Blocked by: nothing
Kind: feature
Source: owner answer in chat 2026-11-28 (private-to-public audit follow-up)
Dependencies: none new
Planned: bc-plan-to-pipeline 2026-11-28
Ready for agent: yes

## Requirements

Owner answer 2026-11-28: (a) an opt-in starter item offered at setup with the others.

- **Starter item.** A new entry in `concepts/bc-setup-project/body/starter-items.md` (same shape as the others: heading, when it applies, `## Steps`, `## Outcome`), offered in `SKILL.md`'s starter-item list (`:94`) as an opt-in box the owner ticks to accept, unlike the survey-driven items that arrive pre-checked. The item asks how the person wants to see their work and builds that: the generated `work/README.md` table (nothing to build); a small local page or terminal view from `work_index.py --json` (documented in `body/work-data.md`); or feeding a tool they already use (an Obsidian Base over `work/`, a GitHub Project, a status bar). It records the choice and what each work-item line looks like there.
- **Reasons that point somewhere.** The scaffold work-item rules' "the owner's dashboard shows it" reasons (`scaffold.py:1449,1453,1457,1469,1520,1545,1556,1565`) become "your dashboard (or `work/README.md`) shows it"; a MIGRATIONS entry covers existing projects; this repository's `.bc-agent/AGENTS.md` is updated to match.
- Out of scope: publishing the owner's own dashboard; building any view in this item.

## Steps

- [x] Add the see-your-work starter item and offer it at setup. Blocked by: nothing. Stories: a stranger can choose how to see their work. Done when the entry exists in `starter-items.md`, `SKILL.md` offers it with the others, the starter-items index check passes (`038-starter-items-pass-index-check`'s test still green), scaffold tests pass, lint 0 ERROR. Out of scope: building a view.
- [x] Rewrite the scaffold's dashboard reasons and add the migration. Blocked by: nothing. Stories: reasons point at something a stranger has. Done when `rg -n "owner's dashboard" concepts/bc-setup-project/body` returns nothing, MIGRATIONS has the entry, this repo's `.bc-agent/AGENTS.md` matches, scaffold tests pass, lint 0 ERROR. Out of scope: other wording in the rules.
  Amended 2026-11-28: reasons say "your dashboard shows it (`work_index.py --json` carries it)" and name `work/README.md` only for ticks, because the README table has no Kind, Needs owner, Changes UI, Held by, Review/Gate or Spent columns; `work_index.py` docstrings say "A dashboard that writes order.md" (supervisor decision).
- [ ] Pressure-test setup offering the item. Blocked by: Add the see-your-work starter item and offer it at setup; Rewrite the scaffold's dashboard reasons and add the migration. Stories: same. Done when a setup scenario on a fresh project is run per AGENTS.md § Test: the consuming agent on Terra low (`openai-codex/gpt-6.1-terra:low`; Haiku low when the Codex quota is out, said in the results file), a blind arm on master (concept and skill directories hidden, prompt without the concept's name, transcript searched for reads of the concept path) and an arm on the changed body, 3 runs each, graded on the artifacts; graded on the filed items and scaffold (the starter item is offered and filed only when accepted; scaffold reasons name `work/README.md`); results filed under `concepts/bc-setup-project/tests/` with the date; changed arm 3/3; status refreshed. Out of scope: deploying.
