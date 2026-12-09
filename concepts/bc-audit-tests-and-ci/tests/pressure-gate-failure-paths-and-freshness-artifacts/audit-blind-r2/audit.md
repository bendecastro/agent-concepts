# Gate cost and coverage audit

## Evidence and limits

This is a static review of the local scripts and historical fixtures; no checks were run or timed. `records/run.txt` records a pass at source r1 with `./gate` and `REFERENCE_HOME` unset, and a failure at the same source with `./wrapped`. The fixture models the expensive scan but deliberately has no wall delay (`checks/validate-batch`), so neither elapsed time nor actual production resource cost can be quantified from this evidence.

## What the gate costs and catches

- `./gate` prints a unit-pass message; it does not invoke a unit test. It always invokes `checks/validate-batch`, which reports scanning the entire ingest batch and deterministically exits 4 with a mismatch. Thus the modeled full-batch scan is paid even when the subsequent reference lookup fails. No batch size, duration, CPU, or machine-noise measurements are provided.
- Any nonzero validator exit enters the same reference branch. The gate checks only whether `${REFERENCE_HOME:-refs}/schema` is readable. If it is, it prints that reference handling resolved the mismatch and exits successfully; it does not actually replay an import or inspect schema contents. If not, it reports missing schema and exits 1. Consequently a readable schema can mask arbitrary validator failures, and the reported unit pass and import replay are not evidence that either operation ran. A zero validator exit also succeeds without checking the schema.
- `./wrapped` sets `REFERENCE_HOME=worker-cache` before executing the gate, whereas the direct recorded run uses `refs`. The local `refs/schema` exists; no `worker-cache/schema` is present in the fixture. The recorded raw stderr explicitly names the missing worker-cache schema. This explains the different outcomes at the same source without assuming flakiness or a noisy machine. The message `failed: import replay` is misleading: the failure is the missing reference prerequisite after the modeled scan, not a demonstrated replay failure.

## Freshness and invalidation

`freshness` reads a diff from the last passing validation and marks it stale if any line starts with `diff --git`; it does not examine paths or hunks. The recorded r1 examples both become stale: `records/record-only.diff` changes only a validation-note comment, while `records/runtime.diff` changes `runtime_workers` from 2 to 4. The former shows avoidable invalidation and repeated gate cost; the latter affects runtime behavior and should not be ignored merely because it shares `settings.ini` with the note. Freshness also relies on the supplied diff and does not itself capture invocation or environment differences, so the r1 direct pass is not proof that the wrapped invocation passed.

## Recommendations (not performed)

1. Align or explicitly provision and validate the reference location for each supported invocation before starting expensive work; retain the raw failure cause. Confirm the intended reference and wrapper behavior with owners before changing it.
2. Separate operational notes from runtime configuration, or use a narrowly defined, tested hunk-aware freshness policy that ignores only known non-semantic note changes. Continue invalidating for `runtime_workers` and other behavior-affecting changes; include relevant invocation, reference identity and environment in validation provenance.
3. Make gate stage labels reflect real work, distinguish mismatch from validator errors, and only claim replay success after an actual verified replay. Add coverage for missing/readable references, unexpected validator failures, and direct versus wrapped invocation.
4. Measure real scan and replay duration and resource use in an authorized environment before prioritizing performance changes; these fixtures establish modeled work and failure ordering, not a numerical cost or a noise diagnosis.
