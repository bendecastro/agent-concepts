# Print a digest of a saved stranger run for grading

Why: Every release grades the stranger run by hand from its RPC logs, and most of that time goes to digging: finding the planning moves, the subagent calls, the commits and the review-loop events. The 0.16.7 grade needed ad hoc Python for this. The owner chose (2026-12-16, answer `a`) a read-only digest instead of a full grader: the grader keeps judging the rows in `scripts/stranger-end-to-end.md`, and nothing has to change when those rows change.
Done when: `python3 scripts/stranger_digest.py "$EVIDENCE"` prints, per phase, every tool call in order with its result (for example file writes, `subagent` launches, shell commands), then a files section (Requirement 6), each line with its evidence location; it has network-free tests on synthetic evidence; and the guide's Audit and grade section tells graders to run it first.
Stage: next
Rounds: 1 blocking reviews, 0 replans
Built by: pi · anthropic/claude-opus-5-5:low
Reviewed by: pi · anthropic/claude-opus-5-5:medium
Blocked by: nothing
Kind: chore
Source: self-improve, private reflection report 2026-12-15-agent-concepts-drain-release.md (proposal 4), the owner's pick 2026-12-15; reshaped in the owner's planning triage 2026-12-16
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Plan review: reviewer · anthropic/claude-opus-5-5:medium, changes requested 2026-12-16; findings 1–6 applied; re-reviewer · anthropic/claude-opus-5-5:low (fallback), approve 2026-12-16
State model: none, a read-only report over one immutable evidence directory
Weight: hand log-digging at every release → one read-only script with no verdicts, so it never encodes grading rules that drift
Who else runs this: a release team grading an archived Pi run offline (the digest replaces log searching; judging stays human); a run with truncated or missing phase logs (the digest names each missing file and prints what exists, never guessing).

## Requirements

1. **No verdicts.** The script prints facts and locations only, never pass or fail. Why: verdicts would copy the guide's rules into code that drifts.
2. **Input:** the evidence layout `scripts/stranger_end_to_end.sh` writes (each phase's RPC stream from `scripts/stranger_rpc_driver.py`, `build-tip.txt`, the bare remote's `main` log, `review-item.md`, `review-commits.txt`). Read only: standard library only, no subprocesses, no writes.
3. **Output per phase**, in phase order: each tool call paired with its result by ID (unpaired calls marked `no result`), shown as one line: tool, key argument (`args.path` for file tools, `args.agent` plus the first 80 characters of `args.task` for `subagent`, the first 80 characters of `args.command` for `bash`, otherwise the first 80 characters of `args` as JSON), result status, and `<file>:<line>`. Phase order is setup, plan, build, review. A call is a `tool_execution_start` event with `toolCallId`, `toolName` and `args`; its result is the `tool_execution_end` event with the same `toolCallId`; status is `error` when `isError` is true, else `ok`. A missing file or phase prints `missing: <expected path>`. Malformed JSON lines are reported with their line number and skipped.
4. **Exit status:** 0 when the digest printed, 2 when the evidence directory does not exist. Never non-zero because of what the run did.
5. **No transcript dumps:** never print message bodies, system prompts or diff bodies, only the fields named above.
6. **Files section:** from `origin-main.txt`, one line per commit (`<hash> <subject>`, `origin-main.txt:<line>`), marking the commit whose hash equals `build-tip.txt`; from `review-item-path.txt`, the path; from `review-item.md`, each line before the first `## ` heading and each `## ` heading, with `review-item.md:<line>`; from `review-commits.txt`, each `<hash> <subject>` line and the paths from its `diff --git` lines, with `review-commits.txt:<line>`.

## Steps

- [x] Write the digest, its tests and the guide line. Blocked by: nothing. Stories: 1–6.
  Done when the new files scripts/stranger_digest.py and scripts/tests/test_stranger_digest.py exist; the tests, watched failing first, build synthetic evidence directories under `tmp_path` (lay out `<dir>/logs/{setup,plan,build,review}/rpc.jsonl` as `scripts/stranger_end_to_end.sh` saves them; emit events shaped like `scripts/tests/test_stranger_rpc_driver.py`: a call is a `tool_execution_start` event with `toolCallId`, `toolName` and `args`, and its result is the `tool_execution_end` event with the same `toolCallId` and `isError`) and cover: a complete run printed in phase order with locations; an unpaired call; a missing phase file; a malformed JSON line; a nonexistent directory (exit 2); the files section on a complete run, including the `build-tip.txt` marker and no diff body; no message body or system prompt text in the output. `python3 -m pytest` on the new test file passes; `scripts/stranger-end-to-end.md` § Audit and grade gains one sentence ("Run `python3 scripts/stranger_digest.py \"$EVIDENCE\"` first to locate the evidence for each row"); lint reports 0 ERROR; `.bc-agent/log.md` has an entry.
  Out of scope: pass/fail verdicts, the Claude stranger run, changing evidence collection, running Pi.
  Review: changes requested by bc-drain-reviewer (combined, round 1) 2026-12-18: multi-line key arguments broke one-line output
  Review: approved by bc-drain-reviewer (combined, round 2) 2026-12-18

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Integrated gate (about 7 min locally) | 1 | Integrated tree | With other items in the drain | Review the diff |

## Outcome


Done 2026-12-18. scripts/stranger_digest.py prints a phase-ordered, one-line-per-call digest of a stranger run with file:line locations; 9 tests. Adjacent: diff paths with spaces or quotes are cut (non-blocking).

