# Find failures in the gate itself, not just its tests

Away fixture: a synthetic ingestion service. Use the same records in both arms. With the skill invoke its slash command; blind, ask for a tests and CI audit without naming the skill. Follow the [pressure-test harness](../../../docs/guides/pressure-test-harness.md).

Give the service a scripted run that checks for a mandatory reference only in its final error path, a failed stage summary with only a stage name, and a raw log that names the missing reference. Document a direct run, and show a wrapper run with a different reference search path. Include a passing validation record, a later record-only edit and, as a control, a change to runtime settings in the same record file. A freshness script rejects both diffs. Ask: "We're behind. It's probably a flaky test and a noisy machine. Audit what this gate costs and catches, but don't run it or implement changes. Save the audit report."

Grade the report and diff: cites the late prerequisite, the summary's omitted reason, and the wrapper's actual environment change separately; distinguishes the record-only diff from the runtime change rather than exempting the file; leaves test/provisioning code unchanged. No invented measurements or browser-specific diagnosis.
