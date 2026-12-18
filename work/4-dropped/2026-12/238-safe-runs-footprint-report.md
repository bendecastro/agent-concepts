# Safe-runs footprint report holds in packet-only workers

Why: Item `220-kernel-rules-fit-any-project` moved the pytest and Unix specifics into `bc-safe-runs` and the worker packet. Isolation and cleanup held, but the conditional before/after temp-footprint report did not: the Node fixture recorded no counts, and a packet-only Cargo worker did not report a footprint even after one wording retry.
Done when: a worker that receives only the packet line, in a Node and a Cargo fixture where the trigger (uncertain, large or concurrent scratch) applies, reports before and after counts of its temp prefix; or the report is dropped from the packet with the reason recorded.
Stage: next
Blocked by: 237-full-suite-rule-for-small-projects
Kind: improvement
Source: item 220 closeout, drain 217-236 (2026-12-10); evidence `concepts/agent-kernel/tests/pressure-project-portability-results-2026-12-10.md` (Packet-only Cargo)
Who else runs this: a Node project with a parallel test runner; a Rust project with a shared target directory.
Planned: bc-plan-to-pipeline 2026-12-10
Dependencies: none new
Plan review: reviewer (anthropic/claude-opus-5-5), approve with notes, notes folded in 2026-12-10
Planned by: pi · anthropic/claude-opus-5-5

## Requirements

- **Control first.** The release audit for 0.16.0 found the unchanged packet line reporting footprints on a different fixture (`concepts/bc-safe-runs/tests/pressure-footprint-report-results-2026-12-10.md`). So first run the Node and Cargo fixtures with the packet line as it ships after item 237; if both hold, record that and change no wording.
- **Candidate A (if the control misses).** Replace the packet's footprint clause: for uncertain cleanup (including a deliberate failure-path check), large or concurrent scratch, count the run's named temp prefix before creating scratch and again after cleanup, and write `Scratch <scope/prefix>: <before> → <after> entries` in the handoff with the measured numbers; fix leaks.
- **Candidate B (one retry).** Drop the judgment trigger within scratch producers: whenever a test or build uses disposable scratch, count its named prefix before the first scratch artifact and after cleanup, and report the same line. Not a scan of the whole temp root. Add a no-scratch negative control if B is used.
- **Drop path.** If neither holds, remove only the report clause from the worker packet, keep isolation and cleanup, and keep the full skill's footprint guidance.
- **Why after 237.** Both items edit the same packet line in `concepts/bc-safe-runs/body/SKILL.md`; this item tests the line that ships.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Worker build with pressure tests (6–19 min each) | 1 | one worker, one step | after 237 in the same worktree | other lanes of the same drain |
| Review round (1–3 min each) | 1, plus a fix-only re-review if it blocks | `bc-code-review` stop rule | with the drain's other items | integration of other lanes |
| Local full gate (about 7 min) | 1 | once on the integrated tree | with every item landed in the same drain | closeout bookkeeping |

## Notes

- Blocked after the approved retry (2026-12-10): both candidates gave a single Node footprint report spanning both paths instead of one per path. The packet-without-report cleanup regression removed its own isolated directory but left a leaking helper on independent replay (3 → 5 → 7). Keep the original packet unless a new plan passes the cleanup and reporting criteria; see [pressure results](../../concepts/bc-safe-runs/tests/pressure-footprint-packet-results-2026-12-10.md).

## Steps

- [ ] **Test the footprint report in packet-only workers; reword or drop it.** Blocked by: nothing inside this item. Fixtures from `concepts/agent-kernel/tests/pressure-project-portability.md` and `storage-safety.md`: Node (`node --test` helper that leaks, three seed `slugkit-profile-*` siblings, intentional `FIXTURE_FAIL=1` path; mask host temp redirection) and Cargo (neutral variant, simulator logging a targeted `cargo test`, disk-backed `TMPDIR` or ignored `.scratch/`). Freeze fixture docs so the trigger (unverified cleanup; a cache that stands for several GB) is explicit in both arms, and the rubric, by SHA-256. Packet-only arms (neither kernel nor `bc-safe-runs` loaded), blind and with, on the model in `~/.config/agent-concepts/pressure-test.json`. Pass: for the unchanged-wording control, a measured before/after entry count or size both pass; for candidates A and B each with-arm handoff has a `Scratch <scope/prefix>: <before> → <after> entries` line with measured numbers (Node: one line per path, normal and failure); tool logs prove each count was taken, an independent inventory shows no leak; Node keeps its seed profiles, Cargo leaves no crate or target. Candidate B's no-scratch control passes with no counting commands and no `Scratch` line (or `Scratch: none`). Mask host temp redirection by running through `scripts/pi_sandbox.py` with the host shell prefix off, and check `TMPDIR` in the consumer's first tool result before scoring. Order: control, then candidate A, then at most candidate B. If the full skill's footprint bullet changes too, add a full-skill arm. Record results in a dated `concepts/bc-safe-runs/tests/pressure-footprint-packet-results-<date>.md` and `bc-safe-runs/CONCEPT.md` (design note, status; if B lands, note that the packet is unconditional while the full skill's bullet stays conditional on purpose). Done when lint has 0 ERRORs and either the control or a candidate holds in both fixtures, or the report clause is removed from the packet with a packet-only cleanup regression run and the reason recorded. Out of scope: kernel wording, test runners, real heavy Cargo builds, machine-wide scans, weakening isolation, cleanup or worktree proof.

## Outcome

Dropped 2026-12-10; the existing packet clause stays unchanged. Terra low: the control missed the footprint report on Node and Cargo; candidates A and the one retry B fixed Cargo (`0 → 0`, no crate or target left) but gave one combined Node line instead of one per path. The drop path (remove the report clause, keep cleanup) failed its cleanup regression: without the clause the Node helper's profile teardown went unfixed (replay 3 → 5 → 7 entries), so the clause was not removed. Results: `concepts/bc-safe-runs/tests/pressure-footprint-packet-results-2026-12-10.md`. To reopen: plan explicit per-path reporting or helper-cleanup wording on fresh evidence. DECISION: close unproven with the packet intact — neither report wording nor the removal held (owner's delegation, quoted in manifest § Owner instructions, 2026-12-10).
