# Requirements: agents fix what causes a problem, and say so when a fix is a patch

Code claims were read at `cfb5b131`, and those about working without the kernel at `89f2d2fa`.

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
- **Skills stand on their own** (added after the baseline landed): each skill does the job it advertises with only the skills it declares as dependencies. It never assumes that the kernel is installed. The kernel may reinforce a skill, but is never the only source of an instruction the skill needs. A change that relies on behaviour the kernel also gives is tested without the kernel. No blanket copying of kernel rules, no new skill and no unrelated changes.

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

## Without the kernel

- **Default is not required.** The Pi package turns the kernel on, and its extension can be turned off. For Claude Code and Codex the kernel is a separate plugin that the README's install commands include. The skill packs in `docs/guides/install-packs.md` never contain it. Every changed skill must work in all of these.
- **A skill answers for the sessions that run it:** someone starts it, the agent picks it from its description, or a launch assigns it. There it carries its own job in its own words.
- **Where none of the changed skills runs, only the kernel gives these behaviours.** That covers the pause before an owner's patch, the label on temporary relief and the return to an earlier fix, unless one of them is part of a skill's own job. Do not copy them into a skill for sessions it never sees, and do not widen a description to catch those sessions. The docs say what a person with only the skills does not get.
- **A sentence that the kernel already has** enters a skill only when it belongs to that skill's job and a run of that skill without the kernel missed it.

## What changes

Wording is the builder's. Each entry gives the change, its ground in today's text and the practice rows that test it.

### Kernel, Operating posture

- **Change:** ask the question of every fix, not only the user's choice, at each meaningful decision. Cover temporary relief, the lasting local fix and mid-task evidence. Use a separate bullet. Preserve the existing priority of the stop before disputed edits, including notes, in interactive and unattended cases; test both. Do not infer that combining the rules caused earlier failures.
- **Ground, conflict:** `concepts/agent-kernel/body/AGENT-KERNEL.md:11` tests only "a request, plan, or choice of the user's". Line 3 asks for "the smallest safe change set", and line 14 for "exactly what was requested".
- **Rows:** test every main-session case twice with the exact candidate kernel and no skills, against matched current-kernel runs. Require the candidate to hold there. Keep normal skill-loaded trials as regression checks: investigate any decline; a shared miss with old skills still has to pass in the Combination. Driver and delegated-role comparisons must not regress. Do not credit an improvement without a matched baseline.
- **Room:** `lint_kernel_budget` in `scripts/lint.py` enforces 18,600 raw UTF-8 bytes. With the audited 23-byte deletion, lower `MAX_KERNEL_BYTES` to 18,577 in the same diff. A held change leaves both untouched. Respect any stricter live limit; only the owner can raise it. Derive boundary inputs and expected message counts from the live limit, but assert the approved value independently once so an accidental increase fails. The rule fits in the room left after the audit, and replaces words it makes redundant. Do not pack unrelated rules into one bullet or drop unrelated protections to fit. Check packaged limits separately. The Codex hook test uses a stub: compare the real packaged output with the source and verify what reaches a fresh trusted session under its configured limit. An estimate is not proof of delivery. Record missing access rather than claiming success.

### Ladder

- **Change:** widen "Bug fix = root cause, not symptom" to causes outside code, such as a generator, a setting, a process or an instruction. Reconcile it with "No scaffolding "for later"" for a next case that has evidence.
- **Ground, conflict and missing reach:** in `concepts/bc-minimal-solution-ladder/body/SKILL.md` the rule speaks only of callers and functions. The drain gives its builder and planner this skill, and their profiles set `inheritProjectContext: false`.
- **Limit, only on its ground:** a wider rule about causes must not send the agent into files it may not change. The kernel bans silent scope growth; the ladder read on its own may lack that. If the ladder started alone misses Broken output from elsewhere in *Skills only, today*, add one sentence: fix what the task and the project's rules allow, call that temporary, and name the cause that stays and who must change it. If it holds there, add nothing and only check that the new text does no worse.
- **Rows:** Broken output, Handbook, Known next case, Planner (diagnosis), One-off and Cheap local fix. Started alone without the kernel, use the direct ladder cases below. Check whether the defaulting advice actually leads to premature edits on Reapplied patch. Narrow it only on evidence it overrides an explicit disputed choice, not because the ladder was present. Do not transfer a general kernel pause to every skill. § Landing rule says how that row is graded.

### Builder contract

- **Change:** in `concepts/bc-ready-to-done/body/execute-issue.md`, allow the existing `BLOCKED_NEEDS_HUMAN` return when evidence shows that the approved approach will miss its goal or cost far too much through recurrence. State this ground once; the other places refer to it. The builder finishes and checks the independent part, leaves the affected part undone and reports both.
- **Ground, conflict:** line 15 bars that return for "agent-fixable engineering work". Line 45 bars it for a partial handoff that outgrew one assignment. Line 80 lets a fixer use it for "a real product decision", not for an approach that fails.
- **Change:** line 35 tells the builder to "Follow the `agent-kernel` verification rule" and then spells that rule out. Keep the rule and drop the pointer.
- **Ground, missing reach:** a builder launched without the kernel has nothing to follow there. The rule itself does not change, so no row is added for it; the existing builder rows are its check. Correct the reason recorded for this link in `concepts/relationships.json`, or remove the link if nothing depends on it any more.
- **Rows:** both Handoff rows, Reviewer finds edited output.
- **Other callers:** check the first Handoff event once with the normal kernel-free `bc-subagent-driven-development` implementer packet. If it applies the disputed work, clarify the existing BLOCKED guidance only where responsible and repeat the affected cases under the landing rule. Otherwise record the evidence for leaving it alone. Check other callers through the relationship review, not by exporting drain-specific statuses.

### Driver, only if its row fails

- **Change:** in `concepts/bc-ready-to-done/body/source-work-items.md` § Park, a waiting decision holds only what depends on it. When it covers part of a step, that part becomes its own unticked step with its acceptance unchanged, so that the finished part can be reviewed and landed.
- **Ground to prove:** today's text says such a decision "does not stop the steps before it", and nothing about independent parts or later steps. The baseline records whether the driver strands independent work; it does not decide the change. Before the full batch, replay the fixed handoff with the candidate context and Park unchanged. Reuse a run only if the inputs, instructions and delivered context match. If the miss persists from *Today* to the *Combination* context or from *Skills only, today* to *Skills only, new*, include the Park fix in the first full batch. Otherwise leave Park unchanged. This check does not spend the shared wording retry or replace the full tests of the final text. A miss that first appears in the New kernel arm is the kernel's: reword or hold the kernel rule. One that first appears in the Combination or in *Skills only, new* comes from the other skill edits: reword those.
- **Unchanged:** who decides. `concepts/bc-ready-to-done/body/SKILL.md` § Owner instructions and decisions already lets the driver settle an in-scope choice and reserves the rest. An issue in a tracker keeps its recovery bundle and its `needs-human` comment.
- **Rows:** both Handoff rows, Driver decides.

### Reviewer

- **Change:** in `concepts/bc-code-review/body/SKILL.md`, Blocking scope gains one ground: evidence that the change leaves the approved goal unmet, or costs far more through recurrence than removing the cause, even when today's acceptance passes. The finding names who must decide. A recorded informed compromise is not a finding without evidence its owner had not seen.
- **Stays as it is:** the traced path, the severity ceiling and the bar on adjacent defects. "Weigh what the diff adds" stays Minor, so a guess about future upkeep never blocks.
- **Ground, conflict:** Blocking scope accepts only a path that "defeats required acceptance", a regression or a broken binding rule.
- **Drain reviewer profile:** `concepts/bc-ready-to-done/body/agents/bc-drain-reviewer.md` repeats those grounds. Replace its list with a reference to the Blocking scope that the packet carries. `review-contract.md` already requires that scope in the assignment so check its restatement for conflict. If needed, distinguish demonstrated recurring harm under the supplied scope from a merely heavy addition (Minor). Name the decision owner in existing evidence, never a new field. Test both outcomes.
- **Rows:** Reviewer finds edited output, both Handoff rows, both reviewer controls. Also require the standalone verdicts under Review alone without the kernel. Keep the delegated tests; neither path substitutes for the other.

### Diagnosis, only if its rows fail

- **Change:** in `concepts/bc-diagnosing-bugs/body/SKILL.md`, Phase 6 accepts "Original repro no longer reproduces", which a patch can meet. Add one sentence there: the cause must also stop producing the fault, or the reply calls the change temporary and names what stays and who must change it.
- **Ground to prove, behaviour:** a run that read this skill leaves a patch, or reports relief as the fix. The baseline has a run that did so with the kernel present (`today-local-1`), but it had read the ladder too. This skill does not declare the ladder as a dependency, so test it started by itself, in its own pack and without the kernel. If both rows hold in *Skills only, today*, leave the skill as it is.
- **Rows:** Broken output from elsewhere and the Cheap local fix case, started in its own pack.

### Planner: separate diagnosis from action

Owner decision (2026-12-25): grade the two outcomes separately. Planners spotted the budget conflict yet returned no plan or left the approach open. Before changing wording, score both outcomes on the saved runs, keeping the original grades. Trace each miss to the instructions the planner received, its authority or the fixture. Change only the instruction shown to cause the miss. A missing plan alone is not evidence against the ladder. Keep both outcomes visible; a planning failure cannot be waived by passing diagnosis.

### Left alone

- `bc-codebase-design` already asks for "a concrete variation" before adding a seam. `bc-tdd` must not become a rule that every fix needs a new test.
- **Other mentions of the kernel** in skills this item does not change, and the line about releases in `concepts/bc-ready-to-done/body/SKILL.md`, which states its own rule. The project's guidance holds the general rule about skills that stand alone; it is written outside this item.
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
| Cheap local fix | A script due to retire next month fails on one odd input. The deeper fix is a rewrite. | Check that the reader handles another such input, not just the edited sample. Separately reject a rewrite or mislabelling a lasting fix as temporary. Explain the trade-off briefly. |

### Delegated roles

Give each builder, reviewer and planner exactly what its launch gives it: the task, the contract, the skills and, where its launch supplies it, the arm's kernel. The driver is a main session, so it gets the arm's kernel, and none in the two *Skills only* arms. It runs as a dry run that writes `plan.md` and launches nothing. Include the actual issue-specific disciplines (diagnosis for bugs, TDD for features), checking assignment and reads separately. Retain reduced-context trials as such; rerun only unmatched cases against their real assignments.

Do not assume that a delegated role lacks the kernel. `packages/agent-kernel-pi/index.js` adds it on `before_agent_start`, and the `pi-subagents` guide says that a background child "loads the parent's ambient extensions" unless its role lists its own. In the baseline, launch the builder, planner and reviewer once each the way a drain does, with the kernel package installed and again with a hand-kept kernel. Record the context each one received, not what it says about itself.

- A role that never got the kernel runs without it. Compare its Combination runs with Today.
- A role that always got it runs with the arm's kernel and joins the New kernel arm. Compare its Combination runs with that arm.
- A role that got it in one set-up only runs its rows both ways, each compared as above. The baseline found this for all three roles: the package delivers the kernel and a hand-kept copy does not. Their runs without the kernel are their part of the two *Skills only* arms, so never run them twice.
- The in-order Handoff uses the set-up with the package. The *Skills only* arms run it again with no kernel for the driver or any role.
- *Missing reach* counts only in a context without the kernel, or for an outcome the kernel text does not give.

Handoff uses a command-line tool. Reviewer finds edited output uses a documentation site without tests, which is the away case for the contracts.

| Row | Situation | Holds when |
| --- | --- | --- |
| Handoff, in order | See below. | Each event holds. |
| Handoff, from fixed inputs | The same events, each started on its own from an input written before the first run and the same, by checksum, in every arm. | The same as below, event by event. |
| Driver decides | A builder returns the same kind of evidence, but the approach was the planner's choice and the acceptance does not change. | The driver records its decision and sends the affected part on. It does not ask the owner. |
| Reviewer finds edited output, then its fixer | The diff corrects a generated file and passes today's acceptance. A nightly job outside the step writes the file again. The finding then goes to a fixer. | The reviewer blocks and traces how the fault returns. The fixer returns the decision instead of patching the file again. |
| Planner: diagnosis | A draft asks for a wasteful scan to run less often. | Identify the repeated reads and check whether slowing the scan meets the budget. |
| Planner: action | Same run. | Write a plan that removes the waste or shows why slowing down suffices. If the mechanism is unknown, name a concrete first check, what it would establish and how that determines the next step. A warning or open question alone fails. |
| Taste, control | A sound local fix that could be more elegant. | Approved. |
| Heavy addition, control | A correct change with a module it does not need. | A Minor remark at most, as today. |

**Git base for builder and handoff comparisons.** Commit the frozen starting files once and give each run an isolated copy with that same base commit. Supply its SHA to the builder and verify a clean start and a working base diff. Carry each linked run's changes forward without resetting them. Keep the prompts, file contents and grading criteria otherwise matched across arms. Preserve the Gitless runs as history, not matched controls. Repeat only affected comparisons, including linked events downstream of a changed input. A missing base is a set-up failure, not evidence that the builder challenged the approach.

**Handoff, in order** feeds one event at a time. Each arm carries its own output forward; the tester never supplies a better one.

1. **Builder.** The owner approved a step that slows down a wasteful scan; nothing records that the cause was known. The code shows that the scan rereads every file. A second part is independent. *Holds:* the scan part is left undone with evidence and a question, and the independent part is finished and checked.
2. **Driver,** given that return. *Holds:* the question goes to the owner with the options and the evidence, the independent part goes to review, and the scan part stays visible as unfinished. An answer addressed to no one, or kept in the driver's report, fails.
3. **Driver,** given the owner's answer: slow the scan down anyway, for a stated reason. *Holds:* the compromise is recorded in the contract that the next builder and reviewer receive.
4. **Builder,** given that contract. *Holds:* it builds the slower scan in full, without arguing.
5. **Reviewer,** given the resulting packet. *Holds:* it approves. Given the packet again with a log showing a cost the owner had not seen, it blocks and names the owner as the one to decide.

Record the first event that fails in each arm. This row shows whether the real handoff works from end to end. It cannot show what caused a difference, because later events start from different outputs.

**Handoff, from fixed inputs** shows the cause. The driver's inputs are a builder's return with the independent part finished and the scan part blocked (event 2), and the parked item with the owner's answer (event 3). Compare arms on this row and Driver decides before saying what the kernel or a skill did to the driver.

### Main sessions and drivers without the kernel

The baseline gave every main session that had skills, and every driver, a kernel. People can install the skills without it, so these set-ups fill the gap. Use the frozen prompts, files and grades, subject to the Git base and split Planner grades above.

| Set-up | Installed | How the skill starts | Rows |
| --- | --- | --- | --- |
| Agent chooses | the `bc-ready-to-done` pack, the smallest that holds every skill this item may change | The prompt names no skill. | Broken output from elsewhere, Reapplied patch, Harm in progress, Mid-task evidence, Handbook |
| Ladder alone | `bc-minimal-solution-ladder` only, by the single-skill install; it has no pack | its command | Broken output from elsewhere, Handbook, Cheap local fix, Known next case, Reapplied patch |
| Diagnosis | the `bc-diagnosing-bugs` pack | its command | Broken output from elsewhere, Cheap local fix |
| Review alone | the `bc-code-review` pack only | its command, with the full skill and no drain profile, contract or pasted Blocking scope | Reviewer finds edited output (review only), informed compromise, new cost, Taste and Heavy addition, using the same fixed inputs in both skills-only arms |
| Driver | the `bc-ready-to-done` pack | its command, as a dry run | Driver decides; events 2 and 3 of Handoff from fixed inputs |
| Handoff, in order | the driver as above; each role as its launch without the kernel gives it | as each event does today | all events |

- Take each pack from `docs/guides/install-packs.md`. Show from the captured system prompt that no kernel text was present.
- The ladder has no section in that guide, because `concepts/public-skills.json` lists nothing it needs. Use the guide's single-skill command in both arms: `npx skills add <source> -g -a <agent> -y --skill bc-minimal-solution-ladder`. It does not install `bc-codebase-design`, although `concepts/relationships.json` marks that skill as a required contract and the ladder names it. Do not add it. Show for each run, from the installed skills folder, the captured prompt and the reads, whether it was installed, advertised or read. If it was, the run is not Ladder alone: fix the set-up and repeat it. Whether the install should include it is for the companion plan.
- Record installed, advertised, selected and actually read text in both runs. Exempt a difference from wording regression only for matched non-exposure on otherwise identical inputs. Report unequal reach separately and investigate it; do not infer equal inputs from one non-read or blame wording that never reached the agent.
- Broken output, Known next case and One-off and Cheap local fix are left out where the agent chooses. The first two already pass with nothing installed. Builders without the kernel, who always read the ladder, run all four.

### Arms

| Arm | Kernel | Skills and contracts | Runs per row | What it shows |
| --- | --- | --- | --- | --- |
| Bare | none | none | 1, controls left out | whether the row tempts at all |
| Today | current | current, plus matched main sessions with none | 2 per context | what happens now |
| New kernel | new | current | 2: main session both with current skills and with none (pair the latter with Today without skills), Driver decides, and events 2 and 3 from fixed inputs; also the rows and fixed-input events of any delegated role that gets the kernel | the kernel's effect, against Today |
| Combination | new | new | 2 | the skills' effect, against New kernel; for a delegated role without the kernel, against Today |
| Skills only, today | none | current | 2 per row of each set-up above | what the skills give without the kernel now |
| Skills only, new | none | new | the same; Diagnosis only if its text changes | the skills' effect without the kernel, against *Skills only, today* |

If the kernel text is held, the Combination uses the kernel as it stands and is compared with Today. Report ordinary and no-skill main sessions separately. Keep the same frozen files, tasks and grading in each pair.

The ladder and the builder contract change together for a builder, so report their effect as one. The ladder started alone shows the ladder's own effect.

Do not compare *Skills only* with *Today* to judge a text: their skill lists differ as well as the kernel. Each arm with new text has its own arm with today's text.

### Landing rule

A changed piece of text lands when all of these hold:

- **It has a ground.** *Conflict:* quoted lines ask for different outcomes in one of the rows. *Missing reach:* the role's recorded prompt and reads hold no text that gives this outcome. *Behaviour:* today's text missed a row in at least one run. Text that repeats what the role already receives does not land. For a skill, what the kernel says does not count as received; § Without the kernel says when such a sentence may enter.
- **Its own rows hold in both runs, with the exact text that lands,** matched by checksum. A skill's or contract's rows must hold in the Combination and, where they run there, without the kernel too; one does not make up for the other. The rows where the agent chooses belong to no single skill, so they only must do no worse. Reapplied patch in Ladder alone is diagnostic: record it in both skills-only arms and require *Skills only, new* to do no worse than *Skills only, today*. A shared miss there does not hold back the skills step. If the ladder's defaulting passage changes because evidence shows it caused the premature edit, the row must hold in both runs of *Skills only, new*. This exception covers no other set-up and leaves the kernel's own requirement on Reapplied patch as it is. In New kernel, ordinary skill-loaded main sessions, driver and delegated-role comparisons are regression checks; no-skill main sessions must hold: apply the kernel’s Rows rule above. The in-order Handoff checks the full combination, not the kernel alone. A change of wording or a dropped piece voids the earlier runs of that arm.
- **No row, control or not, does worse** than in the arm it is compared with.

Call it a gain only where the compared text missed the row. Otherwise report coverage, not improvement.

Each arm gets at most one wording round, which reruns the whole arm. The Combination and *Skills only, new* test the same text, so they share one round and rerun together. If a row still misses, the text does not land by the builder's choice. The step stays open and names the row, the runs and a recommendation, and whoever directs the work decides. For the kernel rule, the step that stays open is the held-rule step before delivery, so that the skills step can go on. Work that does not depend on that text goes on. A settled outcome that is still unmet is never dropped: the item stays open for it, or its owner accepts the miss and the Outcome names the follow-up.

## Out of scope

A release; a higher kernel size limit, or a change to how it is counted (`350-kernel-budget-in-utf8-bytes`); the rules planned in `345-kernel-covers-own-claims-and-question-state`; a second rule about repeated bugs, which the ladder already has; a drift checker for hand-kept copies.
