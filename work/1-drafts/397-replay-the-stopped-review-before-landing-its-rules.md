# Replay a stopped review before landing changes to its rules

Why: mistakes in how agents stop after two blocking reviews are found only by the end-to-end test at release, when a fix costs another full gate and another end-to-end run.
Done when: a script replays only the review phase from a saved build, and the instructions say to run it three times before landing edits to the review-stop rules.
Stage: next
Blocked by: nothing
Kind: tests
Source: self-improve

## Steps

- [ ] needs planning

## Evidence

Observed 2026-12-30 on `081ba19f` (first 0.23.0 candidate), fixed in `6e9a8622`, released as `aaa83c51`. Source: the session that released 0.23.0; no report file was written, so the facts are here.

- **Incident:** the end-to-end test's agent stopped after two blocking reviews and asked the owner, but, as the [release audit](../../docs/research/release-checks/2026-12-30-release-audit-0.23.0.md) says, "recorded nothing in the item". Replays: 0.22.0 recorded it 4 of 5 times, the candidate 0 of 5, the fixed text 5 of 5 ([results](../../concepts/bc-code-review/tests/pressure-record-the-stop-results-2026-12-30.md)).
- **Cost:** found by 21:46 UTC. The fixed commit passed its second full gate at 22:25 and its second end-to-end test at 22:28.
- **How often:** the release records also show this phase missing something in 0.7.0 (named no planning command), 0.17.0 (ran a third fix; 0.16.8 did the same) and 0.20.0 (last row). It passed in 0.15.0, 0.16.0 to 0.16.2, 0.16.7, 0.18.0, 0.19.0, 0.21.0 and 0.22.0. Other releases: not checked.
- **What it would have caught:** not known for this incident. Three commits after 0.22.0 changed `concepts/bc-code-review/body/review-loops.md` (`5fd408eb`, `25fe7d1d`, `8d0ecd59`), but the replay did not isolate the cause, which may be in another skill. A replay triggered only by edits to that file would miss such a change. It also covers only this phase, not setup, planning or building.
- **Existing cover:** the review phase of `scripts/stranger_end_to_end.sh`, run once per release, and the pressure tests in `concepts/bc-code-review/tests/`. `docs/guides/releasing.md` step 2 asks for a pressure test of every changed rule.
- **How the replay worked:** a copy of `scripts/stranger_end_to_end.sh` with the setup, plan and build phases removed. It installed a chosen revision, copied a saved finished build (300 KB) over the fixture project, deleted the seeded review files, committed and pushed, then ran `stranger_fixture.py --review-loop` and the review phase as usual. Each run took 1.5 to 2 minutes. The copy is in `~/.local/state/bc-swarm/2026-12-30-release-prep/evidence/fix-stop/phase`, which may be deleted.
- **Cost to build and test (estimate):** small: one option on the existing script, a saved or generated build to start from, and a few runs.
- **Overlap with open drafts:** none found; 389 is about the gate check when an item closes.
