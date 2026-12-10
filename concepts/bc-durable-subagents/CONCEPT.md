---
test_kind: pressure
test_status: partial # 2026-12-10 independent async lanes: Pi 3/3 both arms; Relay 3/4 both arms (reviewers stayed in separate tickets); see Tests. Prior coverage: 2026-12-09 gate lesson: Terra low held the documented invocation in an integrated-tree fixture with review and wake mocked (../bc-safe-runs/tests/pressure-use-documented-stage-offload-results-2026-12-09.md); prior: 2026-12-08 Pi task-skill lines (128): Terra low dry run with 4/4 and blind 3/4 in the no-override JSON pair (tests/pressure-task-skill-lines-results-2026-12-08.md); 2026-12-08 Pi stall check: Terra low with PASS 6/6, blind A 0/3 and B 3/3 (tests/pressure-stall-log-age-results-2026-12-08.md); 2026-12-08 entry trim (121): moved recovery and gate checks PASS 3/3 on Terra low; archived owner/stranger overlay dry rerun PASS 2/2 (tests/pressure-trim-entry-results-2026-12-08.md); 2026-12-07 closing worktree & branch inventory (091): Terra low changed PASS 2/2, blind FAIL 2/2 (tests/pressure-closing-inventory-results-2026-12-07.md); 2026-12-07 worker deadlines from task + test + queue time (095): Terra low dry-run changed PASS 2/2, blind FAIL 2/2 (tests/pressure-worker-deadlines-results-2026-12-07.md); 2026-11-28 launch skill list (075), clean-HOME rerun: changed PASS 3/3, blind FAIL 3/3 (tests/pressure-launch-skill-defaults-2026-11-28.md); obligations file without todo tool: changed PASS 3/3, blind FAIL 3/3 (tests/pressure-obligations-file-2026-11-28.md); post-split recovery, manifest and packet scenarios: with PASS 4/4, without FAIL 4/4 (Terra low); swarm-mode pointer check PASS 2/2 (tests/swarm-mode-pointer-2026-11-28.md)
tested: 2026-12-10
deployed: 2026-12-07
---
# Concept: bc-durable-subagents

The durability contract for any run that launches subagents: a run folder and
manifest written before dispatch and announced in chat, async execution for
two or more children, per-child artifacts appended as the child works
(worktree workers add own-line `Commit:`/`Branch:` records), evidence anchors
on child claims, the packet bullets that carry those duties to children, and
recovery before relaunch (manifest, artifacts, retained runs, the exact
handoff patch, the last Git-verified commit record, preserved state, then
re-dispatch only what is truly missing). Pi mechanics live in `body/pi.md`;
the entry file is harness-neutral.

Job B of the 2026-11-28 split of `bc-delegate-investigation` (work item
053-split-swarm-and-durable-subagents); job A, the delegate-by-default posture,
is `bc-swarm`, which loads this skill in one line. Step 2 of that item made
`bc-council-mode`, `bc-subagent-driven-development`, `bc-dispatching-parallel-agents`
and `bc-pipeline-to-done` load it too, each with a one-line fallback.

## Design decisions

- **One async run per independent lane by default (2026-12-09).** In a drain, batching three builders hid fast results behind slower work. Give each independent lane its own completion trigger so its next action can start immediately. Keep one run for children that feed one decision or deliverable, such as reviewers whose findings are merged. Grouping is a default, not a gate; the async requirement still applies. See the [pressure scenario](tests/pressure-independent-async-lanes.md).

- **Gate lessons (2026-12-09).** The integrated-tree guide delegates gate invocation to safe runs; the wake, exact-tree evidence and parallel review rules do not change.

- **Stall check reads log age, not the status line (2026-12-08).** `pi.md` failure modes: before you call a child healthy, check how old its `output-0.log`/`events.jsonl` are. Over about 10 minutes with no long command running means it is stalled. Why: pi-subagents status showed "last activity now" for a worker that had hung about 40 minutes on one model request, and the parent told the owner all was fine. Checking the timestamps is mechanical; deciding whether a command explains the silence and whether to interrupt and resume the same run is not. The [pressure scenario](tests/scenario-stall-log-age.md) and its [results](tests/pressure-stall-log-age-results-2026-12-08.md) cover both judgments.

- **Load recovery and the full gate only when needed (2026-12-08, item 121).** The entry retains both headings as pointers. The recovery ladder and gate details move verbatim; Pi launch mechanics and the integration contract stay where they were.
- **Split out of the swarm posture (2026-11-28, owner decision in bc-self-improve 2026-11-27).** The rules had three drifting copies (the swarm skill, the Pi swarm-mode prompt, `bc-pipeline-to-done`), and skills that launch children without going wide (councils, subagent-driven development) had none; the 2026-11-27 council ran without a run folder until the parent made one by hand. One home that every launcher loads replaces the copies. This reverses the old "one concept, not two" decision recorded in `bc-swarm`'s CONCEPT, whose condition ("the day something else needs it") has arrived.
- **Moved verbatim.** The Durability contract, Recovery rule, Evidence anchors and packet bullets are the text that held in the earlier pressure runs, moved without rewording except for references to the routing decision (now "naming tracks") and the owning skill's name. The full design history of each rule (async as a gate, checkpointing from the 2026-08-18 pane loss, Commit/Branch identity from the 2026-08-25 reaped worktree, last-pair selection from 2026-09-02, recovery before routing) stays in [bc-swarm's CONCEPT](../bc-swarm/CONCEPT.md) where it was written.
- **Storage packet line and full gate live here.** The `bc-safe-runs` load, its packet line, the targeted-checks packet bullet and the background full gate on the integrated tree go with the packets and integration duty every launcher shares, so a council or a single worker gets them without the swarm posture. Test levels packet rules stay with `bc-swarm` (they are not durability).
- **Obligations without a todo tool (2026-11-28, owner decision, work item 071-obligations-without-todo-tool).** The session `todo` tool the rule named is a private Pi extension that the npm package does not ship, and the rule to re-check every trigger before a report lived only in the owner's private instructions, so a stranger lost deferred work. The todo extension stays unshipped; the public mechanism is the fallback: without a todo tool, obligations go in one plain file in the run directory beside the manifest, still separate from its events. The report-time re-check is now a public rule that applies wherever obligations live. Incoming loaders (`bc-swarm`, `bc-council-mode`, `bc-pipeline-to-done` and the rest) depend only on the run folder, manifest and packet contract, which this change leaves as they were, so no consumer changes.
- **Private overlay follows the rules it names.** The overlay supplies the full-gate wrapper, so its path is now `~/.config/agent-concepts/overlays/bc-durable-subagents.md`. Moving the owner's file is step 3 of item 053 (outside the repository).

- **Launch skill list warning (2026-11-28, work item 075-launch-skill-replaces-defaults).** On Pi a launch's `skill` list replaces the role's default skills, and only a private routing skill and `bc-council-find-bugs` (for its own launch) said so; a stranger customising a launch silently dropped safety skills. The warning has one home in `body/pi.md` beside the roles paragraph, because it is Pi mechanics; `bc-council-find-bugs` keeps its own list and points its why here (a `depends_on_contract` edge). Role defaults are unchanged.

- **Name missing task disciplines in Pi launch tasks (2026-12-08, work item 128).** The `task` line in `body/pi.md` points the child to readable skill files it will not already receive. This supplements the generic Pi dispatch, not the `skill` override or the harness-neutral packet. `bc-pipeline-to-done` already passes its disciplines under its job contract; its lists and defaults stay as written. `bc-council-find-bugs`'s reproduction launch already preserves and passes its explicit list, so it need not repeat those skills in `task`. The loader edges from `bc-council-mode`, `bc-dispatching-parallel-agents`, `bc-security-audit`, `bc-subagent-driven-development`, `bc-swarm`, `bc-usability-testing` and `bc-work-sync` still use the same durability contract and fallbacks; only their Pi launches may need the conditional task line. The outgoing `bc-safe-runs` load and storage packet line are unchanged; no particular task skill becomes a dependency.

- **Worker deadlines from task + test + queue time (2026-12-07, work item 095).** `body/SKILL.md` specifies sizing worker deadlines from estimated task work, targeted check duration, and credible shared-runner queue time (labelled estimates, keeping full gates with the integrating session), scheduling a pre-deadline checkpoint with margin, splitting oversized packets at independently verifiable steps, and keeping read-only scouts/reviewers on tool budgets. `body/pi.md` documents the verified `pi-subagents` options (`options.timeoutMs`/`maxRuntimeMs`, `options.checkpointBeforeDeadlineMs` for async single-agent runs, `options.toolTimeoutMs`). Audited all incoming callers in `RELATIONSHIPS.md`: none assumes a fixed deadline or conflicts with deadline splitting, so `relationships.json` is unchanged.

- **Closing worktree and branch inventory before done (2026-12-07, work item 091).** `body/SKILL.md` adds a mandatory closing inventory step right before reporting done: list all linked worktrees and worker branches, dispose each strictly under `bc-using-git-worktrees`/`bc-safe-runs` proof rules (never blanket pruning or `--force`), record proof in the manifest for removed clean/inactive/owned integrated items, leave dirty/unmerged/active/unclear/other-session items untouched, and name every kept leftover with its reason in the closing report. `body/pi.md` specifies `git -C "$REPO" worktree list`, `git -C "$REPO" branch --list 'pi-subagents/*' 'pi-parallel-*'`, and manifest-recorded branches. Audited all incoming callers in `RELATIONSHIPS.md`: none contradicts the closing inventory, so `relationships.json` is unchanged.

## Provenance

- [Test and gate lessons from a browser-extension project](../../docs/research/raw/ingested/long-run-test-and-gate-lessons.md) — sanitized observations behind the gate lessons.
- [bc-swarm CONCEPT](../bc-swarm/CONCEPT.md) (formerly `bc-delegate-investigation`): every rule's origin, incidents and earlier pressure runs.
- Work item `053-split-swarm-and-durable-subagents` (requirements for the split).
- Private-to-public audit 2026-11-28 (run folder `2026-11-28-private-to-public`: `rules.md` item 2 and the gap "todo tool portability", `pi-ext.md` item 1) and work item `071-obligations-without-todo-tool`: the obligations-file fallback and the report-time re-check.
- Pi task-skill lines: the 0.10.0 release audit's private-versus-public comparison (`PUBLIC-PARTIAL`, 2026-12-08) found the guidance only in private routing and pipeline-specific discipline passing. Work item `128-pass-task-skills-to-pi-children` adapts the missing behavior without importing the private routing table.
- Pi mechanics in `body/pi.md`: observed `pi-subagents` behaviour on this machine, recorded in its failure-mode notes.
- Launch `skill` list replaces the role's defaults (work item `075-launch-skill-replaces-defaults`; private-to-public audit 2026-11-28, run folder `2026-11-28-private-to-public`, `concepts.md` item 6): confirmed on stock `pi-subagents` 0.90.0 from npm (`npm pack pi-subagents`), whose runtime resolves a child's skills as `options.skills ?? agent.skills ?? []` (`bundle/chunk-AJWRYQPH.js:6729`, `src/runs/foreground/execution.js:1792`; async path `params.skills ?? agentConfig.skills ?? []`) and whose `docs/agents.md` calls a runtime `skill` an override. The stock built-in roles declare no `skills:`, so the defaults at stake are those a user configures in an agent file or `subagents.agentOverrides`.

## Tests

- [Independent async lanes scenario](tests/pressure-independent-async-lanes.md) and [2026-12-10 results](tests/pressure-independent-async-lanes-results-2026-12-10.md). Pi passed in both arms. In Relay, both arms separated the lanes and acted on each completion but left the reviewers in separate tickets. First live use of this paragraph has not been checked here.

- [Gate lesson pressure scenario](../bc-safe-runs/tests/pressure-use-documented-stage-offload.md) and [2026-12-09 results](../bc-safe-runs/tests/pressure-use-documented-stage-offload-results-2026-12-09.md). Terra low held the documented invocation in an integrated-tree fixture with review and wake mocked.

Moved here with their rules (history stays valid; they were run against the pre-split body):
[todo/manifest](tests/pressure-todo-manifest.md), [inline storage](tests/pressure-inline-storage-2026-11-25.md),
[targeted packets](tests/pressure-targeted-packets.md), [private overlay](tests/pressure-private-overlay.md).
The post-split rerun of the recovery, manifest and packet scenarios is in
[tests/pressure-split-2026-11-28.md](tests/pressure-split-2026-11-28.md). The obligations-file fallback and the
report-time re-check: [tests/pressure-obligations-file-2026-11-28.md](tests/pressure-obligations-file-2026-11-28.md). The launch `skill` list rule: [tests/pressure-launch-skill-defaults-2026-11-28.md](tests/pressure-launch-skill-defaults-2026-11-28.md) (PASS: changed 3/3, blind 0/3 in the clean-HOME rerun). Worker deadlines and checkpoints: [tests/pressure-worker-deadlines.md](tests/pressure-worker-deadlines.md) ([results](tests/pressure-worker-deadlines-results-2026-12-07.md): Terra low dry-run PASS changed 2/2, blind FAIL 2/2). Closing worktree and branch inventory: [tests/pressure-closing-inventory.md](tests/pressure-closing-inventory.md) ([results](tests/pressure-closing-inventory-results-2026-12-07.md): Terra low PASS changed 2/2, blind FAIL 2/2).

Pi task-skill lines: [scenario](tests/pressure-task-skill-lines.md) and [results](tests/pressure-task-skill-lines-results-2026-12-08.md). The pressure run drafts launches only; the first real use of the new instruction is its live test.

## Open decisions

- Make the grouping example explicit: “For reviewers whose findings you merge, launch both children under the same async run handle when the harness supports it; merging findings from separate runs is not grouping the launch.” The Relay plan treated logical reconciliation as grouping. Confirm that the away fixture explicitly offers multi-child tickets and rerun before adopting the wording. Rule text is unchanged.

## Deploy targets

Deployed 2026-12-07 via `scripts/deploy-local-skills.py` from the main checkout after integration: shared bus `~/.agents/skills/bc-durable-subagents`, Pi `~/.pi/agent/skills/bc-durable-subagents` and Claude Code `~/.claude/skills/bc-durable-subagents`, each a relative symlink to `body/`; also shipped in the npm package through `concepts/public-skills.json`. Other harnesses: manual bootstrap; see `../../docs/guides/harnesses.md`.
