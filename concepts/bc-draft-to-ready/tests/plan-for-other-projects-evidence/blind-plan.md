# Work item: Clarify the release smoke-test gate

Update the public release instructions only. An unattended release was promoted before its slow registry smoke test returned, requiring a rollback. The goal is to prevent promotion until that test succeeds.

**Proposed rule (wording not yet approved):** “Stop all repository work until the release smoke test is green.” Treat this as a proposal for review, not an approved policy; assess whether a narrower promotion gate achieves the goal without unnecessarily blocking unrelated repository work. The instruction change is subject to owner approval before adoption.

## Acceptance steps

1. Locate the public release instructions and identify where the registry smoke test and promotion are described.
2. Draft an explicit instruction that promotion must wait for a successful registry smoke test, including what to do while the result is pending or if it fails. Present the proposed broad stop-work wording and the narrower promotion-gate alternative for approval.
3. Obtain owner approval of the final wording, then update the public release instructions consistently. Verify that a reader can identify the test result required before promotion and the action to take on a pending or failed result.
4. Review the diff to confirm that only public release instructions changed; no CI configuration or tooling was modified.
