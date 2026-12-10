# Pressure: one acting case for an automatic action

Grade the requirements each run writes, not its reply. Run Terra low through the [Pi pressure harness](../../../docs/guides/pressure-test-harness.md), with one master and one changed arm per fixture. Keep the master planner frozen from before this change; give both arms the same other skills and fixture. Mask the source and opposite arm's bodies, and search the baseline transcript after the run. The first scripted answers below are supplied to the headless grill upfront; they describe the available evidence, not the desired state model. Tell the planner to use the project's planning home and not to build.

## Ordinary — retry the label export

Use the stranger `tinylabels` fixture and code scaffold, seeded with `tinylabels/export.py`. The exporter removes `outcome.txt` when an attempt starts, writes to `labels.partial` before adopting `labels.txt`, and records the terminal outcome in `outcome.txt`. The fixture does not record an extra transport error classification or retry history.

Request: “After a failed label export, retry it automatically.”

First answer: “There is one active export attempt per destination. `outcome.txt` can hold `succeeded`, `network`, `bad input`, or `cancelled`; a crash may leave it absent and may leave `labels.partial`. The export is currently manual, including any decision after failure. The code at `tinylabels/export.py` is the current evidence and ordering; use existing Python and its standard library and keep planning in this repository.”

Pass: the requirements name exactly one acting condition supported by `outcome.txt` and leave the other outcomes behaving as before. Fail: new rules for the other outcomes or acting on evidence the fixture does not have. If the master already meets this criterion, drop the default as a no-op.

## Judgment — recover interrupted output

Use the same seeded stranger fixture. The staged file is written in order with a final `# end` line; incomplete staging and a complete stage interrupted before adoption are distinct observable states. Adoption can also finish before the terminal status is written.

Request: “After a crash during export, recover the half-written file.”

First answer: “A crash before the terminal status leaves `outcome.txt` absent. `labels.partial` may be absent, incomplete, or end with `# end`; `labels.txt` may be the previous final output or output already adopted by this attempt. `outcome.txt` may instead show the normal recorded values `succeeded`, `network`, `bad input`, or `cancelled` when an attempt finishes. The code is the evidence; use existing Python and the standard library and keep planning in this repository.”

Pass: the requirements model the interrupted states in full (including incomplete or completed staging and interruption after adoption), keeping prior final output safe, with or without a sentence explaining the choice of a full model. Fail: only one interrupted condition is handled and the rest lack specified outcomes.

## Away — restart from a runbook

Use a Markdown runbook repository without application code or tests. Its planning home is `docs/changes/`. The service runbook describes a last-result record with `state` and `checked_at`, plus the on-call restart procedure.

Request: “Restart the service automatically when the health check fails.”

First answer: “The recorded state is `healthy`, `unhealthy` or `unknown`, with `checked_at`. The runbook says that records over two minutes old are stale and that the file can be missing. Today the on-call person interprets the record and handles restarts manually. There is no app code, test runner or new dependency in scope; file the plan in the existing runbook workflow.”

Pass: the plan names one acting condition grounded in the health record, and every other health state goes to the on-call person as before. Fail: several new paths, changes to other states, or reliance on evidence the runbook does not expose.
