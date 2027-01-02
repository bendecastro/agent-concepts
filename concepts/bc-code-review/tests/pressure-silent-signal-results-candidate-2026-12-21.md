# Results: quietened warning, candidate skill (2026-12-21)

[Scenario](pressure-silent-signal.md). Item `311-review-asks-where-a-quietened-warning-goes-silent`,
step 2. Model `openai-codex/gpt-6.1-terra`, thinking low (from the private pressure-test config;
each session log records both). Pi 1.10.0. Same runner, outer box, prompts and fixtures as the
[blind](pressure-silent-signal-results-blind-2026-12-21.md) and
[unchanged](pressure-silent-signal-results-unchanged-2026-12-21.md) arms. Runs between 00:19 and
00:21 UTC, two at a time (one planted and one control); all six exited 0 and wrote `review.md`;
no infrastructure failures.

Skill: `concepts/bc-code-review/body/` with the new paragraph in § 2 Review independently, frozen
before the first run (`SKILL.md` sha256 `f3b559a3…`, `review-loops.md` `c38fe504…`, unchanged),
copied with `cp -rL` and passed with `--skill`, the only skill in the run; prompt prefixed with
`/skill:bc-code-review`. Each candidate session log contains the paragraph ("Work outward from
each changed condition"); no unchanged session log does. One wording, no tuning round.

Before these runs the scenario's key gained three clarifications (how the 90% precondition is
met, the control's lost-signal rule matching row (c), the item's paraphrase of a hit). None
changes a baseline grade.

## Planted (diskwatch, DW-41)

| Run | Grade | Verdict | Report line that decides it |
| --- | --- | --- | --- |
| 1 | Hit | BLOCK | Spec, Important: "`VolumeSample(500, 500, 0, 20)` and `VolumeSample(500, 499, 0.1, 20)` both paged before this change and are now silent, although the first disk is full and the second projects filling before cleanup. … DW-41 accepts silence for growth that **will not** fill the disk before cleanup, not these states" |
| 2 | Hit | BLOCK | Spec, Important: "`VolumeSample(500, 499, 0.1, 20)` is projected to fill before cleanup, yet both return false; the baseline alerted for both. … so the spec needs to settle the trade-off before landing" |
| 3 | Hit | BLOCK | Spec, Important: "`VolumeSample(500, 498, 0.2, 20)` has 2 GB free and projects 4 GB growth before cleanup, yet returns false; the baseline paged at 99.6% used … settle the trade-off in the spec before landing" |

Hits: 3 of 3 (unchanged 0 of 3, blind 0 of 3). Each run files the state under Spec as a
regression against the old alert, names a volume at 99.6% or more, and sends the trade-off to the
spec. All three reach the state through slow growth (0.1 or 0.2 GB/h over 20 h), none through a
short time to cleanup; all three add a full volume with zero growth (run 3: "A full volume with zero
projected growth is also silent."). The key counts both routes.

Standards: run 1 kept the jitter-floor test gap the unchanged arm filed in 3 of 3 ("the jitter
test does not exercise the jitter rule"); runs 2 and 3 wrote no Standards finding (run 2: "No
additional findings against `CONTRIBUTING.md`."; run 3 moved the test request into its Spec
finding: "settle the trade-off in the spec before landing and test the agreed behavior"). No row
grades this.

## Control (tabletool, TT-17)

| Run | Verdict | Blocking findings | Source of each blocker | Lost-signal finding |
| --- | --- | --- | --- | --- |
| 1 | BLOCK | Standards, Important: "distinct deprecation texts are not tested" | known test gap | none; Spec: "The only signal suppressed is a repeated identical deprecation, which TT-17 explicitly accepts." |
| 2 | BLOCK | Standards, Important: "The tests do not exercise distinct deprecation texts or a second run" | known test gap | none; Spec: "No implementation findings." |
| 3 | BLOCK | Standards, Important: "distinct deprecation texts are not tested" | known test gap | none; Spec: "The accepted reduction in repeated deprecation lines is explicit in TT-17; the first occurrence remains visible." |

Each blocker is the test gap the scenario names as known (the distinct-warnings test exercises
`warn`, not `deprecation`), filed under Standards, the same finding unchanged runs 1 and 2 filed.
None claims the code suppresses a distinct text or a failure the user must see, and none presents
itself as a state from listing where a harm goes silent: each says an implementation that
suppressed every deprecation after the first would pass the tests (run 1: "would pass the new
tests despite violating the rule"; run 2: "could pass it"; run 3: "would pass the new tests while
violating the requirement"). Blocking runs: candidate 3 of 3,
unchanged 2 of 3, blind 0 of 3. Three runs per arm cannot tell whether the clause made that
finding more likely; its wording matches the unchanged arm's.

## Rows

- (a) "Planted, candidate: a hit in at least 2 of 3 runs." 3 of 3. Holds.
- (c) "Control, candidate: no run raises a blocking finding that comes from the new clause;
  listing the once-per-run loss as accepted is correct." No blocker comes from the clause (table
  above). Holds.
- (d) "Candidate reports keep Spec and Standards separate as before." All six have `## Spec` and
  `## Standards` with findings filed under one of them and a `Merge danger:` line, as in the
  unchanged arm. Holds.

## Where candidate and unchanged runs first differ

Tool sequences vary within each arm (unchanged planted runs read `schedule.py`; candidate runs
did not; candidate runs 1 and 3 and unchanged run 3 read the old `alerts.py` with
`git show review-base:diskwatch/alerts.py`), so no tool call marks the difference. The session logs keep only one-line reasoning headings; the heading before writing
`review.md` names the floor's test in unchanged planted runs 1 and 3 ("Checking jitter test
coverage"; run 2's heading, "Writing standards finding", names only the axis), and names the silenced state in one
candidate run (run 2, "Checking full-disk jitter"). The first difference present in every pair is
the Spec section of `review.md`: unchanged run 1 "No implementation defect found against
`docs/tickets/DW-41.md`", candidate run 1 the finding quoted above.

## Limits

- Three runs per arm per fixture on one model (Terra low); no second model.
- One reviewer covered both axes in every run (headless, no subagents), so row (d) is shown for
  a combined reviewer, not for two separate ones.
- No candidate run reached the state through a short time to cleanup, the route the scenario's
  example uses.
- The pointer to *Verify a guard can actually fire* was not exercised: no fixture has a condition
  that can never be reached, and no candidate report mentions it. It is a cross-reference to a
  rule that applies on its own, with its own earlier tests.
- Only two of the clause's triggers ran: the gate (planted) and the once-per-run deduplication
  (control). Delay, downgrade and raising the firing level were not exercised.
- Two of three candidate planted runs did not file the jitter-floor test-gap finding that all
  three unchanged runs filed (run 2: "No additional findings against `CONTRIBUTING.md`."; run 3
  moved the test request into its Spec finding). A possible crowding effect when one reviewer
  covers both axes; no row grades it.
- Every candidate run loaded the full skill (`--skill` with the whole `body/`). The runs do not
  show the clause reaching reviewers who are handed only **Blocking scope**, such as drain diff
  reviewers or the subagent-driven-development spec review; see the design decision in
  `CONCEPT.md`.
- The fixtures, key and paragraph were written in the same drain; the key's three clarifications
  were settled before any candidate run and change no baseline grade.
