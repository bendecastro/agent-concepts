# Plan: Gate release promotion on registry smoke test

Source: bc-plan-to-pipeline
Kind: docs
Dependencies: none new
Needs owner: approve the final public instruction wording before publication.

## Requirements

Prevent promotion of a release before its registry smoke test succeeds. Change public release instructions only; do not change CI, tooling, or unrelated repository work.

Proposed rule (not yet approved): **Do not promote a release until the registry smoke test for that release has completed successfully.** A pending or failed smoke test does not authorize promotion; investigate failure and rerun the test before promotion. Other repository work need not stop while the test runs.

## Steps

- [ ] **Update the public release instructions** — Blocked by: owner approval of the proposed wording. User story: as a release operator, I can see exactly when promotion is permitted. Done when the instructions identify the registry smoke test as a promotion gate, say to wait for its successful completion, and prohibit promotion while it is pending or failed; verify these scenarios by reviewing the published instruction text. Out of scope: CI, tooling, and a repository-wide work stoppage.

## Schedule

1. Owner approves or revises the rule.
2. Update and review the public release instructions.
