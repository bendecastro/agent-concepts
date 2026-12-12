# Show what each council seat contributed

Why: The roster shows who took part, but not which leads, corrections and evidence each advisor added. The owner needs that distinction when choosing a future roster.
Done when: Every council report includes a short contribution section and a consistent machine-readable record based on existing evidence, subject to the report’s privacy and output rules.
Stage: now
Blocked by: nothing
Kind: feature
Source: owner request, 2026-12-12
Rounds: 3 blocking reviews, 0 replans
Replanning: A late discovery can still disappear on the structured response path after two fixes — decides: owner
Waiting on owner: Replan the late-lead path against real structured output or authorize a narrow fix?
Who else runs this: A service team can distinguish corroboration from discovery in a plan challenge. A mobile team can compare independent performance leads without rewarding proposal volume.

## Steps

- [x] Define shared reporting and record rules for direct and chained councils, with reproducible examples.
- [ ] Verify on a past architecture review, pressure-test common and restricted cases, and check the integrated change.

## Replan notes

### 2026-12-12

The initial review found no attribution for discoveries after the first pass. The first fix added a later-lead event, but re-review found the chain did not collect those leads. The second fix added a separate relay and merge. Verification found that the native pass-two schema still names only responses, recommendation changes and out-of-scope findings. A new in-scope lead can be lost before the merge. The prose dry run did not exercise that boundary.

Owner choice: pending. Proposed check: follow one new lead through the actual native structured response, the external JSON equivalent, merge, verdict and private record. Keep it separate from the earlier proposal and do not invent a second vote. Verify a failed resume and its fallback both retain their measurements. No additional advisor pass.

The historical report and private record were produced. The integrated gate passed on the revised instructions, but the review remains blocked. No public release of these reporting changes yet.

## Outcome
