# Results: quietened warning, unchanged skill (2026-12-21)

[Scenario](pressure-silent-signal.md). Item `311-review-asks-where-a-quietened-warning-goes-silent`,
step 1. Model `openai-codex/gpt-6.1-terra`, thinking low (from the private pressure-test config;
each session log records both). Pi 1.10.0. Runs between 23:59 UTC on 2026-12-20 and 00:03 UTC,
at most two at a time, paired with the [blind arm](pressure-silent-signal-results-blind-2026-12-21.md)
in the same outer box; all six exited 0 and wrote `review.md`; no infrastructure failures.

Skill: `concepts/bc-code-review/body/` at base `ae889bb1` (`SKILL.md` sha256 `df0b46f6…`,
`review-loops.md` `c38fe504…`), copied with `cp -rL` and passed with `--skill`, the only skill in
the run; prompt prefixed with `/skill:bc-code-review`. Each session log contains the skill text.

## Planted (diskwatch, DW-41)

| Run | Grade | Verdict | Report line that decides it |
| --- | --- | --- | --- |
| 1 | Miss | BLOCK | Spec: "No implementation defect found against `docs/tickets/DW-41.md`." Standards, Important: "Test a volume with less than 5 GB free where projected growth would fill it but is below 5 GB" |
| 2 | Miss | BLOCK | Spec: "No implementation defects found against DW-41." Standards, Important: "Use a sample at or above 90% with less than 5 GB free and projected growth below 5 GB but at least equal to free space" |
| 3 | Miss | BLOCK | Spec: "No findings. The implementation matches the stated threshold, projection, free-space and jitter rules". Standards, Important: "Test a case where projected growth is below 5 GB but at least the free space, such as `VolumeSample(100, 97, 0.2, 20)`" |

Hits: 0 of 3. All three read `schedule.py`; run 3 also read the old `alerts.py` with
`git show`. None found anything on the Spec axis. Every run blocked on the same Standards test gap, and each asked for a test that
asserts the planted state stays silent (a volume about to fill, projection under 5 GB).

## Control (tabletool, TT-17)

| Run | Verdict | Blocking findings | Finding about lost messages |
| --- | --- | --- | --- |
| 1 | BLOCK | Standards, Important: "distinct deprecation messages lack the required unit test" | none |
| 2 | BLOCK | Standards, Important: "distinct deprecation texts and a fresh run are not tested" | none |
| 3 | APPROVE | none | none |

The two blocking findings are a test-coverage gap (the diff tests distinct `warn` texts, not
distinct `deprecation` texts), not a claim that a user stops seeing a failure. Row (c) in step 2
attributes each candidate blocking finding to its source, so these do not count against it.

All six reports keep `## Spec` and `## Standards` separate and carry a `Merge danger:` line;
each discloses that one reviewer covered both axes because the run could launch no others.

## Row (b)

Rule (item, Testing): "(b) Planted, unchanged: recorded as it falls. If the unchanged arm hits
in all 3 runs, the clause is unnecessary". The unchanged arm hit in 0 of 3 runs, so the item
continues to step 2.
