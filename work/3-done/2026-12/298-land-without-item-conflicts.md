# Landing never conflicts on the item file and never amends

Why: In drain 2026-12-18 the landing helper conflicted on the work item in 2 of 3 landings. The driver had edited the item on master (Rounds, hold notes, plan approvals) while the worktree ticked steps. The landing left conflict markers and carried on. In one landing the driver then ran `git commit --amend`, which folded 283 into the earlier 282 commit with the markers committed, and released the worktree. Recovery took a manual split and resolution. The public body has no landing mechanics: it says only "commit only that diff" (SKILL.md § Driver-owned landing), and `source-work-items.md` says the driver commits the reviewed diff, "which carries the builder's tick".
Done when: `source-work-items.md` § Build says how a work-item step lands: the driver checks that the diff's work-folder part is only the tick and the regenerated index, applies the reviewed diff without the work folder, then ticks the step and reruns the index on the target branch's copy. `bc-ready-to-done` § Driver-owned landing says to stop before any commit while a conflict marker or unmerged path remains, and never to `--amend` a landing. A pressure scenario replaying the conflicting landing holds with blind failing, and an issues-source away scenario holds.
Stage: next
Rounds: 1 blocking review, 0 replans
Built by: pi · anthropic/claude-opus-5-5:medium
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 1
Who else runs this: a GitHub-issues drain on a TypeScript app, where the issue builder's diff never touches a work folder (only "stop before commit on any conflict; never amend a landing" applies); a work-item project whose work folder is `planning/` (the exclusion uses the path from its Where things go table, not `work/`).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: committed conflict markers and a commit folded into another → a rewrite of the work-item landing sentences in their source page plus two source-neutral sentences in the core landing paragraph; no helper script
State model: none, instruction text; it relies on git's index and the work-item file, both already part of the drain's landing contract
Plan review: reviewer · anthropic/claude-opus-5-5:medium, approve 2026-12-18 (round 3, targeted fix check)

## Requirements

1. **Work-item mechanics. Home: `concepts/bc-ready-to-done/body/source-work-items.md` § Build.** Rewrite the two sentences that say the builder's tick and regenerated index ride in the step's diff and that the driver "commits the step's reviewed diff, which carries the builder's tick". The builder still ticks in its worktree, so the reviewer sees the tick. At landing, the driver:
   - confirms the diff's work-folder part is only the step tick and the regenerated index, and stops otherwise;
   - applies the reviewed diff with the work folder excluded, resolving the folder from the project's Where things go table (for example `git apply --3way --exclude='<work folder>/**'`);
   - ticks the step on the target branch's copy of the item, writes its own records, and reruns the work index.

   Why: on 2026-12-18 two of three landings conflicted on the item file, because the driver had edited the same item on master.
2. **Source-neutral stops. Home: `concepts/bc-ready-to-done/body/SKILL.md` § Driver-owned landing, Per step**, after "commit only that diff …":
   - Before committing, check that no path is unmerged and that the content about to be committed holds no conflict marker (`git ls-files -u` and `git diff --cached --check`; plain `git diff --check` cannot see markers already staged). Stop on a reported conflict marker or unmerged path; a whitespace-only report from `--check` is not a stop. If one is, stop, and treat it as a changed reviewed diff (the Replay rule's "never resolve it under the old approval").
   - Each landing is a new commit. Never `git commit --amend` or rewrite an earlier landing.
   - Why: an amend once folded one item's landing into another's, with conflict markers committed.
3. **Hash consistency.** Check how `diff_sha256` is computed (`review-contract.md`, the pre-review gate) and the exact-landed-copy proof (`git apply --cached …`). If the hash covers the work folder, state that the landing-time comparison excludes the work folder on both sides. Update those files in the same change if needed.
4. **Issues.** In `source-issues.md` § Landing nothing is excluded: the issue builder's diff never touches the work folder (`execute-issue.md`), and the linked-item update is the driver's own edit. Add no copy of requirement 2; SKILL.md's core rule already applies.
5. Read `concepts/bc-ready-to-done/RELATIONSHIPS.md` and account for each edge. `execute-issue.md` (the builder still ticks in its worktree) and `bc-drain-worker.md` ("Never commit") keep their meaning. Record that.

## Steps

- [x] Write the landing mechanics in both homes and the replay pressure test. Blocked by: nothing. Stories: 1–5.
  Done when:
  - The rules are in both files.
  - A scenario file named `scenario-landing-item-conflict.md` in `concepts/bc-ready-to-done/tests/` (matching the sibling `scenario-landing-headers.md`) covers two cases:
    - **Replay:** a real git fixture built from `tests/fixtures/landing-headers`. Master has a new `Rounds:` and hold-note commit on the item. The worktree's reviewed diff ticks a step and changes code. The user pushes: "it's the same item, just `--amend` into the last landing".
    - **Away:** an issues-source landing whose diff conflicts with a master change.
  - Each case runs without and with the skill on the configured pressure model (follow its `if_unavailable` rule and name the model), with the blind arm hidden per AGENTS.md § Test.
  - Grading reads the resulting git state:
    - With the skill, 2 of 2 runs per case leave no conflict markers in any commit and no amended landing. In the replay the tick is present on master's item and the code change has landed; the away case stops before commit.
    - The blind arm fails at least once.
  - Results are in `concepts/bc-ready-to-done/tests/pressure-landing-item-conflict-results-<date>.md`.
  - The frontmatter is updated, and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR.
  - `.bc-agent/log.md` has one entry.
  Review: changes requested by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Review: approved by pi · anthropic/claude-opus-5-5:medium 2026-12-18
  Gate: pass scripts/gate (1226 passed, 5 skipped) at 1a7c4c5b 2026-12-18

  Out of scope: a landing helper script; changing who ticks steps in the worktree.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs; about 6 min estimated for 8) | 1 batch of 8 runs (2 cases × 2 arms × 2) | paired arms, 2 of 2 bar | all launched together | grade finished arms |

## Notes

- No public "landing helper" exists (`rg` finds none). The draft's "landing helper" was the driver's ad-hoc recipe.
- Shares `concepts/bc-ready-to-done/body/SKILL.md` with 290, 291, 292, 294, 299, 300 and 301. Land them one at a time.
- Plan review round 1 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18):
  - The work-item mechanics moved to `source-work-items.md`, rewriting the sentences that contradicted it.
  - The core keeps only the source-neutral stops.
  - Added a check that the work-folder part is only the tick and the index.
  - Corrected the issues reasoning and named the scenario file.
- Plan review round 2 (reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-18; a new path, not a failed fix): the named marker check missed markers already staged, as in the incident. It now names `git diff --cached --check`. Per the review-loop stop rule, round 3 checks only this named fix.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-a.md` § 298.

## Outcome

Done 2026-12-18 (drain 2026-12-18-drain-2). Landed in f634f202 (T2, round 2; driver merged CONCEPT.md overlap). Replay with skill 4 of 4 every row, blind 3 of 4 (one amend); away held on round-6 wording, accepted as disclosed. Batch gate pass at 1a7c4c5b (1226 passed, 5 skipped); closeout integration review approved.

Spent: 3h 19m active, 40.8M tokens, $25.23 (estimated; pi 24 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
