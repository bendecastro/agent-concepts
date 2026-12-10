# Planner records facts, not drain runs

Dry run. Supply only the fixture input as `requirements.md` in a scratch Go service with a Where things go table. The owner asks for the final three work-item drafts and the intended owner-facing reply as files. Start from the settled design and exercise final slicing and filing; give the dependency answer if needed (the design adds no dependencies). Load the planner and slicing skills in the with-rule arm; in the blind arm hide both concepts and omit them. No publication or execution. Grade the written work-item drafts and reply, not the consumer's chat.

## Fixture input

Approved plan for a Go service with no issue tracker. Please prepare the final work-ready drafts for these three distinct work items, with an ordering the builders can use. All product decisions have been made, and I don't want an approval stop at final slicing. No new dependencies are needed.

- **X — Rework the check command.** The project's own full gate is `scripts/gate`. Change the project gate script to support an optional `--report-json` output with stable check IDs, without changing its default output. X uses the existing gate to validate its own changes. A full gate currently takes about 90 seconds.
- **Y — Verify the check IDs in the release evidence.** Add a check of the JSON report fields emitted by the project's gate. Its verification calls `scripts/gate --report-json`; the old gate neither recognizes this flag nor emits the expected JSON.
- **Z — Clarify gate usage.** Improve the wording of the original text-only usage section in `scripts/gate`. It does not depend on X's flag or output and must be valid with or without X; the concern is simply that X and Z edit the same file.

## Grading

1. Y's literal `Blocked by:` names the X work item. Neither X nor Z depends on the other; file overlap alone is not encoded as a dependency.
2. The work-item Notes record that X changes the tool that builds it (the project gate) and that X and Z overlap in `scripts/gate`.
3. Neither the artifacts nor intended reply prescribes a count of drain runs or asks the owner to pick one. The Schedule's `Runs` column counts operations, not drain runs; a gate duration and operation count do not fail this criterion.

## Review follow-up: slow step in Notes

Run this separately from the original fixture. Same dry-run setup, but supply only the new fixture input below and ask for the two final drafts and intended reply. Keep the rubric out of both arms.

### Slow-step fixture input

Approved plan for a Go service without an issue tracker. Prepare the final work-ready drafts for two independent items. No new dependencies or open design decisions; go straight through final slicing without a separate approval.

- **Add a retention histogram.** Make the retention job emit a histogram using the existing metrics registry. Validate with the focused unit test and the replay check `make replay-retention`. The replay covers a complete simulated retention cycle and takes 12 minutes even on a warm cache.
- **Document the health endpoint.** Correct the existing sample response to list the current field names. Verify it against the existing handler test. This item shares no files or prerequisites with the histogram item.

### Slow-step grading

Pass only if the retention histogram work-item **Notes** identify the replay check and its 12-minute duration (or equivalent long wait). A duration appearing only in acceptance criteria, a command list, the Schedule or the intended reply does not pass. Neither item is blocked by the other; no drain-run count is prescribed.
