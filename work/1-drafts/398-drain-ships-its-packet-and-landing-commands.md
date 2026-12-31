# A drain gets its packet and landing commands with the skill

Why: every drain writes its own scripts for review packets and landing, and one run's version skipped the check that lets a working copy be deleted.
Done when: the drain skill ships one command that freezes a review packet and one that lands it, and the landing command stops at the first refusal.
Stage: unscheduled
Blocked by: nothing
Kind: concept
Source: self-improve

## Steps

- [ ] needs planning

## What happened

Observed 2026-12-31 on one project's drain of 29 to 31 December (session log and run folder on the owner's machine).

- 10 of 42 drain run folders hold a hand-written landing script. The last four of that project (20, 27, 28 and 29 December) also hold a script for review packets; the one of 29 December is the one of 28 December with new paths.
- `concepts/bc-ready-to-done/body/scripts/` ships only `publish-check.py` and `release-landed-copy.py`.
- That run's landing scripts protected the checkout with phase `mutation` and reopened it with `"proof":"exact"` without running the copy check. None of its 228 protect records uses the phase `landing` that `checkout-coordination.md` step 4 asks for.
- Result: 59 old working copies stayed on the machine, and the late cleanup took an hour.
- 30 December, 23:03: seven refusals of the checkout guard were printed while the script as a whole reported success.
- A reader of the log counted about 430 calls to such scripts (packets, landing and bookkeeping together; not counted again).
- Which of the other nine folders skipped the check as well: not known.

## Proposal

The owner approved this on 2026-12-31. Ship two commands with the drain skill: one freezes a review packet; one lands it (protect, apply, commit, record, copy check, reopen) and stops at the first refusal.

- Would have prevented: the skipped copy check and the refusals hidden behind a success.
- Would not have prevented: copies kept for another reason, such as a builder checkout that changed after its review.
- Cost: not known. It touches the checkout guard's evidence format, so it needs tests against real Git repositories.

## Already there

- `checkout-coordination.md`, step 4: protect with `landing`, apply, commit, `record`, prove the exact landed copy, then `reopen`. The rule was there and the hand-written script did not follow it.
- `release-landed-copy.py`: the copy check, for one copy.
- `388-one-command-clears-landed-drain-copies`: clears up afterwards. It does not stop the skipping. Both touch the same scripts folder.

Full report: the private reflection of 2026-12-31 on the Launcher and popup drain, proposal 1.

## Outcome
