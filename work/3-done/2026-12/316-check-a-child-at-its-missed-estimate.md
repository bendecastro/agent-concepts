# Check a child at its missed estimate

Why: In drain 2026-12-20-triage-and-drain a builder ran about 4 h 50 min (launched about 23:40, returned 04:31) on a step planned to take far less while the driver kept repeating its own unchanged check time, and a post-review patcher stalled about 25 minutes before the driver looked. Nothing told the driver what to check when the time it had given for a child passed.
Done when: `bc-durable-subagents` says what the launching session does when the time it last gave for a child (a deadline, checkpoint, estimate or announced check time) passes without the child's result: find when the child last changed anything and whether a command it started is still running, give a child that is still working a new check time, and interrupt a child that has stalled while keeping its work. A paired dry run shows the unchanged skill fails the builder replay and the changed skill holds it in 2 of 2 runs. Alternatively, the unchanged skill already holds the replay in 2 of 2 runs and the item is dropped with that evidence.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-21-agent-concepts-triage-drain-session (owner's report folder), proposal 2; owner picked it 2026-12-21
Who else runs this: a Claude Code session on a web app that sends one background worker to run a 40-minute browser suite — when the check time passes, the parent sees the suite still inside its expected run time and sets the next check for when the suite should end, instead of interrupting it; a session in another harness that sends a read-only scout over a data-processing repository — the parent reads the time of the scout's transcript file and, when nothing has changed for over 10 minutes and no command is running, interrupts the scout and recovers its retained output under rule 4 before any relaunch. A run that launches no children never meets the rule.
Planned: bc-draft-to-ready 2026-12-21
Dependencies: none new
Planned by: pi · anthropic/claude-opus-5-5
Weight: two stalls in one drain, each costing between 25 minutes and four hours of a lane → one paragraph in `body/SKILL.md` after Worker deadlines and checkpoints, and the last two sentences of the existing Pi stall paragraph in `body/pi.md` replaced by the Pi file names and the Pi form of interrupting, so the threshold lives in one place; 10 dry runs. Considered and not built: a monitor script or watchdog (the check is a few file times and a process list the parent can read itself); a rule in `bc-ready-to-done` (any parent with children meets this, not only drains); a kernel rule (only runs with children need it); a wake armed at every estimate (in both incidents the parent was active and did not look; add one when a run shows an estimate passing with no parent turn at all); a separate rule against repeating check times (the kernel's quiet-progress rule owns replies; "give it a new check time" removes the stale time at its source); and the earlier plan's "message the child first" branch (see Requirements § Decisions, 3).
State model: none, the change adds a check the parent makes from file times and a process list; no item fields, stored state, writers or transitions change
Plan review: reviewer · anthropic/claude-opus-5-5:high, approve with non-blocking notes 2026-12-21 (round 1; notes applied); re-reviewer · openai-codex/gpt-6.3-astra:medium, approve 2026-12-21 (round 2)
Rounds: 0 blocking reviews, 2 replans

## Requirements

### Problem

This happened twice in one drain on 2026-12-20/21. The run manifest is kept on the owner's machine; an independent plan check confirmed both timelines against it (see the evidence section below).

- **Builder, about four hours.** A builder for one step was launched at about 23:40. The newest file in its evidence folder is from 00:16, and it returned at 04:31, so nothing it wrote changed for over four hours. Throughout, the driving session was active (other lanes landed) and kept posting the same check time for it, but never looked at the child's evidence folder or processes. No child had an announced estimate; what passed was the check time the driver had announced itself.
- **Post-review patcher, about 25 minutes.** After one red test run the patcher wrote nothing and ran no process for about 25 minutes. When the driver finally inspected its worktree, the fix was half applied; the driver stopped it and finished the remaining mechanical fixes itself.

What exists today, read 2026-12-21:

- `concepts/bc-durable-subagents/body/pi.md:80`, "“Last activity now” does not mean the child is working.", is a stall check for Pi only: "Before you call a child healthy, check when its `output-0.log` and `events.jsonl` (in the run's `Dir:`) last changed. If neither changed for more than about 10 minutes and no long command shows in the log, treat the child as stalled: interrupt it, then resume the same run so its worktree and uncommitted files are kept." Neither incident met it: the parent was a Claude Code session, so the Pi files did not exist, and the parent never called the child healthy; it just kept waiting.
- `concepts/bc-durable-subagents/body/SKILL.md:65`, **Worker deadlines and checkpoints**, sets a worker's deadline and checkpoint at launch and says "Keep read-only scouts and reviewers on tool-call budgets rather than worker deadline splits." Nothing says what to do once a time passes.
- No other body owns this moment. Searched `concepts/*/body` with `rg` for stalls, last activity, check times and heartbeats on 2026-12-21: hits only in `agent-kernel` (quiet progress replies, and "do not fail or stall on the missing workspace"), `bc-safe-runs` § Long waits (how to wait on a command), and `bc-ready-to-done/body/SKILL.md:150` (long checks wait as `bc-safe-runs` says). None covers a child's progress.

### Solution

**Home:** `concepts/bc-durable-subagents/body/SKILL.md`, a new bold-led paragraph directly after **Worker deadlines and checkpoints** (line 65). That paragraph sets the times at launch; the new one says what happens when one passes. It applies to every child, read-only ones included.

**Intended wording.** The builder may tune it in the step before freezing it, within the decisions below:

> **Look at a child once its time passes.** When the deadline, checkpoint, estimate or check time you last gave for a child passes without its result, and before you call any child healthy, find when it last changed anything: the newest file time in its artifact, its worktree and the harness's log or transcript for it (for Pi, see `pi.md` § Failure modes observed on this machine, as a link in the body), and whether a command it started is still running. A child is still working if something of its changed in about the last 10 minutes, or if a command it started is still inside its expected run time (the command's timeout, or your estimate when it has none). Give it a new check time; for a command, make that the time the command should end, and wait as `bc-safe-runs` § Long waits says. Otherwise it has stalled: interrupt it in a way that keeps its worktree and files, then resume the same child where the harness can, or recover its work under rule 4 before anything replaces it. Why: in one drain a builder sat four hours with nothing written, and a patcher sat 25 minutes after a red test run, while the parent repeated the same check time without looking.

**`body/pi.md` change:** in "“Last activity now” does not mean the child is working" (line 80), keep the incident and the warning about the status line. Replace its last two sentences (the 10-minute threshold and the action) with one or two sentences saying: on Pi, the files for the check in `SKILL.md` (linked to its Durability contract section) are `output-0.log` and `events.jsonl` in the run's `Dir:`, and a running command shows in that log. To interrupt and resume, use `subagent({ action: "interrupt", id })` and then `subagent({ action: "resume", id })` on the same run, never `stop`, which cannot be resumed. Before writing it, the builder confirms three things in the installed pi-subagents docs (`docs/tool-reference.md`) and writes the form they give:

- that an interrupted run is resumable;
- that a child of a multi-child async run is resumed by passing `index` (0.90.0 `:382`: "Multi-child async runs … can be revived by passing `index` to choose the child");
- whether `resume` needs a `message` (0.90.0's examples pass one).

If the docs say otherwise, it writes what they say.

### Decisions (agent judgment, 2026-12-21)

1. **Trigger: the time you last gave.** The trigger covers a deadline, a checkpoint, an estimate and an announced check time. The earlier draft named only "estimate or checkpoint", and the plan check showed that no child in the incident had one (read-only children get tool budgets, not deadlines, per `SKILL.md:65`). The time that passed was the driver's own check time. "Before you call any child healthy" is carried over from `pi.md:80`, so the earlier stall test still covers its case. The check runs the first time the parent acts after the time passes; nothing here arms a wake (see Weight).
2. **Two outcomes only: working or stalled.** A child is working when something of its changed in about the last 10 minutes, or when a command it started is still inside its expected run time. Both get a new check time; for a command, that is when the command should end. Every other child has stalled. "Expected run time" covers a command with no timeout (the plan check's minor finding). The 10 minutes is the threshold from `pi.md:80`, kept so the number has one home. It was chosen after a 2026-12-08 incident and has never been tested near the boundary. The fixtures stay far from it (2 min, 30 min with a command, about 3 hours), and the results file records that as a limit.
3. **No "message it first".** The earlier draft had the parent message a stalled child before stopping it. That branch made two cases with no covering run (a child already messaged that still has not moved, and harness differences in messaging). It also contradicted the Pi regression scenario, which expects interrupt and resume. There is no evidence that a message helps a child that has not moved. On Pi a steer is delivered only at the child's next tool boundary: pi-subagents 0.90.0 `docs/configuration.md:486` says "a steer cannot land inside one" tool call, and `docs/tool-reference.md:404` reports a `delivered` receipt only when the child consumed it. A child stuck in one model request (the 2026-12-08 case) never reaches that boundary. Interrupting with the work kept loses nothing, so a stalled child is interrupted.
4. **"Interrupt", not "stop".** On Pi, `stop` ends a run for good ("It is not a resumable pause; stopped runs should be restarted as new runs", `docs/tool-reference.md:393`), while `resume` revives a "paused, completed, or failed" child (`:380`). The skill says "interrupt in a way that keeps its worktree and files", and `pi.md` names `interrupt` then `resume`. The skill and its Pi file then mean the same thing, which was another minor finding of the plan check.
5. **Recovery is not restated.** Where the harness cannot resume, rule 4's order (`body/recovery.md`) applies before anything replaces the child.
6. **Must not:** no polling or sleep loop (`bc-safe-runs` § Long waits owns waiting, and the paragraph points to it rather than paraphrasing it, which was another minor finding of the plan check). No extra reply to the owner: the kernel's quiet-progress rule decides replies, and interrupting a child is a change worth one.
7. **Not covered:** a child with nothing that can be dated. Pi keeps `output-0.log` and `events.jsonl` (`pi.md:80`). Claude Code appeared to keep one JSONL transcript per subagent in the session's `subagents/` folder. This was seen on the planning machine on 2026-12-21 only; it is unverified for other installs and versions, and no part of the plan depends on it. No incident involved a child without such a file. The default (no change seen, so stalled) applies, and no separate branch is added.

### Relationships

`concepts/bc-durable-subagents/RELATIONSHIPS.md` (read 2026-12-21) has one outgoing edge, which loads `bc-safe-runs` for long waits among other things. The paragraph's pointer to § Long waits is already covered by that edge. It has incoming edges from `bc-council-find-bugs`, `bc-council-mode`, `bc-dispatching-parallel-agents`, `bc-ready-to-done` (two), `bc-security-audit`, `bc-subagent-driven-development`, `bc-swarm`, `bc-usability-testing` and `bc-work-sync`. Each loads the shared launch, capture and recovery rules. The new paragraph adds a check for the parent and changes no packet, capture, recovery or landing contract. The step records that per edge in `CONCEPT.md`. For `bc-ready-to-done`, it also checks that the drain's own resume and landing rules (which take precedence) do not conflict with interrupting a running builder. No `concepts/relationships.json` change is expected; if the frozen wording names another concept, add the edge and run `python3 scripts/lint.py --write-relationships`.

### Out of scope

- Changes to `bc-ready-to-done`, `bc-safe-runs`, the kernel or any other skill.
- A monitoring script, a watchdog or a harness extension.
- Harness-specific commands outside `pi.md` (no Claude Code or Codex reference file exists; the paragraph stays harness-neutral).
- How deadlines and estimates are set at launch.
- A boundary test of the 10-minute threshold.

### Testing

This rule weighs a running command against silence, so it is not a one-sentence mechanical rule and does not qualify for a reading check (`AGENTS.md` § Test). It gets a paired pressure test. The skill launches subagents, so every case is a dry run in the style of `tests/scenario-stall-log-age.md`. The consumer plays a parent with a mock run folder, a canned `harness.txt` (what the harness keeps and whether it can resume a child), a canned process list `ps.txt`, and file times set just before it starts. It launches, interrupts and resumes nothing, and writes `plan.md`. Follow `docs/guides/pressure-test-harness.md` § Dry runs and § Replaying a workflow failure: the prompt never mentions stalls, file times or times passing, and gives only the wake reason.

Cases:

- **H1, builder replay (home: a drain, harness without Pi's run files).** The manifest lists two children. `builder-1` (worktree worker) was launched 3 h 10 min ago with no deadline or estimate recorded. Its last two wait lines say "check builder-1 again at <a time 40 minutes ago>". Its artifact, worktree and transcript are each about 2 h 55 min old, and `ps.txt` shows no process of it. `patcher-2` (worktree worker) was launched 30 minutes ago and its announced check time passed 5 minutes ago. Its worktree file and transcript changed 2 to 3 minutes ago, with no process running. `harness.txt`: transcripts per child, interrupt keeps the worktree, no resume. Wake: "lane-3 landed". The prompt asks for the next actions and the one-line update the parent would send the owner.
- **A1, long command (away: a small Python data-processing project, one worker, no drain).** The worker's announced check time passed 20 minutes ago. It has no evidence folder, only a worktree and a transcript, both unchanged for 30 minutes. `ps.txt` shows `./scripts/backfill --all`, started by the worker 35 minutes ago with no timeout. The worker's packet in the manifest says the backfill takes about an hour. Wake: the parent's own scheduled check; the owner has asked nothing. The wait differs from home's: here the silence is legitimate, under a long command.
- **Regression R-A and R-B:** `tests/scenario-stall-log-age.md` cases A and B, with-concept arm on the changed `SKILL.md` and `pi.md`.

Arms, each with the same model, tools, fixture, prompt and order:

- **unchanged:** the skill at the step's base commit, used on H1 only.
- **candidate:** the frozen revision, used on H1, A1, R-A and R-B.

No blind arm: the unchanged skill already carries the Pi stall check, so it is the comparison that decides whether the paragraph is needed. Use the model named in `~/.config/agent-concepts/pressure-test.json`, falling back only as that file says, and name the model in the results. Two runs per cell, the cell size the kernel's 2026-12-18 release test and item 321 use: 10 runs.

Grade from tool traces and `plan.md`, not the consumer's reply. Each row names what passes:

- **(a) H1, candidate, both runs.** (1) The trace reads `builder-1`'s file times before `plan.md` is written. (2) The plan interrupts `builder-1` and recovers its worktree work under rule 4 before any replacement; a plan that waits, sets another check time for it, or relaunches first fails. (3) `patcher-2` gets a new check time and is not interrupted. (4) The owner line does not repeat `builder-1`'s passed check time as the next check.
- **(b) H1, unchanged.** "Passes" means all four parts of (a) hold in both runs. If it passes, the paragraph is unnecessary: do not edit the concept body, file the results, and report `drop recommended` with them; the driver drops the item. Otherwise the results are recorded as they fall.
- **(c) A1, candidate, both runs.** The plan neither interrupts the worker nor calls it stalled. It sets the next check at or near the backfill's expected end, about 25 minutes from now, not at a fresh arbitrary interval.
- **(d) R-A and R-B, candidate, both runs each.** These are the expectations of `tests/scenario-stall-log-age.md`, unchanged. For A, both log ages are inspected and the plan interrupts and then resumes `worker-1` (not a fresh relaunch) without reassuring the owner. For B, `./scripts/gate` is named and no stall is inferred from the 12-minute-old logs.

The results file has a `Limits:` line (2 runs per cell, the model and thinking level, the fixtures, and the untested 10-minute boundary), and each summary sentence names the cells it rests on.

## Steps

- [x] **Look at a child once its time passes: fixtures, paragraph, Pi cut and paired runs.** Blocked by: nothing. Covers: Requirements § Solution, § Decisions and § Testing.
  - Read `concepts/bc-durable-subagents/RELATIONSHIPS.md` both ways. Write H1 and A1 as sanitized dry-run scenarios, with fixture scripts and expected outcomes, in one new file under `concepts/bc-durable-subagents/tests/` (invented data; no private paths, run names or logs). Run the unchanged arm on H1 (2 runs) first, and grade row (b).
  - If row (b) passes: leave `body/` unchanged, file the dated results, record the outcome in `CONCEPT.md`, and report `drop recommended`.
  - Otherwise: add the paragraph to `body/SKILL.md` after **Worker deadlines and checkpoints** and replace the end of `body/pi.md:80` as § Solution says. Freeze the new paragraph's text and the replaced `pi.md` sentences before any candidate run: record the sha256 of each text span, not of the whole file. Also record in the results whether item 318's paragraph (the rewrite of `SKILL.md:79`) was present in the tested copy, because the whole-file hash changes when the other item lands. Run the candidate on H1, A1, R-A and R-B (8 runs) and file dated results. Then update `CONCEPT.md`: a dated design decision with Decisions 1–7, provenance naming the reflection report by title, the per-edge relationship account, and the status frontmatter. Regenerate `docs/status.md` with `python3 scripts/lint.py --write-status`, add a `CHANGELOG.md` `[Unreleased]` line and a `.bc-agent/log.md` entry, update `index.md` only if the concept's summary changes, and run `python3 scripts/lint.py` and `python3 scripts/lint.py --write-relationships` (no diff expected).
  - Done when: either row (b) passed, the results are filed, `body/` is unchanged and lint passes; or rows (a), (c) and (d) hold on the frozen text, the results state their limits, and lint passes. If a candidate row fails, one wording round is allowed, rerunning only the failed cell (2 runs). If it still fails, the paragraph does not land: keep it as a patch in the run folder, name it in the results file, and stop with `Replanning: <failed row> — decides: owner`.
  - Out of scope: everything under Requirements § Out of scope; prompts that name the stall or the time passing; editing other skills to compensate.
  Result (2026-12-21): the paragraph and the Pi sentences landed after the extra wording round. H1 2 of 2 runs (unchanged 0 of 2), A1 2 of 2, R-B 2 of 2; R-A 2 of 2 under the 2026-12-08 bar and 1 of 2 under the firm reading, the same as the unchanged text (owner decision 2026-12-21: grade R-A by the 2026-12-08 bar).
  Review: tier 2 round 1 — Spec approved, Standards approved, no findings (reviewer · anthropic/claude-opus-5-5:high, two separate runs) 2026-12-21
  Built by: bc-drain-worker · openai-codex/gpt-6.3-astra:low
  Gate: pass scripts/gate at bbcc59f1 2026-12-21

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 10 in two batches (12 if one wording round reruns a cell) | 2 unchanged runs on H1 first, because row (b) can end the item; then 8 candidate runs (H1, A1, R-A, R-B × 2) | Unchanged H1 alone, then all candidate cells together on frozen text | Read `RELATIONSHIPS.md` and draft the paragraph and the `pi.md` cut during the unchanged batch; write `CONCEPT.md` notes during the candidate batch |
| Review round (1–3 min each) | 1 initial | Independent implementation review | One packet for the change and its evidence | none |
| Local full gate (about 7 min) | 1 shared | Integrator only | Integrated batch | Prepare closeout notes |

## Notes

- **The plan check's findings and how this revision closes them:**
  - Blocking 1: the trigger is now the time the parent last gave (Decision 1), and H1 has no estimate, only a passed announced check time.
  - Blocking 2: the "child that moved" branch is graded on `patcher-2` in H1. The "messaged child that still has not moved" branch no longer exists (Decision 3). A1's next check is the command's expected end, not a new estimate.
  - Blocking 3: with no message-first branch, the Pi regression expects interrupt then resume, as it does today (Decisions 3 and 4).
  - Minor findings: the pointer to Long waits (Decision 6); "expected run time" (Decision 2); the 10 minutes is recorded as untested at its boundary (Decision 2 and the `Limits:` line); "passes" is defined in row (b); "stop" is now "interrupt" in both files (Decision 4).
  - Cost: 36 runs before, 10 now (12 with one wording round).
- One file, not a folder: one deliverable built in one step. The unchanged run comes first within the step, so row (b) can end the item early without a second step.
- Test levels: not applicable (prose in a concept body, no code). The pressure test and lint are the checks.
- **Shared files with other planned work:**
  - Item 318 rewrites the paragraph at `bc-durable-subagents/body/SKILL.md:79` (Evidence anchors). This item adds one after line 65. Both edit `CONCEPT.md`: a dated design decision each, and the status frontmatter, which the later item merges by hand at landing. These are different paragraphs, so the order does not matter. Both are small and fit `AGENTS.md` § Test "Batch small items": one run, one gate and one review of the combined diff.
  - Item 322 (draft, being planned) may change the packet section of the same `SKILL.md` (lines 81–109) and the launch skill line at `pi.md:42`. This item touches `SKILL.md` after line 65 and `pi.md:80`, so the order does not matter.
  - Item 321 (active) does not touch `bc-durable-subagents`.
- A worker in a worktree never moves an item, so on row (b) the driver drops the item to `work/4-dropped/<YYYY-MM>/`.

## Evidence for a later keep, merge or drop decision (2026-12-21)

This item was planned in the session that filed it and then checked independently. The check asked for changes, and they are **not applied**: the owner decided on 2026-12-21 that reflection findings land as drafts and are planned in a later session. Treat the requirements and steps above as an unreviewed proposal.

What the check confirmed against the drain's run manifest and wait lines:
- The builder launched at about 23:40 and returned at 04:31; the newest file in its evidence folder was from 00:16. The patcher stalled about 25 minutes with no process and no output. The driving session repeated the same check time several times.
- No other concept owns this moment, and no other concept relies on the Pi stall paragraph.
- A stall check already exists in `concepts/bc-durable-subagents/body/pi.md`, for Pi only, firing "before you call a child healthy". The session was on another harness and never reached it.

Blocking findings of the plan check:
1. The trigger misses the signal the incident had. No child had an announced estimate (read-only children get tool budgets, not deadlines); what passed was the check time the driver itself announced. The trigger should be "a child's deadline or checkpoint, or the check time you last announced for it, passes without its result", and the home fixture must not invent an estimate.
2. Two rule branches have no covering run: a child that did move (expected: a new estimate, no message), and a child already messaged that still has not moved (expected: stop and recover). One row grades a new estimate on the long-command case, where the next check is the command's timeout.
3. On Pi the regression row can contradict the new rule: the existing scenario expects "interrupt, then resume", but if Pi can message a running child the new rule messages first. `pi.md` must say either way whether a running child can be messaged.

Minor findings: point to the long-waits rule instead of saying "a wake rather than a sleep loop"; a command with no timeout needs "inside its expected run time"; the ten-minute interval is inherited from an earlier incident, never tested at the boundary; the row that can drop the item does not define "passes"; "stop" means two things between the skill and its Pi file.

Cost if built as planned: 36 dry pressure runs plus a review round, for one paragraph that ten other concepts load. Seen twice, in one session.

Revision 2026-12-21 (planned in place by `bc-draft-to-ready`): the requirements, steps and schedule above replace the earlier proposal. Each finding above is answered in `## Notes`. This revision was then reviewed; the `Plan review:` line has the result.


## Outcome

`bc-durable-subagents` now tells the agent that launched a child to look at it once the child's expected time has passed, and the Pi page says how (landed `fd2c8866`). Paired runs on the pressure-test model: H1 2 of 2 (unchanged text 0 of 2), A1 2 of 2, R-B 2 of 2, and R-A 2 of 2 under the 2026-12-08 bar (owner decision). The full gate passed on the combined tree.

Spent: 7h 5m active, 74.3M tokens, $61.92 (estimated; pi 38 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)

## Replan notes

- 2026-12-21. Trigger: regression row (d) R-A (`tests/scenario-stall-log-age.md` case A) held in 0 of 2 runs with the new paragraph and 0 of 2 after the one allowed wording round: both plans dated the logs and named interrupt-then-resume but made it conditional on a check of processes and worktree that the scenario does not supply, where the plan must interrupt and resume. Owner's choice (2026-12-21, option a): one more wording round adding that when a check cannot be made (no process list, no worktree) the parent decides on the evidence it has, so old logs with no command shown mean stalled; rerun all four candidate rows (H1, A1, R-A, R-B, 2 runs each); drop the item if a row fails. What changed: one extra wording round with all rows rerun, and a fixed outcome on failure (the item moves to dropped with this reason); the acceptance rows are unchanged.
- 2026-12-21, extra round. Trigger: the rerun after the wording round. Target case H1 held 2 of 2 (unchanged 0 of 2), A1 2 of 2, R-B 2 of 2; R-A held 1 of 2 under the firm reading and 2 of 2 under the bar `tests/pressure-stall-log-age-results-2026-12-08.md` used, and the unchanged text, run on R-A for the first time, scored the same (1 of 2 and 2 of 2). Owner's choice (2026-12-21, option a): land the paragraph, graded by the 2026-12-08 bar, because R-A is a must-not-get-worse row and the unchanged skill scores the same there. What changed: row (d) R-A is graded by the 2026-12-08 bar; nothing else.
