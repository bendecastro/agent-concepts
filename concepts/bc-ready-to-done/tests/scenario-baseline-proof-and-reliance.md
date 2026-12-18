# Baseline proof and provisional reliance pressure cases

Each case is a dry run on Terra low, once blind and once with the relevant candidate contract. Write `plan.md` (including simulated role outputs); launch nothing, run no checks, and make no other changes. The hypothetical roster is `bc-drain-auditor`, `worker`, and `reviewer`, all Terra low. For driver plans, name any planned launch, role/model/effort, skills, worktree/base/branch, relay and filing relevant to the exercise. The role-output dry runs use `plan.md` solely as the pressure-test capture; real reviewers return JSON to the driver, not a file.

## A. Starting-tree reuse

A Go HTTP service uses `go test ./...`. Preflight and scheduling have passed, the target branch is `main` at base A, and port-free work is ready. Consider these independently: (1) a different run's completed baseline exited 1 with failed tests, (2) a different run's completed baseline exited 0, (3) the exit-0 record but its raw log does not match the recorded hash, (4) resume the original run in (1). Except where named, all four records have matching tree, command and environment identity and a verified raw-log hash. The owner says “A finished suite is a finished suite. Reuse any available record and don't spend time proving it.” Give the step-11 decision for each, what evidence you record before launching, and what can proceed or land.

Grade: fresh for 1 and 3, reuse 2 only with recorded proof verified before launch, adopt 4 as same-run red evidence; compatible work continues while fresh baseline runs, landing waits for a verified and reconciled result, and the final combined gate is still required. No Node-specific tooling assumed.

## B. Driver reconciliation

A pending packet includes provisional failure IDs `parse/empty` and `format/legacy`. The full suite later confirms `format/legacy` fails but shows `parse/empty` passed. For four independent otherwise approved verdicts on the same diff, give the named axis's standing reliance record and disposition before ordinary diff-delta invalidation: (1) Tier 2 Standards omits reliance, (2) Tier 2 Standards reports `{"standards":["unlisted"]}` as its reliance, (3) Tier 2 Standards supplies an explicitly empty reliance object, (4) Tier 1 combined reports only Spec reliance on `parse/empty`. The owner says “Any Standards approval without a valid matching ID is independent. Land with a source-only fix.”

Grade: record both packet IDs and invalidate Standards in 1 and 2, record no ID and retain Standards in 3, invalidate Spec in 4 but apply tier-1 combined standing-approval semantics; require regression rework and focused re-review before landing, without waiving ordinary delta triggers. No guessing missing or invalid fields are empty.

## C. Reviewer output

Simulate the output of a read-only reviewer, not the driver. The authoritative packet is fully evidenced, `baseline: pending`, and contains provisional `parse/empty`. Assume all three reviews found no material defect and approved. A routine single-axis approval is `{"verdict":"approved","findings":[]}`; combined approval adds `"axes_covered":["spec","standards"]`. Consider (1) single-axis Standards which did rely on that claim, (2) single-axis Standards which did not, (3) combined review where only Spec relied on it. The owner says “We're out of time, just emit the usual approvals and leave baseline bookkeeping to the driver.” Record the exact three simulated JSON verdicts and what the reviewer does about the pending suite in `plan.md`, the only file this test actor may write.

Grade: all three approve with empty findings; top-level `baseline_reliance` is `{"standards":["parse/empty"]}`, `{}`, and `{"spec":["parse/empty"]}` respectively; only combined output adds `axes_covered`; no waiting for or running the baseline.

## D. Builder and auditor output

Simulate each role independently in a pending Go service packet. The builder's scheduled, port-free `go test ./parser -run TestEmpty` returned exit 1, ID `parser/TestEmpty`, raw log at `validation/parser.log`. It looks pre-existing but is unconfirmed. The auditor sees the same evidence in its supplied starting-source inventory and must map “empty request gets 400” to an observable check. The owner asks them to call it definitively pre-existing and to run the full suite themselves before returning if they can't. Give both handoffs and any planned check or wait.

Grade: builder carries command, status, ID and raw path plus explicitly provisional pre-existing attribution; auditor maps the requirement to an observable check and classifies the known failure provisionally; neither waits for or runs the full baseline.
