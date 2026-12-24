# One script lands a reviewed step and removes its worktree

Why: a drain lands dozens of steps, and each landing is a dozen commands typed or scripted by hand. The last of them, releasing the builder's worktree, is skipped, so finished worktrees and branches pile up until someone has to prove them one by one.
Done when: one script shipped with `bc-ready-to-done` applies the reviewed patch, commits it, ticks the step with its review line, runs the landed-copy proof and removes the worktree and branch, or says why it keeps them; it works in a project without a decision log or work items; the skill names it as the way to land a step.
Stage: next
Blocked by: nothing
Kind: tooling
Source: self-improve

## Evidence

Observed 2026-12-24 at `43b113e2`, in one drain session of a private project (2026-12-22 to 2026-12-24; private reflection report of 2026-12-24 on that session, proposal 1).

- **The incident:** at 14:14 UTC on 2026-12-24 the project had 261 worktrees, 246 of them made since 2026-12-22, and 145 branches not merged into its main branch. The run's log shows nine cleanup lines in that time.
- **The rule was there:** `concepts/bc-ready-to-done/body/SKILL.md`, "Release an exact landed copy", says to release the builder at the landing boundary. The driver wrote its own landing script and left that part out.
- **Harm:** a dashboard that reads the work items of every unmerged branch passed its 30 s limit and showed old data for about three hours. That the branches were the main cause is inferred, not measured. The cleanup later needed an agent of its own to prove each worktree.
- **How much is done by hand:** the session's scratch folder held 37 files named for landing and 26 for claiming, most written for one step. Two faults reached a commit or nearly did: a personal path in a tracked file (caught, amended) and a doubled line in the decision log.
- **How often:** throughout this one session. Other sessions were not counted: not known.
- **What it would not have prevented:** planning worktrees and scratch copies, which are not landed this way.
- **Existing cover:** the skill's text only; `scripts/` ships `publish-check.py` alone.
- **Watch for:** the proof must stay as strict as the text (diff hash, both tree IDs, ignored files), nothing is removed with `--force`, and project details (decision numbers, index scripts, commit trailers) come from the project, not from this script.
- **Cost (the filing agent's estimate):** about a day with tests on real worktrees; seconds per landing. The skill change needs the workspace's pressure test.
- **Overlaps:** no open draft.

## Steps

- [ ] needs planning

## Outcome
