# Recording rejected requests

Record a rejected enhancement in the project's rejection record (the work-dropped folder where the project maps one) so future triage can dedupe recurring requests and see why the decision was made. Record the reason every time: a rejection without one cannot be re-evaluated and will be re-argued.

## With a "Where things go" table

The rejection is a work item in the work-dropped folder, named and numbered by the work-item rules in `.bc-agent/AGENTS.md` (file name, number and archive placement as those rules say) and written from `.bc-agent/templates/work-item.md`. One item per rejected concept, not per issue:

```md
# Dark mode

Why: users asked for a dark theme (#42).
Done when: not applicable; rejected.
Issue: #42

## Steps

## Outcome

Rejected: this project does not support dark mode or user-facing theming. <Durable, substantive reason: project scope, technical constraints, or strategic decisions, not temporary workload.>

Prior requests:
- #42 — "Add dark mode support"
```

Number the item as the work-item rules say. Where they forbid numbering (a git worktree), also tell the maintainer the rejection still needs recording, and do not close the issue until the item exists.

## Without a table

Only if the project still uses `.bc-agent/out-of-scope/`, use `<concept>.md` there; otherwise follow [Where project files go in SKILL.md](SKILL.md#where-project-files-go).

```md
# Dark Mode

This project does not support dark mode or user-facing theming.

## Why this is out of scope

Durable, substantive reason. Reference project scope, technical constraints, or strategic decisions — not temporary workload.

## Prior requests

- #42 — "Add dark mode support"
```

## Rules

- Check the project's rejection record (the work-dropped folder where the project maps one) during triage before recommending new work.
- When a new request matches an existing record, add the issue to its prior requests instead of creating a second record. Why: one record per concept keeps the reason in one place.
- Record only rejected enhancements, not bugs and not already-implemented features.
- If the maintainer reconsiders, edit or remove the record and proceed through normal triage; with a table, `git mv` the item to the work-drafts folder and replace the rejection under `## Outcome` with a note that it was reconsidered.
