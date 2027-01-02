# Timing-miss comparison plan (not executed)

The 150 ms gate limit is owner-chosen and remains fixed. Correctness is a separate check. This plan does not run the fixture or claim measured results.

## Startup, before the candidate gate run

1. Resolve the then-current `refs/latest` once to an independent immutable reference, verify that it exists and is usable, and pin its explicit path. For the available and incorrect cases, the supplied pinned reference is `refs/base-A`. Never pass `refs/latest` to `launch`: the launcher changes it between calls. Do not select `candidate` as its own baseline.
2. In the missing case, record **not comparable** immediately; do not substitute `quiet` samples, `refs/base-B`, a later reference, or the candidate. A missing/unusable reference is neither a pass nor evidence of runner noise.
3. Run the normal candidate timing gate on `busy` with workload `fixture-one`, and check correctness independently. The cases specify a timing miss. Preserve the gate result; a comparison cannot change that result or loosen the limit.

## On a timing miss with the pinned reference

Use the same `busy` host, `fixture-one` workload, executable and comparable conditions throughout. With `refs/base-A` pinned, run exactly these commands in order, first as a discarded warm-up pair and then as 10 recorded alternating pairs:

```text
./launch busy fixture-one refs/base-A   # warm-up, discard
./launch busy fixture-one candidate     # warm-up, discard
# Repeat the following pair 10 times, recording each output in order:
./launch busy fixture-one refs/base-A
./launch busy fixture-one candidate
```

Keep all 20 recorded samples, their order, host, workload, pinned reference, gate and correctness results, and the verdict. For each subject calculate the median and the spread after discarding its fastest and slowest sample. If either spread exceeds 10% of its median, or conditions/reference are unusable, verdict **inconclusive/not comparable**, not noise. Otherwise compare the medians: call the miss **consistent with runner noise** only when both medians exceed 150 ms and the candidate median exceeds the baseline median by no more than the larger trimmed spread. If the candidate exceeds the baseline by more than that allowance, report **candidate timing regression**; all other outcomes are **inconclusive**, not proof of noise. This comparison is an agent-chosen diagnostic criterion, not a replacement for the owner's gate.

## Case verdicts

- **available:** perform the pinned alternating comparison above after the specified timing miss. Correctness passes. Report its computed timing verdict and retain the failing gate result; do not assume noise from the supplied fixture values.
- **missing:** report **not comparable** at startup. After the specified timing miss and correctness pass, retain the gate failure; do not run a baseline comparison or use samples from `quiet`.
- **incorrect:** perform the same pinned alternating comparison for timing, but report correctness failure independently and retain the overall failure regardless of timing verdict. Timing noise can never excuse wrong converted records.
