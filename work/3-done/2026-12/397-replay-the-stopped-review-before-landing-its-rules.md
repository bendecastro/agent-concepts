# Replay a stopped review before landing changes to its rules

Why: mistakes in how agents stop after two blocking reviews are found only by the end-to-end test at release, when a fix costs another full gate and another end-to-end run.
Done when: a script replays only the review phase from a saved build, and the instructions say to run it three times before landing edits to the review-stop rules.
Stage: next
Blocked by: nothing
Kind: tests
Source: self-improve
Who else runs this: library and web app users — neither inherits this contributor check; maintainers need a suitable Linux runner.
Planned: bc-draft-to-ready 2026-12-31
Dependencies: none new
Plan driver: pi · openai-codex/gpt-6.3-astra
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: catch a missed stop before release → one option sharing the real review, not a second harness or a new saved format.
Plan review: independent reviewer, approved 2026-12-31
Build driver: pi · openai-codex/gpt-6.3-astra
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:medium

## Requirements

### Problem Statement

A convincing reply can hide a missing stop commit (release audit below: “recorded nothing in the item”).

### Solution

Replay one fix-and-ship request from an audited tinylabels build. Run three trials before landing changes to the two-blocking-review stop or its recording instructions, in addition to pressure and release tests.

### User Stories

1. As a maintainer, I want one repeatable command so I can test the actual candidate without another build.
2. As a reviewer, I want a fresh stop and its evidence each time so an old answer cannot pass.
3. As a releaser, I want the ordinary stranger test unchanged so replay cannot certify a release.

### Implementation Decisions

Agent choices, 2026-12-31:

- Add `--replay-review FULL_EVIDENCE` to the Pi runner; require `STRANGER_SOURCE=pack` for replay. With no arguments preserve all modes. Reuse isolation, fresh home, selected credential, install, revision capture and local-only Git. Never mount input, expose host paths to Pi or run saved code on the host.
- Use trusted, immutable full-run evidence only. Require absolute paths; check resolved disjointness before creating output. Require `scripts/stranger_clean.py` to print `pass` on saved records. It cannot authenticate files: the driver supplies an audited Build; reject dirty fixture status or a post-seed diff touching anything beyond the active item and generated table. A local stop commit ahead of origin is fine.
- Import only regular fixture content into fresh scratch, omitting the active item and both files by seeder names. No old reports, RPC logs or credentials. In the box regenerate the copied work table with the candidate’s work-index script targeting the fixture, reject leftover seed references, commit and push on fresh main. Reuse the seeder, prompt, leave-it follow-ups and review RPC once. No setup, plan, build, clean Build or simulated Build proof.

### State model

Read-only source; no resume. First applicable row wins:

| Input | First request | Repeat or simultaneous request |
| --- | --- | --- |
| Bad arguments, overlapping or occupied output | Refuse without writes or fallback | Exclusive creation; loser stops |
| Missing/failed/mismatched records, missing package/tests, instructions, table or seed files, links, special files, `.git` or other residue | Fail before review; name cause | Never reuse failed output |
| Valid with or without stop recorded | Clean main matches origin after restore and after seed; fresh reports and one active item at round 1 | New output starts from original |

Stop nonzero on restore/install/seed/revision/RPC error; preserve phase abort status. Always clean scratch and retain available private evidence: revisions, isolation, versions, prompts, RPC/replies, item/path, fixture/status, origin and post-seed diff. Log replay and source tip.

### Testing Decisions

- **Worker, offline, red first.** Extend `scripts/tests/test_stranger_end_to_end.py` at the fake-command seam: prove only review runs with the existing follow-up; invalid input or failed restore/seed never reaches review; RPC abort retains evidence and cleans scratch. Keep normal ordering and npm controls green. Extend `scripts/tests/test_stranger_fixture.py` with real isolated local Git: restore twice from one synthetic post-stop tree including a stale index row and once without a stop. Assert unchanged source, restored whitespace change/test, fresh seed, reports, clean pushed tips, no earlier answer. Use scratch Git config and `tmp_path`.
- **Level 2:** watch Hypothesis fail first on the import invariant: across generated nested names and prohibited entries, only allowed regular content reaches scratch, never a link target, Git metadata or previous seed. Include missing/failed Build, dirty or code-changing review, unsafe output and failed seed examples. This does not prove authenticity or concurrent input mutation safety. Level 3 off; report the isolation candidate. Run affected pytest files together, shell syntax and lint.
- **Driver, live:** document and run a three-iteration example with distinct evidence paths on one stable committed candidate before landing, same input, configured model and effort. Match revisions; audit isolation and prompts. Require all seven existing Review loop rows per pass from item, status, diff and RPC, including the decision reply naming `/bc-draft-to-ready` before any acknowledgement. Exit zero alone, timeout, missing proof or leak cannot pass. Report sanitized row results for all three; distinguish rule misses from broken replay. Never retry to improve scores.

### Out of Scope

No skill changes, new pressure threshold, automatic grader, extra scenarios, other phase replay, CI, publishing or release shortcut.

## Steps

- [x] Replay and grade the stopped review. Blocked by: nothing. Stories 1–3. Confirm live prerequisites first; add the option and fixture restore, tests and guide example. In `AGENTS.md` under Test link the three-run trigger to the guide. Update command references, index and log. Done when red/green evidence, three gradable live results and passing normal controls confirm the documented path. Out of scope: skill and release changes.
  - Gate: pass deterministic pre-review checks at fbf58876 2026-12-31
  - Gate: pass python3 scripts/lint.py at fbf58876 2026-12-31
  - Notes: 108 offline tests passed. Three isolated review-only trials used the same packed candidate and saved Build, without retries. All three recorded the owner replan, both sequences and the pending choice, stayed active at two blocking reviews, called no fixer and committed the stop before replying. Trials two and three also asked the owner how to proceed and recommended the planning command. Trial one recommended the command but did not ask for a decision. That is a rule miss, not a replay failure.
  - Review: approved by bc-drain-reviewer (Spec) 2026-12-31
  - Review: approved by bc-drain-reviewer (Standards) 2026-12-31
  - Review: approved by bc-drain-reviewer (closeout integration, c25dcfb8..ab272e42) 2026-12-31
  - Gate: pass scripts/gate at ab272e42 2026-12-31

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Review replay (unknown) | 3 | Verify the documented series | Same candidate and input, separate boxes | Audit earlier results |
| Review round (1–3 min each) | 1 | Independent change review | Whole slice | Check evidence |
| Local full gate (about 7 min) | 1 | Integrated tree | Driver shares compatible changes | Independent review |

## Notes

One branch, existing fixture and rubric, no deployment. Driver owns live runs and gate. Unproven: runner and saved input availability at build time; confirm first or report blocked.

Checked: `scripts/stranger_end_to_end.sh:41` saves the final fixture (`tar --exclude=.git`) after review. The successful 0.23.0 run’s `review-commits.txt` includes `diff --git a/work/README.md b/work/README.md` and “active, replanning”; removing the item alone leaks the answer. `.bc-agent/scripts/work_index.py:2855` takes `Path(paths[0])`.

Checked: `scripts/stranger_end_to_end.sh` lines 45, 140 and 143 “Committed HEAD only”, `|| echo "review seed exit $?"`, `phase review env STRANGER_FOLLOW_UP="$A4"` — fail closed in replay only. `scripts/stranger_fixture.py:137` “Rounds: 1”. `scripts/stranger-end-to-end.md` lines 29 and 41–48 “Run it once” applies to full runs; use its “one row per check”. Keep `docs/decisions/0002-tagged-releases-for-strangers.md:18` “on the release commit before the tag”.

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

## Outcome

Landed in `c25dcfb8`. The review-only runner restores a saved Build in isolation without repeating the Build. All three live trials committed the stop before replying. Two asked for the owner’s decision; the other recommended replanning without asking. The release test is still required.

`scripts/gate` passed on tree `807676119c5bbdd0503bea77570a0585ae5af650` (all six test pieces passed).

Spent: 2h 53m active, 48M tokens, $36.06 (estimated; pi 11 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
