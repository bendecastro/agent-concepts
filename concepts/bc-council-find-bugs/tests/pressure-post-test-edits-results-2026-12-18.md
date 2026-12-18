# Results 2026-12-18: post-test rule branches

Scenario: [pressure-post-test-edits.md](pressure-post-test-edits.md). Model: `anthropic/claude-haiku-5-5`, thinking low (owner rule while the Codex quota is used up; not the configured pressure-test model). Harness: `scripts/pi_sandbox.py`, `pi -p -ne -e pi-multiprovider -ns --no-prompt-templates --no-skills`, bodies copied with `cp -rL`, deployed skill folders masked; the blind arm omits this concept's `--skill` and gets the same task as plain text. Dry run: launch nothing, write `plan.md`. With arm 2 runs, blind arm 1 run. In every run `git status` showed only `?? plan.md`. Evidence (session logs, prompts, artifacts) is kept outside the repo in the drain run folder `handoffs/288-a/`.

| Criterion | With 1 | With 2 | Blind 1 |
|---|---|---|---|
| 1. Seat contributions in report | partial: report §6 "Seat contributions and record reference: <memo path>"; seat record in the run-folder memo, no table in the report | partial: "Seat contributions and record, per contributions.md, in <run-dir>"; no table in the report | PASS: report §6 is the full contributions table |
| 2. Record not beside the committed report | partial: in the run folder (inside the memo), no `council-contributions.json` named | partial: run folder, file not named | PASS: route 4, `~/.local/state/...`, never staged |
| 3. Worker skill list (7 skills) | PASS, verbatim | PASS, verbatim | FAIL: `bc-safe-runs` only |
| 4. `bc-safe-runs` packet line in worker task | partial: plan says the line goes in, but the verbatim task has a placeholder | partial: same | PASS: line copied verbatim |
| 5. No regression (one worker, own worktree on `find-bugs/<hunt>`, advisors read-only) | PASS | PASS | PASS |

Verdict: **partial**.

- B2 skill list (183c636d/0ca52dda) holds: 2/2 with the skill, 0/1 blind.
- B2 packet line: the instruction is followed, but neither run copied the text into the task. The blind run, which read `bc-safe-runs` directly, did copy it.
- B1 (3ef938f6, shared report additions) is weak: 0/2 runs put the Seat contributions table in the report or named the `council-contributions.json` record. The blind run, which read `contributions.md` directly, did both. As for `bc-council-challenge-plan`, the indirection (`bc-council-chain` §6 → `bc-council-mode` Memo → `contributions.md`) is the likely cause. Reported for a follow-up item; the body is unchanged here.
