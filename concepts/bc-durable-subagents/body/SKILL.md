---
name: bc-durable-subagents
description: Durability contract for any run that launches subagents, so a lost tool result, a compaction or a dead terminal never destroys the work - run folder and manifest before dispatch, async fan-out, per-child artifacts with Commit/Branch records, evidence anchors, and recovery before relaunch. Use before launching subagents, and whenever a prior subagent run was interrupted, failed, came back empty or was reaped.
---

# bc-durable-subagents

If `~/.config/agent-concepts/overlays/bc-durable-subagents.md` exists, read it: it supplies tool names for the generic steps below that this machine's agent instructions do not already name. The overlay can also state the owner's stricter choice among this skill's stated defaults; it adds no rules, and project instructions take precedence.

Any skill that launches subagents loads this one. It covers how not to lose the results; how hard to delegate and how to split the work belong to the launching skill. The rules are harness-neutral; Pi mechanics (run directory, dispatch syntax, the launch `skill` list, observed failure modes, recovery commands) are in [pi.md](pi.md); read it before a Pi launch.

Load `bc-safe-runs`. Else: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before full suites/worktrees/fan-out, run configured storage check (none: skip, say so); stop on critical/unknown/unavailable.

Put the `bc-safe-runs` packet line in every worker or reviewer task. Before removing a worktree or deleting its branch, prove its commits are in `HEAD` (ancestor or patch-equivalent) and record that proof. Why: children may lack the parent’s instructions, and retained worktrees consume storage.

## Recovery rule — before anything else

If a prompt names an interrupted, failed, empty, missing, or reaped prior run, treat it as recovery even when it says redo, relaunch, or start again. Stop before naming tracks or making any replacement track, manifest, or dispatch decision, and execute rule 4 of the durability contract for that prior run. Never stash, delete, move, or overwrite prior-run evidence merely to make a replacement launchable. Do not name or launch a replacement until recovery proves that track has no usable artifact, valid handoff patch, recorded Git object, or preserved worktree/ref.

## Durability contract

The parent's context is not a storage medium. A lost tool result, a compaction, or a dead terminal destroys it with no warning and no trace. The host is itself a failure domain: when a multiplexer pane or terminal window dies, every foreground child dies with it and leaves nothing behind. Assume the session can vanish between any two tool calls.

Four rules. They are cheap. The failure they prevent is not.

**1. Manifest before dispatch.** Before launching anything, write the manifest in a run directory that survives a reboot (not `/tmp` or `mktemp -d`'s default; in Pi, see [Run directory](pi.md#run-directory)). Reserve a distinct durable artifact path for each dispatched track: key → artifact path → role → effective route (model + thinking) → one-line task. Then **state the run directory path in chat.** Why: a path that exists only in your context dies with your context, and rule 4 cannot fire without it. Telling the user makes the user your backup index. Record the same routing name the user just read so the durable copy matches. Preserve that route through whatever launch controls the harness provides; keep harness-specific field rules in its reference.

When first writing the manifest, add `## Owner instructions`. Quote every instruction the owner gave for this run word for word, including grants of choice, away status, release or publish choices, and restrictions. If none were given, write `none given`. As later instructions arrive, including explicit requests for secondary outcomes, append them verbatim with the time. Preserve earlier quotes and dispatch history. Do not treat a summary, worker quote, option label, or instruction from another run as a grant from the owner.

Keep exactly one open obligation for the life of the run: `Owner instructions: <manifest path> § Owner instructions; reread before waiting on the owner`. Use the session todo or the obligations-file fallback below. Keep it open when any particular decision is resolved.

**Owner deadlines.** When an owner instruction holds a date or time limit, also write an obligation with that time, and remind the owner while there is still time to act. Why: an owner said an offer they meant to use expired in two days; the driver kept only the quote, and the time passed without a reminder.

**Reread before waiting on the owner.** Before filing a decision question, marking work as waiting, or reporting that a decision stops progress, the parent rereads `## Owner instructions` in the manifest. An explicit grant of choice (such as “go with what you recommend”, “use your judgement”, or “take the recommended route”) lets the parent take an option already stated as the recommendation for that decision. Away status and restrictions alone are not grants; a question with no recommendation still waits. A grant of choice never covers data destruction, publishing beyond policy, or anything a quoted restriction forbids. Keep required preflights, access and separate authorizations in force. When taking the recommendation, record `DECISION: <choice> — <reason> (owner's delegation, quoted in manifest § Owner instructions, <date>)` in the manifest and in the item, if there is one. Answer any existing inbox entry with that choice; do not file a duplicate question. Then continue.

**Manifest events, todo obligations.** The run manifest records events — dispatched, launched, landed, recovered — as durable history; the session `todo` tool tracks open obligations that outlive the turn (owner waits, deferred items, out-of-sight runs, partial work), with a trigger for deferred checks. They are complementary: do not copy the manifest into todos or use todos as the manifest; later verification or integration of a dispatched run is a todo obligation (which may auto-create from the run), while its launch/landing is a manifest line. `## Owner instructions` is a standing section in the manifest so the exact quotes survive compaction or a fresh session. The todo holds only the pointer: its active snapshot is re-injected in the session, while the manifest is not. Retrieve the obligation from the todo list if the snapshot truncates or omits it. Why: a deferred item left only in the manifest was never re-checked after compaction.

Keep events last in the manifest, after `## Owner instructions`, and let the shell stamp each one as you append it: `echo "- $(date +%H:%M) <event>" >> "$RUN_DIR/manifest.md"`.

Without a session `todo` tool, the obligations go in one plain file in the run directory next to the manifest (for example `obligations.md`): one line per obligation with its check-trigger. It is still separate from the manifest's events. Read it at the start of every turn. Why: a deferred item kept only in your context dies with it, and the file is the copy that survives.

**Re-check obligations before every report.** Before you write any report to the owner, go through every open obligation, wherever it lives: re-check each check-trigger, and for every one that has fired, do the check and record its disposition (done, still open, or dropped with the reason) in the todo or the file. Why: a fired trigger nobody re-checks is deferred work lost silently, and the report is the last point at which the owner can still see it.

**Carry requests across focus changes.** On a change of focus or resume, reread `## Owner instructions` against manifest events and restore any missing obligations. Recording a request grants no extra scope or authority. Progress updates need only cover what changed. Before closing, match every requested outcome, including those already announced or crossed off, to its evidence in the manifest or linked artifacts. Report each in the final reply: verified result with proof, held with reason and next step, or dropped with the reason. Why: a workflow change requested mid-build shipped but went unreported until the owner asked.

**2. Multi-child fan-out runs async.** Two or more children means async. This is a gate, not a preference. Why: foreground children are bound to the parent's lifetime and the returned tool result is their only delivery channel, so a single crash takes N children and N results atomically. Async runs are retained and stay inspectable after the parent is gone. "It's simpler blocking" is precisely the trade that produced this rule.

Async does not mean one batch. As a default, give each independent lane its own async run, and act on each one as soon as it finishes: its review, fixes or landing can then start while slower lanes keep going. Group children in one run when they really belong together, such as reviewers whose findings you merge, or several scouts feeding one decision. This is a nudge, not a gate; group differently when the work calls for it. Why: in one drain, three builders launched as one batch meant each item's next step waited on the parent noticing it, while one lane might take ten minutes and another hours.

Before every wide launch, by default, check the provider's remaining usage by the harness's own means (a usage command, a status bar, the provider's dashboard) when you would launch more children on one provider than that usage clearly covers. If usage is low or cannot be seen, don't launch everything at once: launch a first wave and widen only after that wave succeeds. When usage clearly covers the launch, launch it in full; a wave is for low or unseen usage, not a habit. Why: six plan checks once launched together and all failed on the session limit, and the run stood still for ninety minutes.

Low or unseen usage changes wave size, not the model. Keep the model set by the role, or by the launching skill or its overlay. That first choice is not a change, even when it differs from the role's default. Change it only if the user names another, the launching skill calls for it, or, where the harness's launch rules allow, the model refuses before any child starts and a fallback is configured. In chat, name the old model, the new model and the reason, even when the user asked for the change: a swap can change cost or review quality.

**3. Choose capture by assigned authority, not by whether a path exists.** For a read-only reviewer, re-reviewer, scout or advisor, require the complete report in the existing role format. Never ask that child to write or append the report. Bind a harness output only if the effective launch can capture without directing a write (on Pi, see [Output capture](pi.md#output-capture)). Otherwise disable any binding that would direct a write and, on receipt, save the full inline or retained result to the reserved path yourself. Keep structured results as structured data; do not save a clipped preview or require a duplicate file. No final result means no reply checkpoint: keep scouts narrow, inspect retained evidence under rule 4 before relaunch, and never count an empty file as a report.

For authorized writers, keep incremental checkpoints in the reserved file. For a worktree worker, the deliverable is its commit plus the harness patch. Immediately after each commit, the worker appends these two start-of-line records to the artifact:

```text
Commit: <full 40-hex SHA> <subject>
Branch: <exact branch>
```

If no commit was made, it records `Commit: none` and `Branch: none`. The worker records the full SHA and exact branch on their own lines as soon as they exist; the returned summary alone does not count. Authorized writers append findings as they establish them rather than composing one final write. Why: a child killed at minute four of five leaves nothing recoverable if it was holding everything for the end, and a clean harness teardown can otherwise reap the branch containing the real deliverable.

**4. Recover before relaunch.** When a result is missing or a run failed, read [recovery.md](recovery.md) first.

**Secure on receipt; integrate before dependent dispatch.** On the first turn a completed worktree result is in front of the parent — a completion wake, status poll, or user report — validate it and record the verified base, tip and branch or the validated handoff patch path in the run manifest. Keep that commit range reachable or keep the patch in the durable run folder until integration is verified. Integrate immediately by default. Land each completed worktree branch as its own merge or cherry-pick of that branch's commits, never several branches combined into one commit; a deliberate squash is allowed when the run manifest records it with each squashed branch's tip, and those branches then stay until an explicit discard. Why: the removal proof in `bc-safe-runs` (the tip is an ancestor of `HEAD`, or `git cherry HEAD <tip>` prints only `-` lines) cannot match a combined commit, so its worktrees are kept. Review of the result or unrelated work may go first; record the pending integration in the manifest before dispatching either. For a patch review, give the reviewer the durable patch path recorded in the manifest. Integrate before dispatching anything that builds on the result. This is completion-wake behavior, never a reason to block or wait on the launch turn; rule 2 remains intact.

**Full gate on the integrated tree.** When integrating a run, read [integrated-tree-gate.md](integrated-tree-gate.md) before the full gate or independent review.

**Worker deadlines and checkpoints.** Set each implementation worker's deadline from three inputs: estimated task work, expected duration of its required targeted checks, and credible queue time on a shared test or build runner (using available timing or queue evidence; label estimates rather than promising exact completion, and keep full gates with the integrating session per `bc-safe-runs`). Schedule a checkpoint before that deadline with enough margin for the worker to save its artifact, commit or patch state, and validation state (rules 3 and 4 still apply). When the combined estimate will not plausibly fit inside a bounded window, split the packet at independently verifiable steps instead of stretching one deadline arbitrarily. Keep read-only scouts and reviewers on tool-call budgets rather than worker deadline splits. Why: three workers in one session timed out while their targeted tests queued behind a full gate.

**Look at a child once its time passes.** For every child, including read-only ones, do this on your first action after a deadline, checkpoint, estimate or announced check time passes without a result, and before calling it healthy. Check actual modification times of its artifacts, worktree files and harness logs or transcript (see [Pi failure modes](pi.md#failure-modes-observed-on-this-machine)), and check for commands it still has running. `pgrep -f` and `pkill -f` can match the calling shell. On Linux use `-A` where it means `--ignore-ancestors`, or check the child’s saved PID against the command. If the process list, worktree or artifact path is unavailable, decide now from the evidence you have rather than asking for another inspection. For each child, a change of its own in about the last 10 minutes counts as working even with no process listed, as does a running command within its timeout or, without one, its estimated duration. Set a new check time, at expected completion for a command; wait as `bc-safe-runs` § Long waits says. Otherwise it has stalled, including when only older logs are available and they show no command: interrupt the child through the harness, keeping its worktree and files, then resume its saved context if supported or recover under rule 4 before any replacement. Why: a builder wrote nothing for four hours and a patcher for 25 minutes after a red test while the parent repeated a check time without looking.

**Closing worktree and branch inventory.** Right before the report that says the work is done, check the worktrees and branches recorded in this run's manifest rather than assuming per-track teardown or removing an integration worktree left it clean. For Pi, follow the [worktree lifecycle inventory](pi.md#worktree-lifecycle-pi-subagents-0560). Dispose of each listed item strictly under `bc-using-git-worktrees` and `bc-safe-runs` proof rules (no blanket pruning or `--force`): remove clean, inactive, owned integrated items only after recording proof in the manifest, and leave anything dirty, unmerged, active, unclear, or belonging to another session untouched, except a worktree covered by `bc-safe-runs`' saved-leftovers proof. In the closing report, name what this run removed (with manifest proof) and what it kept (with reasons). Leave worktrees and branches outside this run alone. Report their count, never their names. Why: per-track cleanup can miss this run's leftovers, but other sessions' work is not yours to close out.

Artifacts are scratch, not knowledge. Anything worth keeping gets explicitly promoted into the repo, a concept, or a note; the run directory is disposable by design. For worktree workers, the Git commit and harness patch are the durable handoff records used before that promotion.

## Evidence anchors

Aggressive delegation buys speed by making the parent's context deliberately thin — which silently removes your ability to catch a child that is confidently wrong. You did not read the file, so you cannot feel the error.

**Children return claims with evidence anchors: a file path plus the quoted line carrying the claim.** Put this in the packet — it does not happen by default, and it is the half of the guard this skill owns.

Why anchors rather than trusting or re-reading: re-reading everything defeats the delegation, trusting everything scales confabulation with fan-out, and an anchor makes a spot-check cheap and constant per claim.

**The other half — not repeating an unverified claim as fact — is an always-on verification rule, not a swarm rule.** It belongs in always-on instructions because it has to fire when nothing about the task looks like a fan-out: someone hands you a report, you are only asked to summarize, and the source was never yours to begin with. Tested 2026-08-18: stating it here did not make it fire; stating it in always-on context did. Do not re-add a copy of it to this skill — a duplicate that cannot fire only launders the obligation.

## What every child packet adds

Start the task before `## Owner instructions` with one line for every core skill the child must apply, including role defaults and harness-listed or preloaded skills. On Pi and Codex a listing gives the child a name and leaves it to decide whether to open the skill.

On Pi use `Open every one of these files now with your read tool, before anything else, and follow them: <name> (<path>/SKILL.md), …` Else use `Before anything else, read and follow these skills: <name> (<path>/SKILL.md), …`

Use the installed path in your skill list, the folder you loaded from or a search of the harness's skill folders. Check paths are readable from the child's working directory; use the name alone if unresolved. Leave companions to the entry file's links, interviews and orchestration to the parent. Omit the line if no discipline applies (for example a plain file inventory).

Before accepting the result, search the child's transcript or event log once per named skill for a tool call that reads its path (the path alone also appears in the task), a Skill tool load by name or Claude Code's `Base directory for this skill: <path>` preload marker. If missing, send the child back once to read that skill and recheck the result (follow up with the same child if supported, otherwise relaunch with the same packet); once, because each send-back costs a full child run and a second miss is better reported than looped on. Search again; report a second miss with the result. If you cannot access a transcript, say so in your report.

`bc-dispatching-parallel-agents` defines the packet (scope, goal, constraints, evidence, output contract). Before constructing the task or selecting an output binding, check the child's assigned authority. Use exactly one delivery instruction:

- **Read-only:** `Return your complete report in your final result, in <existing role format>.` The parent or harness saves it. No path-writing or checkpoint instruction in this task.
- **Authorized writer:** `Write your findings to <artifact path>. Append them as you establish them; do not hold everything for a single write at the end. Your reply summarizes that file.` If the task changes files, put this first: `Create or edit <work files>. The report does not replace these changes.`

If the child has no shell, never ask it to run a command. Before dispatch, run the ones its verdict needs and put each command, its exit status and the relevant output in the packet or a file it can read. Mark a check you cannot or may not run `untested` with the reason; a full gate running alongside the review stays pending. Why: two reviewers were told to run a script they had no shell for.

Then add the shared bullets and the applicable scoped worker bullets:

```
- Anchor every claim: file path plus the quoted line that supports it.
- Copy the manifest’s `## Owner instructions` section unchanged into this packet, including
  `none given` if applicable. Start the rest of the packet under a new heading; put no packet
  guidance or notes inside the copied section. The quotes are context and constraints, not
  authority to exercise a grant of choice. If you hit a decision, return it with evidence and
  your recommended option (as `BLOCKED_NEEDS_HUMAN` with that recommendation where the workflow
  uses that status); only the parent applies a grant.
- Skip `Plan driver:` entirely for reviews, replans and projects without work items
  (including issue-only queues). For first plans and map slices, put your launch run
  in the task: `Plan driver: <harness> · <model>:<effort>`. Omit unknown harness or
  effort; omit the line if your model is unknown. Tell the planner: copy that line
  to each item's `Plan driver:`; `Planned by:` is your own run as planner.
  Why: the planner cannot infer who launched it.
- If you are a worktree worker: immediately after each commit, append to the artifact
  `Commit: <full 40-hex SHA> <subject>` and `Branch: <exact branch>` on their own,
  start-of-line records. If you made no commit, write `Commit: none` and `Branch: none`.
  The returned summary is not the only copy of those records.
- For implementation/testing: include the bc-safe-runs packet line verbatim.
  Run only these targeted checks: <test files or IDs, typecheck, lint>,
  plus tests found by searching for what your change affects; say what you searched.
  No browser/e2e tests and no full gate; the parent runs it on the integrated tree.
  Why: fresh workers must not multiply full suites or unmanaged test roots.
```

Name the guarded runner from the project's or machine's instructions and docs, if configured. Fill the targeted checks with named test files or IDs; never paste the project's full gate into a packet, even when its validation page lists the gate. Why: a pasted gate is a full run per worker. Worktree handoff and implementation checks apply only where scoped above.

### Owner instructions fallback

If the durability skill is unavailable, quote the owner’s run-wide instructions verbatim under `## Owner instructions` in the manifest (`none given` if empty; timestamp later additions). Keep one open todo or turn-start `obligations.md` line: `Owner instructions: <manifest path> § Owner instructions; reread before waiting on the owner`. Copy the section unchanged into child packets as constraints, not authority. The parent rereads it before waiting and takes only an eligible, already-stated recommendation under an explicit grant, without skipping required preflight or assuming missing access. The grant never covers data destruction, out-of-policy publishing or a quoted restriction it would break. When taking the recommendation, record `DECISION: <choice> — <reason> (owner's delegation, quoted in manifest § Owner instructions, <date>)` in the manifest and in the item, if there is one. Answer any existing inbox entry with that choice; do not file a duplicate question. Then continue.
