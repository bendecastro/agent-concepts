---
name: bc-to-tickets
description: Break a plan, spec, or PRD into independently-grabbable GitHub issues using tracer-bullet vertical slices.
disable-model-invocation: true
---

# To Tickets

Slice a plan into independently-grabbable vertical slices, then publish them as GitHub issues. The slicing is the `/bc-plan-slicing` discipline; this orchestrator wraps it with publication.

**Issue tracker: GitHub**, via the `gh` CLI. Slices that are ready for an agent to grab are published with the `ready-for-agent` label.

## Process

1. **Slice.** Run `/bc-plan-slicing`: gather context (fetch any passed issue reference), draft vertical tracer-bullet slices, and finalize them without waiting for approval. It returns the final breakdown in dependency order. If it is not installed, slice here and tell the user to install the Agent Concepts `bc-to-tickets` pack for the full method: each issue is one thin behaviour that works end to end, with the sections `## What to build`, `## Acceptance criteria` (checkboxes) and `## Blocked by` (issue numbers, or `None`).

2. **Publish to GitHub.** For each final slice, publish a GitHub issue **in dependency order** (blockers first) so you can reference real issue numbers in "Blocked by":
   ```
   gh issue create --title "<slice title>" --label ready-for-agent --body-file <path>
   ```
   Publish with `ready-for-agent` unless instructed otherwise. **Do NOT close or modify any parent issue.**
