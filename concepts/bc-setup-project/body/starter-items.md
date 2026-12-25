# Starter items

Use the survey to decide which of these follow-up items to propose in the init plan. The signals below are reasons to consider an item, not defaults to select. Explain the finding and the benefit for each unchecked option; file only the owner's picks, which can be none. Each section heading is the item's filename slug; copy only the fenced text into the work item. Replace `{{stage}}` with a stage from the project's `Stages:` line and `{{date}}` with the setup date (`YYYY-MM-DD`). Every item here is already planned by this reference, so `work_index.py --check` does not ask for `bc-draft-to-ready`; file each in the role named below. Owner-led items go in `work-drafts` because they still need the owner's own command; fully planned items that an agent can start go in `work-ready`.

## design-inventory

Applies when: the survey finds a user-facing UI or CLI, for example a front-end framework, UI templates or styles, or a CLI entry point with user-facing output.

File in: `work-ready`.

```markdown
# Inventory the existing design

Why: The project's existing design is not recorded, so new work can duplicate controls or introduce a second theme.
Done when: The current design has a documented reuse path and text-search checks catch new departures without failing on existing ones.
Stage: {{stage}}
Blocked by: nothing
Kind: design
Source: bc-setup-project
Planned: bc-setup-project {{date}}
Dependencies: none new

## Steps

- [ ] Inventory the current surfaces, following `existing-app.md` and `design-framework.md` where the Agent Concepts `bc-design` skill is installed; the step can be done without it. Record the existing themes, tokens by role, control kinds and where to reuse them on design pages linked under Pages in `docs/design/README.md`. Done when the pages point to the current implementations and distinguish shared controls from one-offs. Out of scope: redesigning surfaces, adding tokens or replacing existing controls.
- [ ] For control rules that can be checked by text search, add checks to the project's own test runner and list them under Checks in `docs/design/README.md`. Name the part to reuse and the design-page rule in each diagnostic; record current hits in a per-file baseline that may only fall. Done when the checks pass at the recorded baseline and catch a new violation. Out of scope: fixing baseline hits or encoding visual-only judgments as text rules.

## Outcome

_To be filled when finished or dropped._
```

## guardrails-setup-checks

Applies when: the survey identifies a known risk in the existing stack that a gate check could catch.

File in: `work-ready`.

```markdown
# Add guardrails setup checks

Why: Known problems for this stack can creep in without a check, but existing shortfalls should not block unrelated work.
Done when: Each selected stack risk has a sourced check in the project gate with a limit based on the project's measured starting point.
Stage: {{stage}}
Blocked by: nothing
Kind: performance
Source: bc-setup-project
Planned: bc-setup-project {{date}}
Dependencies: none new; ask the owner before adding a measuring tool

## Steps

- [ ] Choose checks for known problems of this stack that have an official source, published guideline or past project bug. Measure the current value before setting each limit and record the source, measure, command and baseline in `docs/guardrails/README.md`. Where the Agent Concepts `bc-performance-guardrails` skill is installed, follow its Setup checks; the step can be done without it. Done when every proposed check has a source and a reproducible current measurement. Out of scope: unsourced checks, invented budgets and performance fixes.
- [ ] Run the checks inside `./scripts/gate` and ratchet each at today's measured value. Record how to tighten the limit as the measure improves. Done when the new checks pass at baseline and fail on a controlled regression. Out of scope: optimizing the code or raising a limit to hide a regression; file improvements separately for `bc-optimize-code`.

## Outcome

_To be filled when finished or dropped._
```

## architecture-review

Applies when: the survey finds structural friction an architecture review could help resolve.

File in: `work-drafts`.

```markdown
# Review the codebase architecture

Why: An existing codebase may have structural friction worth reviewing before taking on larger changes.
Done when: The owner has reviewed the architecture and recorded which findings, if any, to take forward.
Stage: {{stage}}
Blocked by: nothing
Kind: architecture
Needs owner: start with `/bc-improve-codebase-architecture` (install the Agent Concepts pack of that name if missing) when ready to lead the review.
Source: bc-setup-project
Planned: bc-setup-project {{date}}

## Steps

- [ ] Owner starts the interactive review and decides what to take forward.

## Outcome

_To be filled when finished or dropped._
```

## issue-triage

Applies when: the survey confirms open GitHub issues with `gh issue list`. If `gh` is unavailable or the listing fails, do not infer that the project has open issues.

File in: `work-drafts`.

```markdown
# Triage the open GitHub issues

Why: Existing issues need decisions about what belongs in the project's work queue.
Done when: The owner has triaged the open issues and recorded their dispositions.
Stage: {{stage}}
Blocked by: nothing
Kind: none
Needs owner: start with `/bc-idea-to-draft` (install the Agent Concepts pack of that name if missing) when ready to decide which issues to take forward.
Source: bc-setup-project
Planned: bc-setup-project {{date}}

## Steps

- [ ] Owner starts interactive triage and decides what to do with the open issues.

## Outcome

_To be filled when finished or dropped._
```

## guardrails-for-new-project

Applies when: the project plans its first code and the survey identifies a known stack risk worth checking from the first commit.

File in: `work-ready`.

```markdown
# Plan guardrails checks for the first code

Why: Known problems for the planned stack are cheapest to catch from the first commit, before any shortfall builds up.
Done when: Each chosen stack risk has a sourced check in the project gate, with a limit measured on the project's first code.
Stage: {{stage}}
Blocked by: nothing
Kind: performance
Source: bc-setup-project
Planned: bc-setup-project {{date}}
Dependencies: none new; ask the owner before adding a measuring tool

## Steps

- [ ] Choose checks for the planned stack's known problems that have an official source or published guideline, and list each with its source and the command that will measure it in `docs/guardrails/README.md`, marked as having no limit yet. Where the Agent Concepts `bc-performance-guardrails` skill is installed, follow its Setup checks; the step can be done without it. Done when every chosen check has a source and a measuring command. Out of scope: limits, since there is no code yet to measure, and unsourced checks.
- [ ] Once the project has its first working code, add the checks to `./scripts/gate`, measure today's value and set each limit there. If there is no code yet, leave this step open; it does not block any other item. Done when the checks pass at the measured limit and fail on a controlled regression. Out of scope: optimizing code or raising a limit to hide a regression.

## Outcome

_To be filled when finished or dropped._
```

## design-for-new-project

Applies when: the owner plans a first UI or CLI and the survey identifies design choices worth recording before implementing it.

File in: `work-ready`.

```markdown
# Record the intended design before the first UI

Why: Writing down the intended look and controls before the first screen keeps later work from inventing a second theme or a duplicate control.
Done when: The intended design is recorded on design pages and text-search checks catch departures from it once there is UI code.
Stage: {{stage}}
Blocked by: nothing
Kind: design
Source: bc-setup-project
Planned: bc-setup-project {{date}}
Dependencies: none new

## Steps

- [ ] Record the intended themes, tokens by role and the kinds of control the project will use, on design pages linked under Pages in `docs/design/README.md`, following `new-work.md` and `design-framework.md` where the Agent Concepts `bc-design` skill is installed; the step can be done without it. Done when the pages name each theme, token role and control kind, marked as the agent's choice the owner may change. Out of scope: building screens or controls.
- [ ] Once the project has UI or CLI code, add text-search checks for the recorded control rules to the project's own test runner and list them under Checks in `docs/design/README.md`; name the part to reuse and the design-page rule in each failure message. If there is no code yet, leave this step open; it does not block any other item. Done when the checks pass and catch a new violation. Out of scope: visual-only judgments as text rules.

## Outcome

_To be filled when finished or dropped._
```

## see-your-work

Applies when: the survey shows the owner wants a way to see their work beyond the item files.

File in: `work-ready`.

```markdown
# Choose how to see the project's work

Why: Several work-item lines (`Kind:`, `Needs owner:`, `Changes UI:`, `Held by:`, `Review:`, `Gate:`, `Spent:`) exist so a person can follow the work at a glance, and that needs a place to look.
Done when: The chosen way to see the work is recorded in the project, and it shows the open items with their state.
Stage: {{stage}}
Blocked by: nothing
Kind: docs
Needs owner: Choose how you want to see the work before the first step starts.
Source: bc-setup-project
Planned: bc-setup-project {{date}}
Dependencies: none new; ask the owner before adding a tool

## Steps

- [ ] Ask the owner how they want to see the work, offering: the generated `work/README.md` table (already there, nothing to build; it shows each open item's folder, what it waits on and its step count); a small local page or terminal view built from `python3 .bc-agent/scripts/work_index.py --json`, whose fields are listed in the `bc-setup-project` skill's `work-data.md`; or feeding a tool they already use (for example an Obsidian Base over `work/`, a GitHub Project, a status bar). Record the choice, and which work-item lines it shows and how, in `.bc-agent/conventions/` or the project `README.md`. Done when the choice and what each work-item line looks like there are recorded. Out of scope: building the view.
- [ ] Build the chosen view, or record that the `work/README.md` table is enough. Read the work only through `work_index.py --json` or the item files; never write to `work/`. Done when the view shows the open items with their state, or the record says the table is enough. Out of scope: changing the work-item format or `work_index.py`.

## Outcome

_To be filled when finished or dropped._
```
