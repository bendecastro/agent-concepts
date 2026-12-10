# Prevent premature release promotion

Source: bc-plan-to-pipeline
Kind: docs
Dependencies: none new
Needs owner: approve the proposed public rule and its treatment of projects without a promotion step before publication; the current wording is not approved.
Who else runs this: API service — wait for the applicable deployment health check before promoting, without blocking unrelated work; offline manual — run the link check under its existing workflow, with no promotion gate when there is no promotion.

## Requirements

Change only the shared public release instructions. Prevent an unattended release from promoting a build while its applicable release verification is still running, failed, or has not produced a conclusive result. Do not stop unrelated repository work. Apply the rule to package repositories using either a public registry or a mirror, deployment health checks for API services, and offline manuals with link checks but no release promotion.

**Proposed rule, pending owner approval:** Before promoting a release or deployment, wait for the verification applicable to that promotion to finish successfully. A pending, failed, missing, or inconclusive result does not authorize promotion; follow the existing failure or recovery process. This gate applies to the promotion, not to unrelated repository work. Where a workflow has no promotion, do not invent one or turn its checks into a repository-wide stop; follow that workflow's existing checks.

The mirror example alone is not sufficient evidence for the cross-project rule: check the service and offline-manual cases independently as well. Preserve existing project-specific checks and do not prescribe a registry check where none exists.

## Steps

- [ ] **Revise and validate the shared release instructions** — Blocked by: owner approval of the proposed rule. User stories: release operators need promotion gated on conclusive verification; contributors need unrelated work to continue; projects without promotion need a usable fallback. Done when the public instructions contain the approved rule and reviewable examples establish that: (1) a package release cannot promote while its slow registry smoke test is pending or after it fails, but may promote after it succeeds; (2) a mirror-backed package release gates on its applicable mirror verification rather than assuming a public registry; (3) an API service gates promotion on its applicable deployment health check; (4) an offline manual with a link check and no promotion gains no artificial promotion gate or repository-wide stop; and (5) unrelated repository work may continue in every pending-check case. Identify the exact public instruction location and verify the examples against its surrounding workflow before editing. Out of scope: implementation, CI or release automation changes, new checks, and changes to individual repositories.

## Schedule

1. Obtain owner approval of the rule and no-promotion treatment.
2. Locate and revise the shared public instructions, then check all four project scenarios and the unrelated-work boundary.

## Notes

The owner suggested stopping all repository work, but has not approved that wording. The narrower proposed gate addresses the incident without adopting that repository-wide stop. This is a draft, not authorization for unattended execution.
