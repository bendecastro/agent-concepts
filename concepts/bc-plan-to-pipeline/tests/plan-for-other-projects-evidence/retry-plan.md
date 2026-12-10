# Plan: Gate release promotion on smoke-test success

Source: bc-plan-to-pipeline
Kind: docs
Dependencies: none new
Needs owner: approve the final public instruction wording before publication; the proposed wording below is not approved.
Who else runs this: package repository without a registry smoke test — use its documented release verification and do not invent a test; application repository without a promotion stage — apply the gate only where its release process has a corresponding verification and promotion, without blocking unrelated work.

## Requirements

- Change only public release instructions; do not change CI, tooling, or implementation.
- Proposed rule, subject to owner approval: **Do not promote a release until its registry smoke test has completed successfully.** A pending, failed, or unavailable result is not a successful result; follow the existing failure or escalation process rather than promoting.
- Do not require unrelated repository work to stop while the test runs. Where a project has no registry smoke test or promotion stage, do not imply that one exists; apply its documented equivalent verification if applicable.
- The owner must approve the final wording before the instructions are published. This draft does not grant that approval.

## Steps

- [ ] **Update public release guidance** — Blocked by: owner approval of final wording. User story: as a release operator, I need an explicit verification gate so a slow smoke test cannot result in premature promotion. Done when the relevant public release instructions state the approved gate; a reader can trace the pending, failed, unavailable, and successful smoke-test outcomes to the appropriate promotion decision; unrelated repository work is not prohibited; and a review of the diff confirms that only public release instructions changed. Out of scope: CI, tooling, implementation, creating a smoke test, and changing release policy beyond this gate.

## Schedule

- Owner reviews and approves the wording before the documentation update.
- After approval, update and review the public instructions; no waiting for a live release is required to verify the text.
