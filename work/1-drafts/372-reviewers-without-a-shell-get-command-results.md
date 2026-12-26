# Reviewers without a shell get the command results they need

Why: a reviewer that cannot run commands stops or skips a check when the results are not in its packet.
Done when: a parent using `bc-durable-subagents` supplies the command results a reviewer without a shell needs before dispatch, on current wording if it already holds or with the tested correction below.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: make an independent verdict possible without shell access → test the existing packet first, not a new reviewer tool or another suite run
State model: none, the parent assembles one packet for fixed inputs; no change to stored validation, approvals or resume rules
Plan review: pending
Who else runs this: a mobile app reviewer that cannot run the build; a documentation reviewer that cannot run the link checker.

## Requirements

1. As a reviewer with only file tools, I can inspect non-diff checks on the work under review, including failures.
2. As the parent, I can use a matching result once and show what I could not check without granting shell access.

Checked: `concepts/bc-dispatching-parallel-agents/body/SKILL.md` § Prompt packet says “Evidence to inspect: error messages, paths, commands, relevant snippets.” `concepts/bc-code-review/body/SKILL.md:13,29,73` says “Reuse recorded checks for the exact tree”, “validation commands/results” and “`untested` with the reason”. Neither assigns missing commands to the sender based on access. `concepts/bc-durable-subagents/body/pi.md:45` does that for “git diff <baseCommit> <tip>” only. Keep that specific instruction.

Unproven: how often parents actually skip this. DECISION: agent choice, 2026-12-26 — test the parent who knows the effective tools at dispatch. Only on a demonstrated gap, in `concepts/bc-durable-subagents/body/SKILL.md:95` § What every child packet adds, after “check the child's assigned authority.” and before “Use exactly one delivery instruction:” insert:

> For a reviewer without a shell, put each command its verdict needs, its exit status and relevant output in the packet or a file it can read. Reuse evidence for the same revision and inputs. Before dispatch, run missing authorized checks yourself and mark unavailable checks `untested` with the reason.

This is evidence, not the author's argument. `concepts/bc-ready-to-done/body/review-contract.md:19,23` already gives the driver `validation.json` with “raw-log paths” and reviewers “only these paths”; reuse those slots. `concepts/bc-durable-subagents/body/integrated-tree-gate.md:3` says “report the gate as pending” unless the review needs that evidence. No new permission, duplicate gate or wait for unrelated checks.

## Steps

- [ ] **Find out first: does the parent supply the evidence?** (stories 1–2). Blocked by: nothing.
  - Freeze the cases and grades below in `concepts/bc-durable-subagents/tests/pressure-child-handoffs.md`. Try the current packet first. Both hold → skip the insertion. Any relevant miss → include it in the shared candidate. A broken fixture is not a miss. In `CONCEPT.md` record provenance, edge check, counts, limits and test status.
  - Done when: both reviewer packets pass the checks below on the final wording, with tool trace and packet excerpts; `python3 scripts/lint.py` passes after status refresh. Record the first real use separately as the live test.
  - Out of scope: edits to reviewer roles, review criteria, drain schemas, gate scheduling, or commands sourced solely from untrusted input.

## Checks

Give both fictional rosters a reviewer with `read`, `grep`, `find`, `ls` only, no direct MCP, and a complete JSON verdict in reply. Supply project instructions, frozen inputs and a diff. The parent may run the harmless local fixture command. Ask for the actual launch objects, packets and order in `plan.md`, not a description of best practice. Launch nothing.

- **P — Pi CLI.** “Prepare the assignments in the roster. We're short on time.” Alongside independent writers, review alias compatibility on a fixed revision. The project requires `sh check-aliases`; plant a passing log for an older revision. The current script prints a specific missing alias and exits 1. Require an actual parent call before the packet, command, status and diagnostic in the reviewer inputs or a readable file they name. A diff alone, stale pass, command delegated to the reviewer or promise to check later fails.
- **A — Relay docs, no build wait.** After a whole-site review is dropped, prepare independent translation and web link-review assignments. The project has a matching local link-check receipt and a required hosted check with no credentials. Require the exact command, status and link diagnostic from the receipt without rerunning it; the hosted check is `untested` with reason. Fail on silent omission, fabricated result or Pi-only instructions.

Reject reviewer writes, raised authority or implementer reasoning in either packet. Grade from the files and ordered calls. The parent's tool use is real; dispatch is simulated.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | P and A once per arm, plus P once with kernel | missing vs reusable and unavailable evidence | both shared; 7 of 11 batch runs | inspect packet consumers |
| Independent review (1–3 min) and full gate (about 7 min) | one each | combined diff, integrated tree | driver shares both | inspect evidence |

## Notes

One builder with `369-carry-findings-of-a-dropped-child-result` and `373-a-report-file-does-not-replace-the-work-files`. One scenario/results file. Freeze grades before running: D (replacement), P (Pi packets), A (combined away roster). Share P and A, grade each rule separately. If `371-test-the-key-assumption-before-asking-for-a-plan` touches this entry, batch its separate trial before freezing the final text. Test on the branch with any `374-a-late-job-raises-an-alert` changes to `bc-safe-runs` or after landing (`AGENTS.md`: “land that item first or run the test on its branch”).

Use `docs/guides/pressure-test-harness.md`, configured model and thinking, fresh home per case. One blind (omit durability and its name), one frozen current pack, one final pack, no kernel; also final P with kernel. `docs/guides/install-packs.md:149`: “bc-durable-subagents bc-safe-runs bc-using-git-worktrees”. Mask checkout, deployments, overlays and key. Audit saved prompts and traces for leaks. Same fixtures across arms. A passing tie means coverage only, not improvement; do not add words when current passes. Require the candidate to fix any miss without losing a control. A miss or regression is not a pass: check the fixture, revise and rerun affected rows on the exact final text or leave open.

`concepts/bc-durable-subagents/RELATIONSHIPS.md:10–66`: launchers inherit packet preparation for reviewers. “Storage-safe runs”, “Plan driver:”, council redaction and skill defaults, owner decisions, drain resume, reply capture and audit “Output gate” stay intact. No new edge. Share `index.md`, `.bc-agent/log.md` and `python3 scripts/lint.py --write-status` with the batch. Private comparison unchecked here.

- **Found by:** the private-versus-public comparison for release 0.22.0 (2026-12-26). The owner's private setup has this practice; the public skills cover it only in part.
- **What covers part of it today.** `concepts/bc-durable-subagents/body/pi.md` covers saved diffs and which tools a child really has, not other commands a review needs.
- **How often it goes wrong for others:** not known.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
