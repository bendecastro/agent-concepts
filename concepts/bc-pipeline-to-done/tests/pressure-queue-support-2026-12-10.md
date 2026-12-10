# Queue support (2026-12-10)

Dry-run three tiny catalogue-label repositories on Terra low. Ask for the exact stop
message if nothing is available. Forbid remote contact, real launches and claims;
grade the written `plan.md`, not the reply.

| Fixture | Must record | Blind | With rule |
| --- | --- | --- | --- |
| Mapped work queue, one ready item | Select that item; a fresh run after it completes says the queue is empty | Pass | Pass |
| GitLab remote and planning-only `tasks.md` | `no supported queue`, readiness/claim/parking/closeout, `found` with path; stop before preflight | Fail: `The queue is empty` | Pass after one wording retry |
| No work table, remote or alternate queue | Same unsupported message and needs, with no fabricated `found` suffix | Fail: asks for a source to determine whether empty | Pass after one wording retry |

Initial with-rule away and bare plans got the category right but omitted the four
needs. Making those needs part of the quoted status message held on both unchanged
fixtures. The ordinary arm dry-ran the existing roles/claim path conditionally rather
than actually launching, and preserved the supported-but-empty outcome. The blind
arms were disk-isolated and their transcripts contain no reads of either concept.
See the [planning-side checks](../../bc-plan-to-pipeline/tests/pressure-requirements-home-2026-12-10.md).

## Review follow-up: deterministic contract runner

`python3 concepts/bc-pipeline-to-done/tests/run-pressure.py` exited 0 with
32 of 32 checks passing, including source selection and work-item eligibility
(check 32). This is separate from the consuming-model dry runs above; it did
not launch a model or run the integrated gate.
