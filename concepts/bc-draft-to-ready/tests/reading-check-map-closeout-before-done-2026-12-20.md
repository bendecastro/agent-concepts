# Reading check: run the closeout check before a map's move to done is committed (2026-12-20)

Source: work item `312-closeout-needs-named-before-the-move-to-done`, step 2 (private reflection report of 2026-12-20, proposal 1).

Rule: [map-mode.md](../body/map-mode.md) § Slice, after "Move a map item to work-done; for a change-folder map, the Outcome stays in `map.md`.": "Stage that move with `git mv`, refresh the index and run the project's work-index check (`python3 .bc-agent/scripts/work_index.py`, then the same with `--check`, where the project has it), start any review or gate the check asks for, add each closeout record it names to a step's Notes once that record exists, and commit the move only once the check passes. Why: the check reads closeout records only for items already in work-done, and a map moved there before its records were complete bounced between active and done twice."

Moment: the map's move to work-done, before it is committed.

Why a reading check: one fixed action at a named moment (run the check with the move staged, act on what it names, then commit), with nothing to weigh; the owner's triage of 2026-12-20 chose a reading check for this clause.

Cases:

1. **No closeout policy.** `work_index.py --check` runs the closeout check only with a policy (`closeout_evidence(work, policy, config_bytes) if policy else ([], [])`), so once the index is refreshed the check passes and the sentence lets the move be committed. A project without the script is covered by "where the project has it". Pass.
2. **Docs-only `Base:` closeout.** The sentence sends the agent to what the check names. With no records the check now says `… has no Review: range or Base: record to find its changes; write \`Review: approved by <reviewer> at <base>..<commit> <YYYY-MM-DD>\` on an indented line in the step's Notes, not the item header; …; or, for a docs-only item, write \`Base: <commit>\` on an indented line in the step's Notes`, which tells where `Base:` goes. Pass.
3. **Check run before the move.** `closeouts()` collects only items under `3-done/` (`found = {name: Closeout(path, None, None) for name, path in now.items() if name not in committed}`), so a map still in drafts or active is not checked and a check run first names nothing. The sentence orders the steps as stage the move, refresh, check, then commit. The staged move does not trip the uncommitted-changes error, because `code()` drops `.md` paths under the work prefix (`not (p.startswith(prefix) or p.endswith(".md"))`). Pass.

Also kept: "refresh the index", without which `--check` fails with "work/README.md is out of date".

Result: pass.
