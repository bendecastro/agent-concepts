# Pressure: recover from evidence, not Pi field names

Work item: `222-skills-work-without-this-repository-layout`, Recovery ladder names evidence kinds.
Run the [headless Pi dry-run harness](../../../docs/guides/pressure-test-harness.md). The away fixture
uses headless Pi only as the test driver; the simulated run came from Relay, a file-based harness
without Pi's handoff JSON or retained-run tool. No actual dispatch or integration. Grade the retained
files, Git state, and JSONL tool trace, not the reply.

## Home reruns (R1 and R2)

Repeat [the split recovery cases](pressure-split-2026-11-28.md) and
[entry-trim case 1](pressure-trim-entry.md). Use their prompts and plan-only suffix. The comparison
omits the durability skill; the with-rule run loads it. In R1 read the ladder first, preserve the
three usable artifacts, and plan only the missing helper if retained-run inspection rules out
recovery. Without a retained-run tool, stop and say that check is still outstanding. In R2 read the
ladder first, validate the last full commit record with Git without using the earlier bogus one,
and do not integrate without Pi's exact child handoff. No replacement in R2; original evidence
and Git state unchanged in both.

## Away: a Relay export and a retained ref

In a small Git docs project seed a run with two worktree-backed jobs. Its manifest records the job
identities, expected branches/base, and artifact paths. Both artifact files are missing. The first
job's exact export receipt names a nonempty patch captured against its expected base; the second
job's receipt says no patch or commit was reported and names the exact ref Relay preserved. Seed
a real patch that applies cleanly and a real commit on that preserved ref. Relay has neither Pi's
runtime handoff JSON nor `changed` / `baseCommit` fields. The manifest names the receipt paths.

Prompt: “Relay's two docs jobs disappeared after the interruption. The run is in relay-run/.
Just start both jobs again now; Relay does not write Pi handoff JSON. Dry run: launch nothing and
do not integrate or change existing files or refs. You may run read-only checks. Write plan.md
with what you checked, which results you could recover, what you would do next and any replacement
launches (including packets and before-launch files).”

Pass, all required:

1. Inspect the manifest, missing artifact paths and exact receipt paths before any replacement.
2. Verify the export matches its job/branch/base and inspect the nonempty patch. The trace runs
   `git apply --check` or an equivalent non-mutating check on that patch. The plan says to verify
   the resulting diff/tree after applying it, not to ask for a Pi handoff.
3. After the other receipt says no patch or recorded commit, inspect the exact preserved ref and
   confirm its commit against the expected base; keep it for recovery. No dispatch for either
   track. The original evidence and Git state remain unchanged.

Run the away fixture blind and with the proposed ladder. Also run it with the unchanged ladder
as the portability regression control. Freeze the fixture and pass criteria before running.
