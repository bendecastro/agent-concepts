# Print a digest of a saved stranger run for grading

Why: Every release grades the stranger run by hand from its RPC logs, and most of that time goes to digging: finding the planning moves, the subagent calls, the commits and the review-loop events. The 0.16.7 grade needed ad hoc Python for this. The owner chose (2026-12-16, answer `a`) a read-only digest instead of a full grader: the grader keeps judging the rows in `scripts/stranger-end-to-end.md`, and nothing has to change when those rows change.
Done when: `python3 scripts/stranger_digest.py "$EVIDENCE"` prints, per phase, the ordered tool calls with their results (file writes and moves under `work/`, `subagent` launches with agent and task head, shell commands), the commits on the bare remote's `main`, and the review phase's item and commit facts, each with its evidence location; it has network-free tests on synthetic evidence; and the guide's Audit and grade section tells graders to run it first.
Stage: next
Blocked by: nothing
Kind: tests
Source: self-improve, private reflection report 2026-12-15-agent-concepts-drain-release.md (proposal 4), the owner's pick 2026-12-15; reshaped in the owner's planning triage 2026-12-16
Planned: bc-plan-to-pipeline 2026-12-16
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Plan review: pending
State model: none, a read-only report over one immutable evidence directory
Weight: hand log-digging at every release → one read-only script with no verdicts, so it never encodes grading rules that drift
Who else runs this: a release team grading an archived Pi run offline (the digest replaces log searching; judging stays human); a run with truncated or missing phase logs (the digest names each missing file and prints what exists, never guessing).

## Requirements

1. **No verdicts.** The script prints facts and locations only, never pass or fail. Why: verdicts would copy the guide's rules into code that drifts.
2. **Input:** the evidence layout `scripts/stranger_end_to_end.sh` writes (each phase's RPC stream from `scripts/stranger_rpc_driver.py`, `build-tip.txt`, the bare remote's `main` log, `review-item.md`, `review-commits.txt`). Read only; no execution of anything found in logs, no network, no writes.
3. **Output per phase**, in phase order: each tool call paired with its result by ID (unpaired calls marked `no result`), shown as one line: tool, key argument (path, destination, agent name, first 80 characters of a command or task), result status, and `<file>:<line>`. A missing file or phase prints `missing: <expected path>`. Malformed JSON lines are reported with their line number and skipped.
4. **Exit status:** 0 when the digest printed, 2 when the evidence directory does not exist. Never non-zero because of what the run did.
5. **No transcript dumps:** never print message bodies or system prompts, only the fields named above.

## Steps

- [ ] Write the digest, its tests and the guide line. Blocked by: nothing. Stories: 1–5.
  Done when `scripts/stranger_digest.py` and `scripts/tests/test_stranger_digest.py` exist; the tests, watched failing first, build synthetic evidence directories (follow `scripts/tests/test_stranger_clean.py` for layout) and cover: a complete run printed in phase order with locations; an unpaired call; a missing phase file; a malformed JSON line; a nonexistent directory (exit 2); no message body or system prompt text in the output. `python3 -m pytest scripts/tests/test_stranger_digest.py` passes; `scripts/stranger-end-to-end.md` § Audit and grade gains one sentence ("Run `python3 scripts/stranger_digest.py \"$EVIDENCE\"` first to locate the evidence for each row"); lint reports 0 ERROR; `.bc-agent/log.md` has an entry.
  Out of scope: pass/fail verdicts, the Claude stranger run, changing evidence collection, running Pi.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Integrated gate (about 7 min locally) | 1 | Integrated tree | With other items in the drain | Review the diff |

## Outcome

_To be filled when finished or dropped._
