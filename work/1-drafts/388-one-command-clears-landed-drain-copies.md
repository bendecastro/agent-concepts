# One command clears the working copies a drain leaves behind

Why: finished drains leave their worktrees on disk, because the helper that proves a copy has landed handles one copy per call.
Done when: one command goes through all of a project's drain worktrees, removes those whose work is proved to be on the main branch and lists the rest with the reason; `bc-ready-to-done` runs it at the end of a drain; and it has been run once on the owner's project that holds the most copies (named in the report), with the list shown to the owner before anything is removed.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve

## Steps

- [ ] needs planning

## Evidence

Observed at `41abfa99`, 2026-12-28. Report: `2026-12-28-dashboard-new-look-drain-session.md` in the owner's reflection reports, proposal 4.

- **What happened:** the drain of 11 bc-agent-dashboard items (27–28 December) kept its 52 worktrees until the end. The driver then wrote its own scripts to match each copy to `main` and release it, and saved a bundle of every branch tip first. Several branches without an exact match were kept.
- **How often:** on 28 December one of the owner's projects had 168 worktrees under `~/.local/state/bc-drain/worktrees/`, 167 with a last commit more than 3 days old. agent-concepts had 12 there; Scripts had none. Whether that project's copies have landed or hold uncommitted work is not known. Their size on disk is not known: `du` did not finish in 50 seconds.
- **Already covers part:** `bc-ready-to-done` § Release an exact landed copy accounts for a builder's copy after each step lands. Its script `concepts/bc-ready-to-done/body/scripts/release-landed-copy.py` has `check` and `remove` for one builder and needs the values recorded at landing. `bc-safe-runs` has the saved-leftovers proof for planning worktrees.
- **Would have prevented:** the scripts written by hand and copies left after a drain that ends normally. **Would not:** copies left by a run that died, until someone runs the command.
- **Risk:** old copies often lack the landing record the present helper needs. Those must be listed and kept, never removed on a guess.
- **Rough cost (estimate):** one script with tests on throwaway repositories, one paragraph in the skill and one supervised run on that project.
- **Overlap:** two lines in `work/0-ideas.md`: stripping build output from kept drain worktrees, and the saved-leftovers patch living in a run folder that may be cleaned up.
