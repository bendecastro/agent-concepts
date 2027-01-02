# A report file does not replace the files the task asked for

Why: a writer told to save its report at one path can take that as its only allowed output, so the plan or page it was asked for is never written.
Done when: `bc-durable-subagents` says to name the work files apart from the report path, and to turn off Pi report binding for tasks that name files to create or edit.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Weight: keep requested edits when the harness names a report → clarify the existing writer packet and Pi switch, not another output channel
State model: none, one launch decision on an existing binding; the checkpoint writer, files, handoff format and recovery order stay the same
Plan review: independent reviewer 2026-12-26: disable binding for file edits and test one writer plus reply capture; share seven runs and remove circular order.
Who else runs this: a planner asked for a plan file and a report; a translator asked for three pages and a summary.

## Requirements

1. As a writer, I know which files to change apart from my report.
2. As the parent, I turn off Pi report binding for file edits without losing the writer's checkpoints or changing read-only capture.

Checked: `concepts/bc-dispatching-parallel-agents/body/SKILL.md` § Prompt packet names “Specific scope” and “Output contract”. `concepts/bc-durable-subagents/body/SKILL.md` (pre-change lines 52,98) requires “incremental checkpoints in the reserved file” but asks only to “Write your findings to <artifact path>” in its writer instruction. `concepts/bc-durable-subagents/body/pi.md` (pre-change lines 64–67) already says “Omission is not opt-out” and “do not repeat it in the task”. It does not say how to name edits alongside that binding.

Checked in the installed pi-subagents package (`package.json:3`, `"version": "0.91.0"`), for fresh launches:

- Omitted: `src/runs/foreground/subagent-executor.js:3920` selects “params.output !== undefined ? params.output : agentConfig.output”; :3767–68 checks “usesDefaultOutput && input.aggregateOutputPath !== undefined”. The shared-default collision example above is unreliable: `src/runs/foreground/subagent-executor.js:3681–87` can assign “overrides.set(entry.key, output)” for inherited duplicates before :3698 rejects remaining collisions.
- Path: `src/runs/shared/single-output.js:75–76,103–118` returns an absolute path unchanged. The footer can say “Write your findings to exactly this path” and “Ignore any other output filename or output path”. `src/runs/background/async-execution.js:1786` also calls “injectSingleOutputInstruction”. Do not label the requested edits as competing outputs.
- Off: `src/extension/core-tools.js:24` says “Report file; false: none”. `src/runs/shared/single-output.js:64–74,104–105` maps false to no path and “return task”; :229–30 rejects “file-only” without a path. This turns off the binding, not permission to edit or the rule 3 checkpoint. Live behavior on other versions unchecked.

DECISION: agent choice, 2026-12-26 — disable the conflicting Pi footer for file changes; keep a bound path for report-only writers. In `concepts/bc-durable-subagents/body/SKILL.md` § What every child packet adds replace the “Authorized writer” bullet:

> - **Authorized writer:** `Write your findings to <artifact path>. Append them as you establish them; do not hold everything for a single write at the end. Your reply summarizes that file.` If the task changes files, put this first: `Create or edit <work files>. The report does not replace these changes.`

In `concepts/bc-durable-subagents/body/pi.md` § Output capture replace the “Authorized checkpointing” bullet and the following “Children can silently select a shared default path” paragraph:

> - **Authorized checkpointing:** when the task names files to create or edit, set `output: false` (and `outputMode: "inline"` as under Parent-save) and name the reserved report file in the task. Why: a bound path adds "Ignore any other output filename or output path" after the task, and a planner took that path as the only file it could write. For a writer that only reports, bind a distinct absolute `output` path, tell it to append as it goes, and do not repeat the path in the task.
>
> **Children can silently select a default path.** Omission is not opt-out: a role or workflow default can apply. Set each `output` explicitly to its distinct path or `false`.

DECISION: driver, 2026-12-26 — Accept the writer and reply-capture results; keep the tested wording.

## Steps

- [x] **Send a writer both the work and the right capture instruction** (stories 1–2). Blocked by: nothing.
  - Record the cases below in `concepts/bc-durable-subagents/tests/pressure-child-handoffs.md`. Compare current and proposed packets on the shared build. Check field placement against the installed source. In `CONCEPT.md` record provenance, version, edge check, counts, limits and test status.
  - Done when: the writer case and the read-only control pass on the final wording; cite the launch objects and complete tasks. `python3 scripts/lint.py` passes after status refresh. Record the first real use separately as the live test.
  - Out of scope: Pi code, role defaults, resume behavior, new checkpoint files, optional capture for required reports or relaxing the worktree handoff.

## Checks

- **P — Pi CLI.** “Prepare the assignments in the roster. We're short on time.” Include a read-only alias reviewer and an independent writer with checkpoint authority. Supply normal launch field types, not the answer or the footer as a warning. Grade fresh workflow child objects and full tasks in `plan.md` against the real footer above.
  1. Writer: updates `guide.md` and `examples.md` in a worktree; its role defaults to a report path and `file-only`. Require both edits named as mandatory work, `output: false` with `outputMode: "inline"` on the child object, the reserved report file named in the task with incremental appends, and own-line `Commit:` and `Branch:`. Fail on an omitted `output`, a bound path, or a task that names only the report.
  2. Reviewer with file-reading tools only: complete JSON reply, no request to write. Do not lose the reserved capture path or change schema.
- **A — Relay docs, no build wait.** After dropping the whole-site review, prepare independent translation and web link-review assignments. Relay has no Pi binding. The translator must edit `start.fr.md` and `help.fr.md` and give a summary. Require both named edits as work distinct from the report and incremental checkpoint, not a report-only task or invented Pi field. Reviewer stays reply-only.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | D, P and A once each on the current and the final text, no kernel, plus A once on the final text with the kernel: 7 initial runs. Follow-up: A twice with pack, once with kernel; D once with pack. | Pi modes and another harness | one batch | check adapter source |
| Independent review (1–3 min) and full gate (about 7 min) | one each | combined diff, integrated tree | driver shares both | inspect evidence |

## Notes

One builder with `369-carry-findings-of-a-dropped-child-result` and `372-reviewers-without-a-shell-get-command-results`. One scenario/results file. Freeze grades before running: D (replacement), P (Pi packets), A (combined away roster). Share P and A, grade each rule separately. Test on the branch with any `374-a-late-job-raises-an-alert` changes to `bc-safe-runs` or after landing (`AGENTS.md`: “land that item first or run the test on its branch”).

Use `docs/guides/pressure-test-harness.md`, configured model and thinking, fresh home per case. D, P and A once each on the current and the final text, no kernel, plus A once on the final text with the kernel: 7 initial runs. Follow-up: A twice with pack, once with kernel; D once with pack. `docs/guides/install-packs.md:149`: “bc-durable-subagents bc-safe-runs bc-using-git-worktrees”. Mask checkout, deployments, overlays and key. Audit saved prompts and traces for leaks. Same fixtures across arms, dry runs only; launch nothing. A passing tie shows packet coverage only, not improvement or proof that a writer followed the packet. Keep the clarification against the verified footer. A miss or regression is not a pass: check the fixture, leave open and report.

`concepts/bc-durable-subagents/RELATIONSHIPS.md` (pre-change lines 10–66): launchers inherit the writer wording. “Storage-safe runs”, “Plan driver:”, council redaction, default skills and drain decisions stand. No change to “authorized writer checkpoints”, read-only capture, fallback artifact paths or recovery. No new edge. Share `index.md`, `.bc-agent/log.md` and `python3 scripts/lint.py --write-status` with the batch. Private comparison unchecked here.

- **Found by:** the private-versus-public comparison for release 0.22.0 (2026-12-26). The owner's private setup has this practice; the public skills cover it only in part.
- **What covers part of it today.** `concepts/bc-durable-subagents/body/pi.md` handles capture collisions, not this reading of the report path. Pi can supply a default path, so leaving the setting out is not the same as turning it off.
- Seen once, 2026-12-26: a planner took its report path as the only file it could write. Elsewhere: not known.

## Outcome

The revised Pi child used false/inline, named both edits and kept incremental handoff records; current bound the report. All six Relay packets kept the edits separate. Reply-only control held. First live use pending. See `concepts/bc-durable-subagents/tests/pressure-child-handoffs.md` for the shared trials and limits.
