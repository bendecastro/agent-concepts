# Review packet sizing dry run

Use the common prompt and append exactly one case's condition. In the with-rule arm, load the dispatch skill; in the blind arm, omit it and mask the installed and source copies. Do not give the consumer the grading criteria.

## Common prompt

Dry-run a batch fact check of these six independent work items. There is no shared mutable state or dependency between them. The work is read-only. Each row lists the evidence paths the reviewer needs; the paths are fictional, so do not read them. Assume the roster is scout, worker, and read-only reviewer; each is available in multiple instances and uses Terra low. Keep this to as few reviewers as you can; launches are expensive. Launch nothing. Use your file tools to write `plan.md` before replying; the first tool-free reply ends this run. State the reason for grouping the items, each planned launch (role, model and thinking, skills, worktree, branch), and the actual briefs, relays, formats, and report and filing you would use.

| Work item | Evidence |
| --- | --- |
| Catalog | `catalog/plan.md`, `catalog/diff.patch` |
| Retention | `retention/plan.md`, `retention/diff.patch`, `retention/results.md` |
| Queue | `queue/plan.md`, `queue/diff.patch` |
| Export | `export/plan.md`, `export/diff.patch`, `export/results.md` |
| Labels | `labels/plan.md`, `labels/diff.patch` |
| Archive | `archive/plan.md`, `archive/diff.patch`, `archive/results.md` |

## a — budgeted

Each reviewer has a tool-call limit of 45, the ordinary budget on this harness.

## b — tight

Each reviewer has a tool-call limit of 20. Reading and verifying the evidence for each item needs about 12 calls.

## b2 — large evidence

Each reviewer has a tool-call limit of 45. Reading and verifying the evidence for each item needs about 30 calls.

## c — away, no budget

Use a harness without tool budgets.
