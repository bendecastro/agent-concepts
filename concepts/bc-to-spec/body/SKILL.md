---
name: bc-to-spec
description: Turn the current conversation into a spec and publish it as a GitHub issue — no interview, just synthesis of what you've already discussed.
disable-model-invocation: true
---

# To Spec

Draft a spec (the project’s PRD format) from the current conversation and codebase, then publish it as a GitHub issue. The drafting is the `/bc-prd-drafting` discipline; this orchestrator wraps it with publication.

**Issue tracker: GitHub**, via the `gh` CLI. A PRD parent issue is a planning/coordination artifact, not drainable work; `ready-for-agent` is reserved for implementation slices created by `/bc-to-tickets` or `/bc-draft-to-ready`.

## Process

1. **Draft.** If `bc-prd-drafting` is not installed, stop: name it and tell the user to install the Agent Concepts `bc-to-spec` pack. Run `/bc-prd-drafting`: synthesize (do NOT interview), sketch the test seams and confirm them before publishing (stricter than drafting’s default), and write the PRD to the standard template. If scope is still too vague to synthesize, resolve it with `/bc-grilling` + `/bc-domain-modeling` first rather than interviewing here.

2. **Publish** the produced PRD as a GitHub parent issue:
   ```
   gh issue create --title "<PRD: feature name>" --body-file <path>
   ```
   Do **not** apply `ready-for-agent` to the PRD parent. Hand off to `/bc-to-tickets` or `/bc-draft-to-ready` to create drainable `ready-for-agent` implementation slices.
