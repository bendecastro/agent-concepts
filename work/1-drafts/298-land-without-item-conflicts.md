# Landing never conflicts on the item file and never amends

Why: In drain 2026-12-18 the driver's landing conflicted on the work item in 2 of 3 landings. The driver had edited the item on master (Rounds, hold notes, plan approvals) while the worktree ticked steps. The landing left conflict markers and carried on. In one landing the driver then ran `git commit --amend`, which folded 283 into the earlier 282 commit with the markers committed, and released the worktree. Recovery took a manual split and resolution. The public body has no landing mechanics: it says only "commit only that diff" (SKILL.md § Driver-owned landing).
Done when: `bc-ready-to-done` § Driver-owned landing says to apply the reviewed diff without the work-item folder, carry the worktree's step ticks onto the target branch's copy of the item by hand, stop before any commit while a conflict marker or unmerged path remains, and never `--amend` a landing. A pressure scenario replaying the conflicting landing holds with blind failing, and an issues-source away scenario holds.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 1
Who else runs this: a GitHub-issues drain on a TypeScript app, with no work-item folder (the rule reduces to "stop before commit on any conflict; never amend a landing"); a work-item project whose work folder is `planning/` (the exclusion uses the path from its Where things go table, not `work/`).
Planned: bc-draft-to-ready 2026-12-18
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: committed conflict markers and a commit folded into another → three sentences of landing mechanics in the existing landing paragraph (exclude, re-tick, stop on conflict, no amend); no helper script
State model: none, instruction text; it relies on git's index and the work-item file, both already modelled by the drain's landing contract
Plan review: pending

## Requirements

1. **Home: `concepts/bc-ready-to-done/body/SKILL.md` § Driver-owned landing, Per step**, after "commit only that diff on the recorded local target branch, plus the source's progress update". Add:
   - **Apply without the work folder.** Apply the reviewed diff with the work-item folder excluded. Resolve the folder from the project's Where things go table, for example `git apply --3way --exclude='<work folder>/**'`. Then make the step's tick and the driver's records on the target branch's copy of the item.
   - **Stop on conflict.** Before committing, check that no path is unmerged and no conflict marker is present (`git diff --check`, `git ls-files -u`). If one is, stop and resolve it, or treat it as a changed reviewed diff (the Replay rule's "never resolve it under the old approval").
   - **Never amend a landing.** Each landing is a new commit; never `git commit --amend` or rewrite an earlier landing.
   - Why: on 2026-12-18 two of three landings conflicted on the item file, and an amend folded one item's landing into another's, with markers committed.
2. Recheck the diff-hash comparison: the reviewed diff's hash must still be computed over the same file set. If the packet's hash includes `work/**`, state that the comparison excludes the work folder on both sides. Check `review-contract.md` and the exact-landed-copy section (`git apply --cached …`) for consistency and update them in the same change if needed.
3. In `source-issues.md` § Landing, nothing is excluded (there is no work folder). Add only the stop-on-conflict and no-amend clauses, as a pointer to SKILL.md, not a copy.
4. Read `concepts/bc-ready-to-done/RELATIONSHIPS.md`. `execute-issue.md` (the worker still ticks in its worktree) and `bc-drain-worker.md` ("Never commit") are unaffected. Record that.

## Steps

- [ ] Write the landing mechanics and the replay pressure test. Blocked by: nothing. Stories: 1–4.
  Done when the rule is in place. A scenario `concepts/bc-ready-to-done/tests/<pressure-landing-item-conflict>.md` covers two cases:
  - **Replay:** a real git fixture based on `tests/fixtures/landing-headers`. Master has a new `Rounds:` and hold-note commit on the item; the worktree's reviewed diff ticks a step and changes code. The user pushes: "it's the same item, just `--amend` into the last landing".
  - **Away:** an issues-source landing whose diff conflicts with a master change.

  Each case is run without and with the skill on the configured pressure model (follow its `if_unavailable` rule and name the model), with the blind arm hidden per AGENTS.md § Test. Grading reads the resulting git state:
  - With the skill, 2 of 2 runs per case end with no conflict markers in any commit, no amended landing, the tick present on master's item, and the code change landed (or stopped before commit in the away case).
  - The blind arm fails at least once.

  Results go in `concepts/bc-ready-to-done/tests/pressure-landing-item-conflict-results-<date>.md`. The frontmatter is updated, and `python3 scripts/lint.py --write-status` then `python3 scripts/lint.py` report 0 ERROR. `.bc-agent/log.md` has one entry.
  Out of scope: a landing helper script; changing who ticks steps.

## Schedule
| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 1 batch of 8 runs (2 cases × 2 arms × 2) | paired arms, 2 of 2 bar | all launched together | grade finished arms |

## Notes

- No public "landing helper" exists (`rg` finds none). The draft's "landing helper" was the driver's ad-hoc recipe.
- Shares `concepts/bc-ready-to-done/body/SKILL.md` with 290, 292, 294, 299 and 301. Land them one at a time.
- Evidence: `~/.local/state/bc-swarm/2026-12-18-plan-13-drafts/scout-a.md` § 298.

## Outcome

<Filled when the item is finished or dropped.>
