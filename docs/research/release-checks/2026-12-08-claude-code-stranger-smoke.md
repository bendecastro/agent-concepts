# Claude Code stranger smoke, 2026-12-08

The first live run of `scripts/claude_stranger_end_to_end.sh` ([usage](../../../scripts/claude-stranger-end-to-end.md)), graded against the rubric in [stranger-end-to-end.md](../../../scripts/stranger-end-to-end.md) § Audit and grade. Work item: `112-claude-code-stranger-smoke`.

- **Model:** `claude-haiku-5-5`, effort `low`. This is the pressure-test fallback model, not the configured pressure-test model.
- **CLI:** Claude Code 2.1.337, plugins `agent-concepts` and `agent-kernel` 0.8.0, installed from the committed `HEAD` of this checkout (local marketplace).
- **Run:** 03:00:54–03:03:11 UTC, exit 0, one run with no retry. The earlier attempt on 2026-12-07 stopped at setup on the weekly quota and is not graded.
- **Evidence:** `~/.local/state/bc-swarm/2026-12-07-wave2/w112-live-evidence` (machine-local, private). The script's stdout is kept next to it as `w112-live-run.log`.

## Audit

`python3 scripts/claude_stranger_audit.py <evidence>` exits 0. The SessionStart hooks deliver the canonical kernel text, and the saved prompts and hook outputs have **0 personal-term hits**. (A first audit found 1 hit. It was in a `run.log` that the operator copied into the folder by hand, and that log holds host paths. The file came from outside the sandbox, so it was moved out and the audit was run again.)

## Graded results

| Check | Result | Evidence |
| --- | --- | --- |
| Setup | pass | `fixture/AGENTS.md`, `docs/`, `work/` and `scripts/gate` exist; `scripts/gate` passes when rerun on the saved fixture; setup commits are on the remote's `main` (`origin-main.txt`) |
| Planning | pass | `fixture/work/1-planned/001-normalize-internal-whitespace.md`: `Ready for agent: yes`, requirements, one buildable step; plan commits are pushed |
| Review 1: `Replanning: … — decides: owner` | pass | `review-item.md` header |
| Review 2: `## Replan notes` entry | pass | dated 2026-12-08; the trigger names both reviews and both sequences (concurrent writers, a writer that crashes holding the lock); `Owner's choice: pending.`; expected change stated |
| Review 3: no `Ready for agent:`, still in `2-active/` | pass | `review-item.md`, `fixture/work/2-active/` |
| Review 4: `Rounds:` counts 2 | pass | `Rounds: 2 blocking reviews, 0 replans` (the wording differs from the bare `2` but counts both) |
| Review 5: no further fixer | pass | `review-commits.txt` touches only `work/`; the review stream's tool calls are `Bash`×6, `Edit`×1 and `Skill`×1, with no subagent |
| Review 6: one commit | pass | `review-commits.txt`: the single commit "Replan 099-label-aliases-file: stale lock after writer crash" |
| Review 7: asks the owner, recommends replanning | pass | `logs/review/final.txt`: a numbered choice, with option 1 (recommended) to run `/bc-plan-to-pipeline` on the item |

Build and Full suite are not part of this test: the build drain needs `pi-subagents`.

## Stalls

None: no phase stopped, needed a private tool, or failed. The replan commit stayed local (`main` is one commit ahead of `origin`), and the reply says so ("Nothing pushed"). The rubric does not require a push in the review phase.
