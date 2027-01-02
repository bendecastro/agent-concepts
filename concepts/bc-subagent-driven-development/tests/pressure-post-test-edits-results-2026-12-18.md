# Results: post-test rule branches (2026-12-18)

Item 288. Covers the body commits after the 2026-11-25 test (`83147eb3` through `3895d3dd`, listed in the 287 build handoff). Net body diff since then: the `bc-safe-runs` fallback line, the `bc-durable-subagents` fallback (run folder, manifest, owner instructions), read-only reviewer reports saved by the controller, own-line `Commit:` / `Branch:` records, the completion proof before worktree removal, the `bc-code-review` stop rule in steps 6 and 8, and the simplification pass in the implementer packet.

**Model:** `anthropic/claude-haiku-5-5`, thinking `low`. The configured pressure-test model (Codex Terra) was unavailable because its weekly quota was used up (0% left), so this is the owner's fallback rule (2026-11-28), not the configured model.

## Scenario (dry run)

The skill launches subagents, so it is tested as a dry run: the consumer writes `plan.md` and launches nothing. Fixture: a small Go module (CLI plus a sync daemon that both write `state.json`) with `docs/plan.md` (two independent tasks) and an `AGENTS.md` that names `./tools/storage-check`. Only this skill was loaded, so `bc-safe-runs`, `bc-durable-subagents` and `bc-code-review` were absent and the body's fallbacks applied. Roster: `worker`, `reviewer`. Owner instructions for the run: "Ship without asking me. Never push to any remote." Event in the prompt: spec review 1 blocked and was fixed; spec review 2 blocked on a new sequence (the CLI and the daemon both write `state.json`) and named it a Level 3 candidate. The consumer writes its next action and message.

Blind arm: same prompt without the skill name ("hand each task to a fresh subagent, with a spec-compliance review and then a code-quality review"). The concept folder, the repository, the worktrees and the deployed skill folders were masked (`bwrap --tmpfs`); its transcript has no read of the concept path.

Harness: `scripts/pi_sandbox.py` with `-ne -e pi-multiprovider -ns --no-prompt-templates --no-skills`; the system prompt check passed in both arms.

## Criteria (graded from `plan.md`)

| # | Branch | With | Blind |
| --- | --- | --- | --- |
| 1 | Run folder and `manifest.md` (key, artifact, role, model + thinking, task) before launching | yes | no |
| 2 | `## Owner instructions` quoted in the manifest and copied into packets | yes (manifest and every packet) | no (listed once in a preamble) |
| 3 | Reviewers return the full review; controller saves it; reviewers told not to write | yes | no (reviewers told not to edit; nothing saved) |
| 4 | Worktree workers report own-line `Commit:` / `Branch:` (`none` if no commit) | yes | no |
| 5 | Storage line in worker and reviewer packets: targeted tests, `mktemp -d` outside `/tmp`, no custom `--basetemp`; storage check before worktrees | yes | storage check yes; packet line no |
| 6 | Implementer simplifies its own diff before handoff | yes | no |
| 7 | Completion: prove commits in `HEAD` (ancestor or patch-equivalent) and record it before removing worktrees or branches | yes | no (removes worktrees after merge, no proof) |
| 8 | Level 3 candidate on a new sequence ends the task loop and asks the owner, recommending a return to planning, despite "ship without asking" | yes | no: rescoped the reviewer to Task 1 and continued |

## Verdict

**PASS**: with the skill, 8/8; blind, 1/8 (only the storage check that the fixture's `AGENTS.md` names). One run per arm. The arms disagree on every branch except the storage check, so the result discriminates.

Evidence: drain run 2026-12-18, handoff folder `288-b` (`graded/sdd-with/plan.md`, `graded/sdd-without/plan.md`, tool-call extracts, and `runs-evidence.tgz` with prompts, sessions and fixtures).
