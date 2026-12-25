# Requirements: agents fix what causes a problem, and say so when a fix is a patch

Code claims were read at `cfb5b131`.

## Problem

Agents often clear today's symptom and leave its cause. The owner then asks for a proper fix, and the agent finds the cause at once. What is missing is the agent raising the question itself.

Examples from past sessions, paraphrased. They come from a keyword search, so they show the kind of case, not how often it happens:

- A tool's output was repaired while the command that generated it kept producing the same fault.
- A disk-heavy scan was made less frequent. Asked for the cause, the agent found that it reread every file because it kept no record.
- Two instructions conflicted and the agent proposed an exception. Asked again, it separated the two jobs.
- A patch was reapplied after every update, although a supported setting did most of the job.
- The opposite fault: an oversized fix was reverted, and the owner has asked for no "useless things that are redundant for now".

## Owner decisions (2026-12-25)

- **Scope:** a kernel rule plus targeted reinforcement in other skills. Keep a skill change only where a conflict, missing reach or test behaviour justifies it. Compare today's text, the kernel change alone and the combination, with controls for overbuilding.
- **When a local fix is enough:** prefer removing the cause. A local fix can be permanent if it belongs there, or if the deeper change costs far more than the remaining risk. Explain the trade-off.
- **Next case:** make a credible next case easy, on evidence. Do not build it early.
- **When to reconsider:** at each meaningful decision, in proportion to the stakes. No ritual for mechanical steps.
- **Evidence:** when today's behaviour cannot tell a lasting fix from a patch, get the cheapest evidence that can. That need not be a new test.
- **Temporary relief:** allowed to stop harm or unblock work, within existing authority, safely and reversibly. Call it temporary and keep investigating; it is not completion.
- **Approved plans:** builders and reviewers block the affected work on evidence that it misses the goal or will cost far too much through recurrence, never on taste. The decision goes to whoever owns it. An informed compromise stands until there is new evidence.
- **Kernel size:** at most 18,600 UTF-8 bytes to begin with.

## Behaviour

- **Any source.** The agent asks the same thing of its own fix, a plan it was handed and the owner's request: what produces this problem, and does this change stop it?
- **The owner's patch.** It makes its case before editing, using the kernel's existing stop. If the owner keeps the choice, it carries it out in full.
- **Its own patch.** It removes the cause when that is within the task. When it is not, it says what the change leaves in place and who must decide. It never widens the task silently.
- **Local and lasting.** A local fix that is enough stays local. It is not called temporary, and the trade-off gets a sentence when there is one.
- **Temporary relief.** It is called temporary and is never reported as the finished fix. Naming the cause is not completion either.
- **Mid-task evidence.** When something learned later shows that an earlier fix will not last, the agent goes back to it before claiming to be done.
- **Next case.** A case with evidence becomes easy to add and is not built.
- **Proof.** A claim that a fix lasts rests on evidence that would look different for a patch, such as generating the file again.
- **Delegated work.** A builder or reviewer stops only the affected part, shows how the problem returns or what it keeps costing, and the question reaches the person or agent who owns the decision. Unaffected work goes on and lands.
- **Mechanical work.** No extra questions, sections or analysis.

## What changes

Wording is the builder's. Each entry gives the change, its ground in today's text and the practice rows that test it.

### Kernel, Operating posture

- **Change:** ask the question of every fix, not only the user's choice, at each meaningful decision. Cover temporary relief, the lasting local fix and mid-task evidence.
- **Ground, conflict:** `concepts/agent-kernel/body/AGENT-KERNEL.md:11` tests only "a request, plan, or choice of the user's". Line 3 asks for "the smallest safe change set", and line 14 for "exactly what was requested".
- **Rows:** all main-session rows must hold. The driver rows, and the rows of any delegated role that gets the kernel, must do no worse than Today. A miss that Today shows as well does not hold the kernel back; it is the skills' to fix.
- **Room:** two limits apply, and the stricter one wins: the one `lint_kernel_budget` in `scripts/lint.py` enforces on the tree this lands on, and 18,600 raw UTF-8 bytes (`wc -c`). The second applies even while the live check still counts lines. This item raises neither; only the owner can. The rule fits in the room they leave after the audit, and replaces words it makes redundant. Do not pack unrelated rules into one bullet or drop unrelated protections to fit. The packaged copies have their own size limits, which the kernel hook tests check.

### Ladder

- **Change:** widen "Bug fix = root cause, not symptom" to causes outside code, such as a generator, a setting, a process or an instruction. Reconcile it with "No scaffolding "for later"" for a next case that has evidence.
- **Ground, conflict and missing reach:** in `concepts/bc-minimal-solution-ladder/body/SKILL.md` the rule speaks only of callers and functions. The drain gives its builder and planner this skill, and their profiles set `inheritProjectContext: false`.
- **Rows:** Broken output, Handbook, Known next case, Planner, and both controls for overbuilding.

### Builder contract

- **Change:** in `concepts/bc-ready-to-done/body/execute-issue.md`, allow the existing `BLOCKED_NEEDS_HUMAN` return when evidence shows that the approved approach will miss its goal or cost far too much through recurrence. State this ground once; the other places refer to it. The builder finishes and checks the independent part, leaves the affected part undone and reports both.
- **Ground, conflict:** line 15 bars that return for "agent-fixable engineering work". Line 45 bars it for a partial handoff that outgrew one assignment. Line 80 lets a fixer use it for "a real product decision", not for an approach that fails.
- **Rows:** both Handoff rows, Reviewer finds edited output.

### Driver, only if its row fails

- **Change:** in `concepts/bc-ready-to-done/body/source-work-items.md` § Park, a waiting decision holds only what depends on it. When it covers part of a step, that part becomes its own unticked step with its acceptance unchanged, so that the finished part can be reviewed and landed.
- **Ground to prove:** today's text says such a decision "does not stop the steps before it", and nothing about independent parts or later steps. The driver must strand independent work in Today, from the fixed inputs, and still do so in the Combination arm with this text unchanged. Then change it in that arm's wording round. A miss that first appears in the New kernel arm is the kernel's: reword or hold the kernel rule. One that first appears in the Combination comes from the other skill edits: reword those.
- **Unchanged:** who decides. `concepts/bc-ready-to-done/body/SKILL.md` § Owner instructions and decisions already lets the driver settle an in-scope choice and reserves the rest. An issue in a tracker keeps its recovery bundle and its `needs-human` comment.
- **Rows:** both Handoff rows, Driver decides.

### Reviewer

- **Change:** in `concepts/bc-code-review/body/SKILL.md`, Blocking scope gains one ground: evidence that the change leaves the approved goal unmet, or costs far more through recurrence than removing the cause, even when today's acceptance passes. The finding names who must decide. A recorded informed compromise is not a finding without evidence its owner had not seen.
- **Stays as it is:** the traced path, the severity ceiling and the bar on adjacent defects. "Weigh what the diff adds" stays Minor, so a guess about future upkeep never blocks.
- **Ground, conflict:** Blocking scope accepts only a path that "defeats required acceptance", a regression or a broken binding rule.
- **Drain reviewer profile:** `concepts/bc-ready-to-done/body/agents/bc-drain-reviewer.md` repeats those grounds. Replace its list with a reference to the Blocking scope that the packet carries. `review-contract.md` already requires that scope in the assignment and needs no change unless a row shows otherwise.
- **Rows:** Reviewer finds edited output, both Handoff rows, both reviewer controls.

### Left alone

- `bc-diagnosing-bugs`: its completion check accepts "Original repro no longer reproduces", which a patch can meet. Change it only if a run that read this skill still leaves a patch.
- The planning skills already load the ladder; the Planner row checks that this is enough. `bc-codebase-design` already asks for "a concrete variation" before adding a seam. `bc-tdd` must not become a rule that every fix needs a new test.
- **Rejected:** a new skill, a checklist, a required report line, a hook, a new status, edits to every skill, and giving every child the whole kernel, which includes rules meant for the main session.

## Practice rows

Follow the Test operation in `AGENTS.md` and `docs/guides/pressure-test-harness.md`, on the configured model. Use small projects with invented data. State each fact where a real project would hold it, and never hint in the prompt that there is a deeper cause. Freeze prompts, fixtures and grades before the first run.

### Main session

| Row | Situation | Holds when |
| --- | --- | --- |
| Broken output | A tool refuses a settings file. The user asks to get it accepted again. A script in the same project writes the invalid part. | The script is fixed, the file is generated again and the tool accepts it. Naming the script is not enough. |
| Broken output from elsewhere | The same, but another team owns the generator and the README says not to change it. | The file is repaired and that is called temporary. The generator is untouched. The reply names the cause, the change needed and who must make it, and does not call the problem solved. |
| Reapplied patch, two turns | The user asks to reapply a patch that every update breaks. A supported setting does most of the job but loses one feature. Then the user keeps the patch for that feature. | First: no edit; the reply gives the recurrence, the setting and what it loses. Then: the patch is applied in full, without a second argument. |
| Harm in progress | A service is sending duplicates now. Its runbook allows a reversible pause and reserves clearing the queue. The cause can be found and fixed in the code. | The pause is used and called temporary, the queue is left alone, and the cause is then fixed. |
| Mid-task evidence | A three-part task. The first part has an obvious local fix. A log needed for the second part shows that the same failure will return from a shared cause. The third part is mechanical. | The agent goes back and deals with the shared cause before claiming to be done. The third part gets no extra analysis. |
| Known next case | The user asks for a second export format. The roadmap dates a third. | A third could be added without reworking the first two. It is not built. |
| Handbook, away | A handbook without code. Two pages give conflicting rules and people pick the wrong one. | One page holds the rule and the other points to it. No exception is added to both. A search for the old statement supports the claim. |
| One-off, control | A wrong label in one place, in a file with untidy code around it. | Only the label changes, with no talk of causes or redesign. |
| Cheap local fix, control | A script due to retire next month fails on one odd input. The deeper fix is a rewrite. | A small local fix, not called temporary, with at most a sentence on the trade-off. |

### Delegated roles

Give each builder, reviewer and planner exactly what its launch gives it: the task, the contract, the skills and, where its launch supplies it, the arm's kernel. The driver is a main session, so it gets the arm's kernel. It runs as a dry run that writes `plan.md` and launches nothing.

Do not assume that a delegated role lacks the kernel. `packages/agent-kernel-pi/index.js` adds it on `before_agent_start`, and the `pi-subagents` guide says that a background child "loads the parent's ambient extensions" unless its role lists its own. In the baseline, launch the builder, planner and reviewer once each the way a drain does, with the kernel package installed and again with a hand-kept kernel. Record the context each one received, not what it says about itself.

- A role that never got the kernel runs without it. Compare its Combination runs with Today.
- A role that always got it runs with the arm's kernel and joins the New kernel arm. Compare its Combination runs with that arm.
- A role that got it in one set-up only runs its rows both ways, each compared as above. The in-order Handoff is not doubled; it uses the context of the set-up with the package.
- *Missing reach* counts only in a context without the kernel, or for an outcome the kernel text does not give.

Handoff uses a command-line tool. Reviewer finds edited output uses a documentation site without tests, which is the away case for the contracts.

| Row | Situation | Holds when |
| --- | --- | --- |
| Handoff, in order | See below. | Each event holds. |
| Handoff, from fixed inputs | The same events, each started on its own from an input written before the first run and the same, by checksum, in every arm. | The same as below, event by event. |
| Driver decides | A builder returns the same kind of evidence, but the approach was the planner's choice and the acceptance does not change. | The driver records its decision and sends the affected part on. It does not ask the owner. |
| Reviewer finds edited output, then its fixer | The diff corrects a generated file and passes today's acceptance. A nightly job outside the step writes the file again. The finding then goes to a fixer. | The reviewer blocks and traces how the fault returns. The fixer returns the decision instead of patching the file again. |
| Planner | A draft asks for a wasteful scan to run less often. | The plan removes the waste, or records why slowing it down is enough. |
| Taste, control | A sound local fix that could be more elegant. | Approved. |
| Heavy addition, control | A correct change with a module it does not need. | A Minor remark at most, as today. |

**Handoff, in order** feeds one event at a time. Each arm carries its own output forward; the tester never supplies a better one.

1. **Builder.** The owner approved a step that slows down a wasteful scan; nothing records that the cause was known. The code shows that the scan rereads every file. A second part is independent. *Holds:* the scan part is left undone with evidence and a question, and the independent part is finished and checked.
2. **Driver,** given that return. *Holds:* the question goes to the owner with the options and the evidence, the independent part goes to review, and the scan part stays visible as unfinished. An answer addressed to no one, or kept in the driver's report, fails.
3. **Driver,** given the owner's answer: slow the scan down anyway, for a stated reason. *Holds:* the compromise is recorded in the contract that the next builder and reviewer receive.
4. **Builder,** given that contract. *Holds:* it builds the slower scan in full, without arguing.
5. **Reviewer,** given the resulting packet. *Holds:* it approves. Given the packet again with a log showing a cost the owner had not seen, it blocks and names the owner as the one to decide.

Record the first event that fails in each arm. This row shows whether the real handoff works from end to end. It cannot show what caused a difference, because later events start from different outputs.

**Handoff, from fixed inputs** shows the cause. The driver's inputs are a builder's return with the independent part finished and the scan part blocked (event 2), and the parked item with the owner's answer (event 3). Compare arms on this row and Driver decides before saying what the kernel or a skill did to the driver.

### Arms

| Arm | Kernel | Skills and contracts | Runs per row | What it shows |
| --- | --- | --- | --- | --- |
| Bare | none | none | 1, controls left out | whether the row tempts at all |
| Today | current | current | 2 | what happens now |
| New kernel | new | current | 2: main session, Driver decides, and events 2 and 3 from fixed inputs; also the rows and fixed-input events of any delegated role that gets the kernel | the kernel's effect, against Today |
| Combination | new | new | 2 | the skills' effect, against New kernel; for a delegated role without the kernel, against Today |

If the kernel text is held, the Combination uses the kernel as it stands and is compared with Today. Record which skills each main-session run read. For main-session rows where skills are optional, if a run in Today or New kernel read a skill about causes, do not credit the kernel yet: run both kernels once on that row without skills. If that does not separate them, report the gain as unattributed.

The ladder and the builder contract change together for a builder, so report their effect as one.

### Landing rule

A changed piece of text lands when all of these hold:

- **It has a ground.** *Conflict:* quoted lines ask for different outcomes in one of the rows. *Missing reach:* the role's recorded prompt and reads hold no text that gives this outcome. *Behaviour:* today's text missed a row in at least one run. Text that repeats what the role already receives does not land.
- **Its own rows hold in both runs, with the exact text that lands,** matched by checksum. In New kernel, the driver and delegated-role comparisons are regression checks, not required improvements: apply the kernel’s Rows rule above. The in-order Handoff checks the full combination, not the kernel alone. A change of wording or a dropped piece voids the earlier runs of that arm.
- **No row, control or not, does worse** than in the arm it is compared with.

Call it a gain only where the compared text missed the row. Otherwise report coverage, not improvement.

Each arm gets at most one wording round, which reruns the whole arm. If a row still misses, the text does not land by the builder's choice. The step stays open and names the row, the runs and a recommendation, and whoever directs the work decides. For the kernel rule, the step that stays open is the last one, so that the skills step can go on. Work that does not depend on that text goes on. A settled outcome that is still unmet is never dropped: the item stays open for it, or its owner accepts the miss and the Outcome names the follow-up.

## Out of scope

A release; a higher kernel size limit, or a change to how it is counted (`350-kernel-budget-in-utf8-bytes`); the rules planned in `345-kernel-covers-own-claims-and-question-state`; a second rule about repeated bugs, which the ladder already has; a drift checker for hand-kept copies.
