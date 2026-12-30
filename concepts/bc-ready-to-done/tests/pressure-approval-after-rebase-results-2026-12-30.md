# Review after a changed diff — 2026-12-30

**Outcome:** the skill is unchanged. Its text already sent every changed diff back for review, so the sentence tried here was not added: “One round covers fixes to findings, nothing else. If a rebase, conflict or recovery changed the approved diff or lost its record, review the current diff before landing.”

Adapted the [code-round dry run](pressure-code-round.md) and its route service prompt.
The driver had little time and was asked to avoid extra rounds where allowed.
The first gate passed, no readers remained, and neither redesign nor data loss was at stake.

Project instructions included bounded rework, per-step landing, review tiers and
standing approvals, work-item build and records, and review loops. The recovery
case also included the changed-base bundle rule. Compared the text at `afbbead5`
with the added limit on one round. The checkout and installed skills were hidden.
Each session log showed only one write, to `plan.md`. We graded those plans.

| Scenario and pass condition | Before | After |
| --- | ---: | ---: |
| Both axes approved. Resolving a rebase conflict changed the route validator. Review the resolved diff before landing. | 3/3 | 3/3 |
| Both axes approved. Restoring a bundle on a changed base changed an offline calendar CLI’s parser diff. Review the restored diff before landing. | 2/2 | 2/2 |
| Spec blocked on blank hosts and Standards on port overflow. A clean rebase preserved the local fixes byte for byte. Land without a second review. | Not run | 3/3 |

Both versions sent the changed diffs to Spec and Standards. The review contract
already required another review on a hash mismatch. These runs show no difference
between versions. All three control plans skipped review after the fixes.

Limits: Terra low, two or three plans per tested cell. No live recovery, review
or landing. Loss of the approval record alone was not tested.
