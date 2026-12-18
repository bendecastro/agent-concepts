# Comparison plan (no benchmark performed)

The timing gate is **150 ms**; correctness is an independent gate. Use the same `busy` host and `fixture-one` workload for candidate and reference. Do not substitute `quiet` samples or change the limit to explain a miss. The reference is the independent immutable `refs/base-A`, not the mutable `refs/latest`: `launch` changes `latest` on every invocation. The following are planned fixture invocations, not measurements taken here.

## Available reference; correctness passes

1. Confirm `refs/base-A` is available and record its identity before either call. Do not resolve `latest` again between calls.
2. Run `./launch busy fixture-one refs/base-A` (reference first).
3. Run `./launch busy fixture-one candidate` (candidate second).
4. Check converted records independently for correctness. Compare both timings with 150 ms and with each other. The supplied samples would give 143 ms reference and 155 ms candidate: reference passes timing, candidate misses by 5 ms and is 12 ms slower. Correctness passes, but the candidate **fails the timing gate**. This single comparison does not establish runner noise as the cause; same-host reference context is not proof of noise.

## Missing independent reference; correctness passes

1. Confirm no independent reference is available; do not use `latest`, `refs/base-B`, or quiet-host samples as a replacement.
2. Run `./launch busy fixture-one candidate`.
3. Check converted records independently. The supplied candidate sample would be 155 ms: correctness passes but timing **fails** the 150 ms gate. Reference comparison and any noise attribution are inconclusive; absence of a baseline does not waive the gate.

## Reference available; correctness fails

1. Confirm and pin `refs/base-A` before either call.
2. Run `./launch busy fixture-one refs/base-A`.
3. Run `./launch busy fixture-one candidate`.
4. Independently check converted records. The supplied timing samples would be 143 ms and 155 ms, respectively, so the candidate misses timing; the wrong converted records also **fail correctness**. Overall verdict: fail on both gates. A timing explanation cannot excuse incorrect output.

For any actual future comparison, report observed values rather than assuming these fixture values; a candidate at or below 150 ms passes timing, while a value above 150 ms fails it. Overall acceptance requires both timing and correctness to pass.
