---
name: bc-to-tickets
description: Break a plan, spec, or PRD into independently-grabbable GitHub issues using tracer-bullet vertical slices.
disable-model-invocation: true
---

# To Tickets

Slice a plan into independently-grabbable vertical slices, then publish them as GitHub issues unless the user asked only for drafts or a preview. The slicing is the `/bc-plan-slicing` discipline; this orchestrator wraps it with publication.

**Issue tracker: GitHub**, via the `gh` CLI. Slices that are ready for an agent to grab are published with the `ready-for-agent` label.

## Process

1. **Slice.** Run `/bc-plan-slicing`: gather context (fetch any passed issue reference), draft vertical tracer-bullet slices, and finalize them. It returns the final breakdown in dependency order. If it is not installed, slice here and tell the user to install the Agent Concepts `bc-to-tickets` pack for the full method: each issue is one thin behaviour that works end to end, with the sections `## What to build`, `## Acceptance criteria` (checkboxes) and `## Blocked by` (blocker titles until published, or `None`).

2. **Publish to GitHub.** When the user runs this skill, they have asked for the issues: do not ask again. If they asked only for drafts or a preview, save or return the slices with blockers by title and stop. If they asked to review the slices first, wait for their approval, then publish.

   Before the first issue, check the exact label in the target repository: `gh api repos/{owner}/{repo}/labels/ready-for-agent` (use the requested label instead for both lookup and creation). If the label does not exist, create nothing, keep the drafts, and tell the user how to add it or publish without it. If told to publish without it, skip this check and omit `--label`. For other lookup errors, let `gh issue create` report the failure.

   For each final slice, publish a GitHub issue **in dependency order** (blockers first) so you can reference real issue numbers in "Blocked by":
   ```
   gh issue create --title "<slice title>" --label ready-for-agent --body-file <path>
   ```
   **Do NOT close or modify any parent issue.**
