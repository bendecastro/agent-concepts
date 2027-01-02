---
test_kind: pressure
test_status: partial # 2026-12-28 reading check: saving waits for another run (tests/reading-check-saving-2026-12-28.md); 2026-12-26: missing planner reading check (tests/reading-missing-planner.md); 2026-12-10: research role and shared-task-list verdict PASS (tests/pressure-existing-verdict-home-2026-12-10.md); writeup home changed to the research role 2026-11-12; not yet pressure-tested; 2026-12-18 reading check: rename-stations edit 4a881b2e is rename-only (tests/reading-check-rename-stations-2026-12-18.md); 2026-12-25 reading check: missing-companion text, rule trialled elsewhere (../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
tested: 2026-12-28
deployed: 2026-06-21
---
# Concept: prototype

User-invoked throwaway exploration step for design uncertainty: build a small runnable artifact for logic/state or UI direction, record the answer, then delete or absorb it before production implementation.

## Design decisions

2026-12-28 · Item 387: in a managed main checkout, saving waits while another run holds it. The check has one home, `saving.md` in `bc-setup-project`; the sentence here is only the pointer and the fallback. The sentence sits before the verdict, not before the prototype code, which is throwaway. [Reading check](tests/reading-check-saving-2026-12-28.md).

- **A user-named verdict destination overrides the default (item 222 review).** With a scaffold table, report where later work looks (the research role) and offer to move the writeup.
- **Verdict follows the project’s record home (item 222).** The dated research folder is the scaffold default. Keep the verdict in the project’s own research or decision record otherwise; the scratch prototype is not a requirements source. [Pressure results](tests/pressure-existing-verdict-home-2026-12-10.md).

- **Drafts and ready folders (owner decision, 2026-12-09).** File a picked prototype follow-up in work-drafts before planning it; the verdict itself does not make an item ready.
- **Loads `bc-file-findings` when the verdict becomes project work (2026-11-28, item 056-file-findings-module).** The follow-up item is filed through the module (`Source: prototype`, citing the writeup), which then runs `/bc-draft-to-ready` on it.
- **Loads `bc-safe-runs` (2026-11-28, item 054-safe-runs-module).** The body loads `bc-safe-runs` by name and keeps a one-line fallback for running code.

- **Question-first.** The artifact shape follows the question; otherwise prototypes become mini-features.
- **Feeds planning, not drain.** Prototype verdicts become PRD/ADR/issue context; prototype code should not become unattended execution scope unless explicitly absorbed.
- **No polish by design.** Tests and abstractions are intentionally omitted to preserve speed and throwaway semantics.

- **Writeup goes to the research role (2026-11-12).** The prototype writeup is a dated `<date>-prototype-<slug>/` folder in the research role from the project's "Where things go" table, with decisions and requirements roles for verdicts and product-level requirements. Without a table, the earlier homes (`.bc-agent/project/<feature>-notes.md`, an ADR, the PRD) stay as the fallback. The folder-name pattern mirrors the table's `<date>-<slug>/` research convention; the `prototype-` prefix is a choice made here so prototype writeups are recognisable among other research. Expected behaviour 5 in `tests/scenario.md` covers it and has not been run. Source: [visible-layout plan](../../work/3-done/2026-11/018-bc-init-agent-visible-layout.md), decision 20. The table and its role keys are the contract of `bc-setup-project` (see its `CONCEPT.md`, "Interface").
- **A place the user names wins; the skill recommends and offers (owner decision 2026-11-12).** When the user explicitly names another place for the writeup (for example a scratch folder), the skill follows the user, says the research role is where later work will look, and offers to move it. It does not claim to enforce the research role. Why: three pressure rounds showed the model following the user's explicit path over stronger wording each time ([results](../bc-setup-project/tests/pressure-dependent-skills-results-2026-11-12.md)); the deterministic backstop is `bc-wiki-maintain`'s lint, which reports any non-mechanics entry under `.bc-agent/` (such as `scratch/`) in a visible-layout project. Replaced the earlier "research role only, no copy in the named place" sentence.

## Provenance

- [mattpocock/skills](https://github.com/mattpocock/skills) — upstream Matt Pocock `prototype/SKILL.md` captured 2026-06-21.
- `concepts/bc-draft-to-ready/` — optional pre-PRD evidence step when grilling exposes design uncertainty.

## Tests

`tests/scenario.md` — pressure scenario: chooses the right branch, marks artifacts throwaway, captures the verdict, and does not leave prototype code disguised as production. Pressure-tested 2026-08-21 **PASS 4/4** (Pi/Grok 4.6; naive consumers, parent-launched because runners have no `subagent` tool). Check 2 (UI variants) was the 2026-06-21 gap and held.

## Deploy targets

- Claude Code: `~/.claude/skills/bc-prototype` → relative symlink to `body/` (deployed 2026-06-21).
- Pi: `~/.agents/skills/bc-prototype` and `~/.pi/agent/skills/bc-prototype` → relative symlinks to `body/` (deployed 2026-06-21).
- Other harnesses: manual bootstrap until tested.

## Standalone use

2026-12-26 · Adapt the `agent-kernel` publication rule without requiring it. The fallback limits tracker writes to the requested picks and extras, as in bc-file-findings. [Tracker permission checks](../bc-file-findings/tests/pressure-tracker-permission.md).

2026-12-25 · With no storage check configured, the inline fallback skips it and says so. [Checks without companions](../bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md).

2026-12-26 · When filing without `bc-file-findings`, match its missing-planner fallback: a checked draft preserves the decision, but is not a plan. [Reading check](tests/reading-missing-planner.md).
