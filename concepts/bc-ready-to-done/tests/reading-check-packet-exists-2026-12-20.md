# Reading check: owner exception when the review packet already exists (2026-12-20)

Source: work item `299-owner-exception-records-before-review`; found by the independent review of its landing, because every pressure case starts before the packet exists.

Rule: [SKILL.md § Owner instructions and decisions](../body/SKILL.md#owner-instructions-and-decisions), Reread and apply: "if the packet already exists, rerun the pre-review gate so a new packet is materialized, and name the exception and its follow-up in the reviewer task."

Moment: the owner grants an exception to land or deploy a step whose check did not hold, after the pre-review gate has already materialized that step's review packet.

Why mechanical: one fixed action (rerun the pre-review gate) at one named moment (the packet exists), with nothing to weigh; which records to update is the judged part, and the [pressure test](pressure-owner-exception-records.md) covers that. This meets the one-sentence mechanical rule bar in [AGENTS.md](../../../AGENTS.md), Test operation.

Result: pass. The clause follows the record update in the same sentence, so the rerun happens on the updated tree; its why ("a record changed after the packet leaves a stale `diff_sha256`") matches [review-contract.md](../body/review-contract.md), where the packet carries the diff hash reviewers check. The clause names no repository-specific field.
