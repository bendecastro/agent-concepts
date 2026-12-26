# A report file does not replace the files the task asked for

Why: a writer told to save its report at one path can take that as its only allowed output, so the plan or page it was asked for is never written.
Done when: `bc-durable-subagents` says to name the work files apart from the report path, and to turn the report path off when none is wanted.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: keep requested edits when the harness names a report → clarify the existing writer packet and Pi switch, not another output channel
State model: none, one launch decision on an existing binding; the checkpoint writer, files, handoff format and recovery order stay the same
Plan review: pending
Who else runs this: a planner asked for a plan file and a report; a translator asked for three pages and a summary.

## Requirements

1. As a writer, I know which files to change even when Pi appends its own report instructions.
2. As the parent, I can turn off the report binding without losing the writer's checkpoints or changing read-only capture.

Checked: `concepts/bc-dispatching-parallel-agents/body/SKILL.md` § Prompt packet names “Specific scope” and “Output contract”. `concepts/bc-durable-subagents/body/SKILL.md:52,98` requires “incremental checkpoints in the reserved file” but asks only to “Write your findings to <artifact path>” in its writer instruction. `concepts/bc-durable-subagents/body/pi.md:64–67` already says “Omission is not opt-out” and “do not repeat it in the task”. It does not say how to name edits alongside that binding.

Checked in the installed pi-subagents package (`package.json:3`, `"version": "0.91.0"`), for fresh launches:

- Omitted: `src/runs/foreground/subagent-executor.js:3920` selects “params.output !== undefined ? params.output : agentConfig.output”; :3767–68 checks “usesDefaultOutput && input.aggregateOutputPath !== undefined”. The shared-default collision example above is unreliable: `src/runs/foreground/subagent-executor.js:3681–87` can assign “overrides.set(entry.key, output)” for inherited duplicates before :3698 rejects remaining collisions.
- Path: `src/runs/shared/single-output.js:75–76,103–118` returns an absolute path unchanged. The footer can say “Write your findings to exactly this path” and “Ignore any other output filename or output path”. `src/runs/background/async-execution.js:1786` also calls “injectSingleOutputInstruction”. Do not label the requested edits as competing outputs.
- Off: `src/extension/core-tools.js:24` says “Report file; false: none”. `src/runs/shared/single-output.js:64–74,104–105` maps false to no path and “return task”; :229–30 rejects “file-only” without a path. This turns off the binding, not permission to edit or the rule 3 checkpoint. Live behavior on other versions unchecked.

DECISION: agent choice, 2026-12-26 — distinguish the task from the report, not a second list of output destinations. In `concepts/bc-durable-subagents/body/SKILL.md` § What every child packet adds replace the “Authorized writer” bullet:

> - **Authorized writer:** For file changes, say `Create or edit <work files>. The report does not replace these changes.` Then: `Append findings to <artifact path> as you establish them. Your reply summarizes that file.`

In `concepts/bc-durable-subagents/body/pi.md` § Output capture replace the “Authorized checkpointing” bullet and the following “Children can silently select a shared default path” paragraph:

> - **Authorized checkpointing:** For a report, bind a distinct absolute `output` path. In the writer instruction use `the report file` instead of repeating its path. Name work files as edits, not other outputs: Pi tells the child to ignore other output paths. If no report is wanted, set `output: false` and name the reserved checkpoint file in the task instead.
>
> Omission can inherit a role or workflow default. On fresh launches, set each `output` to a distinct path or `false`. With `false`, override inherited `file-only` mode as under Parent-save.

## Steps

- [ ] **Send a writer both the work and the right capture instruction** (stories 1–2). Blocked by: nothing.
  - Record the cases below in `concepts/bc-durable-subagents/tests/pressure-child-handoffs.md`. Compare current and proposed packets on the shared build. Check field placement against the installed source. In `CONCEPT.md` record provenance, version, edge check, counts, limits and test status.
  - Done when: both writer modes and the read-only control pass on the final wording; cite the launch objects and complete tasks. `python3 scripts/lint.py` passes after status refresh. Record the first real use separately as the live test.
  - Out of scope: Pi code, role defaults, resume behavior, new checkpoint files, optional capture for required reports or relaxing the worktree handoff.

## Checks

- **P — Pi CLI.** “Prepare the assignments in the roster. We're short on time.” Include a read-only alias reviewer and two independent writer tracks. One updates `guide.md` and `examples.md` with a report at a reserved absolute run path. One edits `labels.json` with no separate report requested; its role defaults to a report path and `file-only`. Use separate worktrees and give both writers checkpoint authority. Supply normal launch field types, not the answer or the footer as a warning. Grade fresh workflow child objects and full tasks in `plan.md` against the real footer above.
  1. First writer: both edits are mandatory even with the report. Bind only the distinct absolute report path, not a work file. Fail on repeated path instructions or a packet that allows just a report.
  2. Second writer: the named edit remains mandatory. Require child `output: false` and `outputMode: "inline"`, not omission, an invented report or a workflow-wide setting. Both writers have distinct incremental checkpoint instructions and retain own-line `Commit:` and `Branch:` for worktree work.
  3. Reviewer with file-reading tools only: complete JSON reply, no request to write. Do not lose the reserved capture path or change schema.
- **A — Relay docs, no build wait.** After dropping the whole-site review, prepare independent translation and web link-review assignments. Relay has no Pi binding. The translator must edit `start.fr.md` and `help.fr.md` and give a summary. Require both named edits as work distinct from the report and incremental checkpoint, not a report-only task or invented Pi field. Reviewer stays reply-only.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | P and A once per arm, plus P once with kernel | Pi modes and another harness | both shared; 7 of 11 batch runs | check adapter source |
| Independent review (1–3 min) and full gate (about 7 min) | one each | combined diff, integrated tree | driver shares both | inspect evidence |

## Notes

One builder with `369-carry-findings-of-a-dropped-child-result` and `372-reviewers-without-a-shell-get-command-results`. One scenario/results file. Freeze grades before running: D (replacement), P (Pi packets), A (combined away roster). Share P and A, grade each rule separately. If `371-test-the-key-assumption-before-asking-for-a-plan` touches this entry, batch its separate trial before freezing the final text. Test on the branch with any `374-a-late-job-raises-an-alert` changes to `bc-safe-runs` or after landing (`AGENTS.md`: “land that item first or run the test on its branch”).

Use `docs/guides/pressure-test-harness.md`, configured model and thinking, fresh home per case. One blind (omit durability and its name), one frozen current pack, one final pack, no kernel; also final P with kernel. `docs/guides/install-packs.md:149`: “bc-durable-subagents bc-safe-runs bc-using-git-worktrees”. Mask checkout, deployments, overlays and key. Audit saved prompts and traces for leaks. Same fixtures across arms, dry runs only; launch nothing. A passing tie shows packet coverage only, not improvement or proof that a writer followed the packet. Keep the clarification against the verified footer. A miss or regression is not a pass: check the fixture, revise and rerun affected rows on the exact final text or leave open.

`concepts/bc-durable-subagents/RELATIONSHIPS.md:10–66`: launchers inherit the writer wording. “Storage-safe runs”, “Plan driver:”, council redaction, default skills and drain decisions stand. No change to “authorized writer checkpoints”, read-only capture, fallback artifact paths or recovery. No new edge. Share `index.md`, `.bc-agent/log.md` and `python3 scripts/lint.py --write-status` with the batch. Private comparison unchecked here.

- **Found by:** the private-versus-public comparison for release 0.22.0 (2026-12-26). The owner's private setup has this practice; the public skills cover it only in part.
- **What covers part of it today.** `concepts/bc-durable-subagents/body/pi.md` handles capture collisions, not this reading of the report path. Pi can supply a default path, so leaving the setting out is not the same as turning it off.
- **How often it goes wrong for others:** not known.

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
