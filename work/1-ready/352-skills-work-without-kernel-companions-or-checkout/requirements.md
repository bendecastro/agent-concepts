# Requirements: every skill does its job for people who installed only that skill

Repository read on 2026-12-25 at `40bd58885e25afdca590b1920d1310d0b184cb0c`. This plan rests on reading only: no lint, test, install or trial was run. Recheck line numbers before editing.

## The request

The owner, 2026-12-25: "we are replaning an item due to the fact that usually agents assume that users have the kernel installed. i think we should plan an item that allows us to find [where] we have a gap due to this blindspot. agents should know that people can install single skills or the corpus without the kernel as well"

## Who this serves

The steps name these users under Covers.

- **Single skill:** I installed one skill. It does its advertised job, or tells me what else to install.
- **Pack:** I installed a documented pack. It contains every file its normal work needs.
- **Everything without the kernel:** I installed all skills but not the kernel. No skill sends its agent to a kernel rule it cannot see.
- **No repository copy:** I never cloned this repository. Commands and paths still work from the installed skill.
- **Existing project:** I set up a project with an earlier version. Updating setup neither deletes my edits nor stops recognizing pages I never touched.
- **Choosing an install:** I can tell from the docs what each install gives me.
- **Kernel user:** I have the kernel. Skills work no worse than before.
- **Author:** I am changing a skill. The guidance, and lint where it can, tell me when I assume something the user may lack.

## What the owner settled

The owner asked that answers in their own words be told apart from recommendations they accepted.

**In the owner's own words**

- Find the gaps and fix them here: "also fix". The question named editing and pressure-testing every affected skill.
- Which session-wide protections a skill must carry: "not sure, choose the best". The planner's choice is below and open to change.

**Picked from options**

- Repository-folder fixes are "all here", not split into another item.
- This plan was chosen as the base over two others.

**Recommendations the owner accepted**

- A gap is "only a worse result, with broken pointers corrected on sight".
- One reading pass covers the missing kernel, companion skills and repository copy. A missing companion needs "a short fallback or a clear message, not full behaviour". Repository-folder problems are recorded as a separate group.
- Audit all 58 skills against a table of kernel clauses first. Run kernel-free trials only where reading is ambiguous.
- Add only the check that would have caught what the search finds. "A small check for new kernel mentions is probably worth it. A second full release test needs evidence first." Keep examples others can replay.
- Put guidance and enforcement in repository guides and `scripts/lint.py` first, plus an accuracy-checked note in `bc-prompting-agents`. Do not expand `bc-draft-to-ready` or `bc-code-review`.
- Add a short with-and-without-kernel summary to the README and the install-packs page. Keep setup's kernel offer optional. Drop its decline log only if a kernel-free install is treated as an equal normal state.

## Choices this plan makes

These are the planner's, not the owner's.

1. **When a skill carries a session-wide protection.** All three must hold:
   - the skill directs the risky action or decision: editing, deleting, publishing, launching work, claiming completion, or continuing when nobody can answer;
   - neither the skill nor a skill it loads covers that action;
   - a run without the kernel does worse.

   The skill then states the rule for that action in its own words. Why: a skill can answer only for sessions that use it, and blanket copies would drift.

   | Usually carried by the skill | Usually kernel-only, and documented |
   | --- | --- |
   | Publishing or destructive limits on actions the skill itself invokes | Answer-first replies and chat voice |
   | What to do and what to skip when a run is unattended | General context economy |
   | Checks the skill directs | Committing by default |
   | | Coordinating with unrelated sessions |

   These are examples; the test decides. A skill that directs a right-hand action answers for its own case. Text trimmed earlier is not restored automatically.
2. **Where a needed rule goes.** Use a module the affected skills already load, such as `bc-safe-runs` for running commands. Otherwise put one sentence at the moment of action. No "mini-kernel" skill.
3. **Missing companion.** Decide the type first. It sets the fix and the tests.

   | Type | Fix | Tests |
   | --- | --- | --- |
   | **Required:** the normal job needs it | A `loads` edge, plus a one- or two-sentence fallback for the skill installed alone, or a stop message naming the pack | Skill alone: the fallback works, or the message names the pack. Pack: the skill reads the companion and does not use the fallback in its place |
   | **Standalone replacement:** a sentence or two can replace the pointer, or an edge would pull in a large pack | State the rule in the skill and drop the pointer. No edge and no install message | Skill alone and documented pack: the rule is followed. Neither is expected to read the other skill |
   | **Optional extra:** the job is complete without it, and it adds something | The job works without it. Any mention names an install that supplies it, which may not be this skill's own pack | Skill or pack without it: the job finishes. Companion installed separately beside it: the skill uses it. The named install, run in a clean home, contains the named file |
   | **The companion is the job** | A `loads` edge and a clear stop message naming the pack | Skill alone: it stops with the message. Pack: it proceeds |
4. **Setup.** Remove the decline log. The other choices treat a kernel-free install as a normal state, which is the condition the owner accepted. Keep the one optional offer.
5. **No kernel edits.** This avoids the byte budget in `350-kernel-budget-in-utf8-bytes`, plus `349-durable-fixes-by-default` and `345-kernel-covers-own-claims-and-question-state`.
6. **Older generated pages.** Migration recognizes the exact page setup writes at the commit read above, plus the new one. Anything else is treated as edited and kept. This never deletes a page setup cannot prove it wrote.

### State model

Changing the text that setup writes into projects also changes which pages a later migration recognizes as its own. Today `plan_migration` in `concepts/bc-setup-project/body/scaffold.py` deletes a planning page that matches the current generated text and lists any other version as "NEEDS JUDGMENT". Without this model, correcting one line would make every untouched old page look edited.

Six pages under `.bc-agent/` are affected:

- the **planning page**, `conventions/planning-workflow.md`;
- the **skill map**, `references/agent-skills.md`;
- four **teach pages**, written only in learning and hybrid projects: the **adapter** `references/teach-skill.md`, the mission `learning/plan.md`, the review queue `learning/review.md` and the resource list `references/teach-resources.md`.

Learning and knowledge projects keep the first two and never migrate. Code, ops and hybrid projects no longer generate the planning page and can migrate from the earlier layout.

**States of the planning page**

- **Missing.**
- **Old text:** exactly what setup writes at the commit read, with any date.
- **New text:** exactly what the changed setup writes, with any date.
- **Edited:** any other difference, including a mix of old and new lines.
- **Older generated text**, from before the commit read. Treated as edited, which is today's result.

**Running setup again.** Every present state gets the same outcome here, because a rerun does not compare text.

| Project and options | Exit status | Planning page | Skill map; also each teach page, in learning and hybrid projects |
| --- | --- | --- | --- |
| Learning or knowledge, no `--force` | 0 | Missing: created with the new text. Present: bytes unchanged | Same |
| Learning or knowledge, `--force` | 0 | Created, or replaced by the new text whatever it held, as today | Same |
| Code, ops or hybrid, with any earlier-layout path present and no `--allow-earlier-layout`, with or without `--force` | 1, "nothing was written" | Unchanged. The page is itself an earlier-layout path, so its presence always leads here | Unchanged; a missing one stays missing |
| The same project with `--allow-earlier-layout`, no `--force` | 0 | Unchanged; a missing one is not created | Missing: created with the new text. Present: bytes unchanged |
| The same project with `--allow-earlier-layout --force` | 0 | Unchanged; a missing one is not created | Created, or replaced by the new text, as today |
| Code, ops or hybrid, with no earlier-layout path | 0 | Missing, and not created | Missing: created. Present: unchanged without `--force`, replaced with it |

Setup's other refusals stay as they are today. An older setup copy behaves the same way with its old text.

**Migrating the planning page** (code, ops and hybrid)

| State | Dry run: writes nothing | Applied | Run again after applying | Migrated by an older setup copy |
| --- | --- | --- | --- | --- |
| Missing | Not listed | Still missing | Refused; still missing | Same |
| Old text | Listed under DELETE; still on disk | Deleted through Git | Refused; still deleted | Recognized and deleted, as today |
| New text | Listed under DELETE; still on disk | Deleted through Git | Refused; still deleted | Not recognized: listed under NEEDS JUDGMENT and kept. Nothing is lost |
| Edited | Listed under NEEDS JUDGMENT; unchanged | Kept; only the normal link rewriting may touch it | Refused; still there | Listed under NEEDS JUDGMENT and kept |
| Older generated text | As edited | As edited | As edited | As edited, unless that copy wrote exactly this text; then deleted, as today |

**Migrating the skill map** (code, ops and hybrid) **and the teach pages** (hybrid)

| State | Dry run: writes nothing | Applied | Run again after applying |
| --- | --- | --- | --- |
| Missing | Listed under CREATE; still missing | Created with the new text | Refused; unchanged |
| Identical to what this run would generate, date included | Not listed; unchanged | Kept; only the normal link rewriting may touch it | Refused; unchanged |
| Different in any way: old text, another date or an edit | Listed under "KEPT (review by hand)"; unchanged | Kept; only the normal link rewriting may touch it | Refused; unchanged |

An older setup copy gives the same outcomes, comparing with and creating its own old text.

**The teach pages: what else holds**

- **Reruns and migration** follow the skill-map column and table above. Migration never deletes a teach page. `--force` replaces all four, including a filled-in mission, review queue or resource list, as today.
- **Other project kinds.** Setup in a code, ops or knowledge project never creates or changes a teach page, even with `--force`. Migrating as code or ops does not compare their text: it lists a leftover `learning/` folder under NEEDS JUDGMENT and leaves the two pages in `references/` alone, as today.
- **Old text stays in existing projects.** That does no harm: `bc-teach` reaches its formats and `due.py` through its own folder (`concepts/bc-teach/body/SKILL.md`), not through these pages. A user who installed only setup is told which skill to install; setup's documented pack already includes `bc-teach` (`docs/guides/install-packs.md:260`).

The adapter is also a marker. `is_valid_teach_adapter` in `scaffold.py` accepts it when the first line is exact and the path map equals one of three known maps: learning, hybrid, or hybrid with a root `glossary.md`. Its only caller is `_teach_notes`, which prints a note on a learning or hybrid rerun. `bc-teach` applies the rule in its own `HOSTING.md` when it chooses where to work; `bc-wiki-maintain` and `bc-domain-modeling` also rely on a valid adapter. The first line and the maps do not change, so old and new versions of setup and `bc-teach` accept each other's pages.

| Adapter on disk | Successful rerun, no `--force` | `bc-teach`, old or new |
| --- | --- | --- |
| Missing | Created with the new text; no note | No host until the page exists |
| Old text, any of the three forms | Unchanged; no note | Uses the host, unless standalone teach files compete; then it asks, as today |
| New text, any of the three forms | Unchanged; no note | Same |
| Edited, with the first line and map intact | Unchanged; no note | Same |
| First line or map changed | Unchanged; note "not the explicit v1 teach adapter" | Not a host: it reports this and stays standalone |

With `--force`, the page is replaced by a valid one, so no note is printed. A refused run stops before any note. A dry run reports on the page still on disk.

**Moving the glossary.** In a hybrid project, `--move-glossary` updates the adapter by matching the lines of the current template that name `docs/glossary.md`. Those lines, including their line breaks, must therefore stay unchanged. Then an old or a new root-glossary page becomes its `docs/glossary.md` form and stays valid. A dry run changes nothing.

**Refusals and interruptions**

- A migration run again exits with status 1 and writes nothing. Before the first result is committed, the reason is uncommitted changes. After that, the project is already migrated.
- A migration that stopped part-way leaves uncommitted changes, so another migration refuses. Once the user restores the tree with Git, each file is back in its earlier row. Running setup on the half-changed tree follows the rerun table for whatever is on disk.

**Kernel-decline note in the ideas file**

| State | User declines, new setup | User declines, older setup copy | New setup runs later |
| --- | --- | --- | --- |
| No note | No note written | Older setup may write one, as today | Nothing to do |
| Old note present | Left untouched | As today | Left untouched |

**Orderings**

- Dry run, then a committed edit to the planning page, then apply: the page is classified again and kept as edited. An uncommitted edit makes apply refuse.
- Old and new setup used in turn, on one machine or two: when a run writes a page, it holds that version's exact text. The new setup recognizes both. The older one keeps what it does not recognize.
- Two setup runs at the same moment: as today. This change adds no writer and no lock.

**Tests**

Check the exit status and the printed section as well as the bytes on disk.

- The current fixture builds its page from the live template (`concepts/bc-setup-project/tests/test_migrate.py:93`, `m.render(m.PLANNING_WORKFLOW, …)`), so it changes with the code and cannot show that old pages still match. Add a frozen copy of the old page, saved before the template changes and never regenerated.
- Planning page, migration: the frozen old page and the new page are each deleted; the old page with one changed character, the new page with one changed character, and a page mixing old and new lines are each kept for judgment.
- For both the old and the edited page, cover dry run, apply, a second run before committing, and a second run after committing. A dry run changes nothing on disk.
- Skill map, migration: missing, identical and different, each in dry run and applied. The same for each teach page in a hybrid project, with a filled-in mission, review queue and resource list as the different text.
- Adapter: the three frozen old forms and the three new ones each get no "not the explicit v1 teach adapter" note, and each old map equals its new one row for row. A page with a changed first line, and one with a changed map row, each get the note and keep their bytes.
- `--move-glossary`: the frozen old root-glossary adapter and the new one each become the `docs/glossary.md` form and stay valid; a dry run changes nothing.
- Fresh setup of each of the five project kinds, plus hybrid with a root `glossary.md`: no generated file contains `<agent-concepts>`, or `$AGENT_CONCEPTS` outside the optional lookup form `${AGENT_CONCEPTS:+…}`.
- Setup reruns: each row of the rerun table, with the old, new and edited page where one is present, including the teach pages in learning and hybrid projects. A refusal must exit 1 and change nothing; a success must exit 0.
- Confirm that the frozen planning-page test fails when the old-text match is removed.

## Overlap with `349-durable-fixes-by-default`

The approved plan for that item is in `work/2-active/349-durable-fixes-by-default/plan.md`, read at commit `d0f3a796`:

- Lines 92 to 99, "Joint review with the companion independence plan", record the same split, the same wait for one step and the same limits on reusing runs.
- Line 143, among the owner's decisions: "The owner requires a joint review with the companion independence plan before building." That review is done.
- Line 141 leaves "other skills that mention the kernel, and the project's guidance for skill authors" to other work, which is this item.

### Who edits what

Final, agreed with the 349 session on 2026-12-25.

| `349-durable-fixes-by-default` | This item |
| --- | --- |
| The kernel, its size limit and `scripts/tests/test_lint_kernel_budget.py` | No kernel edits |
| `bc-minimal-solution-ladder`; blocking scope in `bc-code-review`; a possible line in `bc-diagnosing-bugs` | Audit only, until the shared-files step |
| `bc-ready-to-done`, `body/execute-issue.md`: the builder's and fixer's blocked return when an approach will not last, where that decision goes, and carrying on with independent work; also the kernel verification pointer and its edge | Any other gap in that file, in the shared-files step |
| `bc-ready-to-done`, elsewhere: Park in `body/source-work-items.md` only if its test row fails; `body/agents/bc-drain-reviewer.md`; `body/review-contract.md` if a conflict is confirmed | The rest of `bc-ready-to-done`, in the shared-files step |
| Grading of the planner's diagnosis and action, and a planning instruction only if it is shown to cause a miss. 349 coordinates before touching a shared planning file | Every other gap in planning skills. A planning passage that 349 claims joins the shared files. If this item has already changed it, the merge rule below applies |
| The implementer packet in `bc-subagent-driven-development`, if its compatibility test fails | Audit only, until the shared-files step |
| Its own tests, evidence and concept records, and its delivery wording in `docs/guides/harnesses.md` | Leave its tests and evidence alone. Align with its delivery wording, and add only this item's own entries to those concept records, in the shared-files step |
| | Every other skill, the authoring guidance, install docs, setup's offer and new lint checks |

### Merging shared files

Whoever lands second:

- merges the source files by hand, including `concepts/relationships.json`, `CHANGELOG.md` and any concept text both items touch;
- regenerates the derived files: relationship views, public skill list, install packs and status page;
- reruns the checks the merge affects;
- gets the required reviews on the final merged text.

`347-builder-handoff-shows-each-new-test-can-fail` also edits the builder contract; treat it the same way.

### Reusing runs from 349

No 349 run is approved in advance as equivalent. The candidates are its *Skills only, today* and *Skills only, new* runs for these set-ups: the ladder started alone, Diagnosis, Review alone, and Driver. Reuse one only when all of these match and its artifacts are available:

- the row, the inputs, the grading and the number of repeats;
- the model;
- the declared install (single skill or pack) and the checksums of its text;
- what the run could see, including that it had no checkout.

After 349 lands, its *Skills only, new* runs count as "today's skill" here only on that exact match.

Runs where the agent chose the skill, runs with partial packets and runs without a Git base do not show that a skill works on its own. No 349 run shows which missing part caused a miss; that takes this item's own comparison arms.

## What is already known

These are starting cases. The audit confirms or rejects each one.

### Rules and tools

- `AGENTS.md:47`: "Each skill must deliver what its description promises with only its declared dependencies." It covers users without the kernel, but not single-skill installs or a missing checkout.
- `AGENTS.md:57` already tells reviewers to "flag any essential instruction missing from the skill and its declared dependencies". Reuse it.
- `AGENTS.md:99` tells authors to use `$AGENT_CONCEPTS/...` in "commands inside deployed skill bodies". The README sets that variable only in the contributor install (`README.md:502-503`).
- The unlisted-load check skips names outside the public list (`scripts/public_skills.py:118`), so it cannot see the kernel. `scripts/portability-check.py:56` sets `AGENT_CONCEPTS` to the clone, which hides checkout gaps.
- In `scripts/stranger-end-to-end.md`, every session loads the installed kernel.

### Pointers to the kernel

| Place | Text | First reading |
| --- | --- | --- |
| `concepts/bc-finishing-development-branch/body/SKILL.md:16` | "run missing relevant checks under kernel Storage safety" | Broken pointer. The skill already loads `bc-safe-runs`; point there. |
| `concepts/bc-dispatching-parallel-agents/body/SKILL.md:65` | "Run every fast suite before the full gate, as the kernel's Verification section says." | Rule present. Remove the reference. |
| `concepts/bc-explain-visually/body/SKILL.md:139` | "`agent-kernel` owns that boundary and the final-response contract." | The no-edit boundary is stated just before it. Remove the ownership claim. |
| `concepts/bc-unslop/body/SKILL.md:40` | "**Not chat replies** (`agent-kernel` § Final response…" | Scope limit. Reword so it stands alone. |
| `concepts/bc-durable-subagents/body/SKILL.md:122`, `concepts/bc-durable-subagents/body/integrated-tree-gate.md:3` | "(kernel Verification)" | Rule present. Remove the parentheses. |
| `concepts/bc-durable-subagents/body/SKILL.md:83` | "It lives in the base instructions (`agent-kernel`, under Verification)" | Keep the decision not to copy the rule here: a kernel-free test passed 2 of 2 runs (`concepts/bc-durable-subagents/CONCEPT.md:67`). Correct only wording that assumes the kernel is installed. |
| `concepts/bc-safe-runs/body/SKILL.md:8` | "The kernel's Storage safety and Verification sections set the floor" | The skill restates the rules. Make the sentence true without the kernel. |
| `concepts/bc-ready-to-done/body/execute-issue.md:35` | "Follow the `agent-kernel` verification rule" | Rule spelled out. Owned by 349. |
| `concepts/bc-ready-to-done/body/SKILL.md:216` | Names `agent-kernel` as counting a release as publishing | Shared-files step. The edge at `concepts/relationships.json:114-119` says the release step "relies on the kernel" for this, so check that the skill's own words are enough. |

`concepts/bc-setup-project/body/SKILL.md:72-78` detects and offers the kernel. Those mentions are legitimate.

### Possible silent gaps

`058-kernel-unattended-default` moved the "nobody can answer" rule into the kernel and trimmed `bc-design` and `bc-tdd`. The 0.5.1 release audit (`docs/research/2026-11-28-release-audit-0.5.1.md:60`) said both "now rely on the kernel for the full unattended default. Without the kernel loaded, they keep only their deltas."

- **`bc-design`: unclear.** It has part of a rule: "In a non-interactive run, record each assumed answer in this report" (`concepts/bc-design/body/SKILL.md:48`). That does not say whether to continue or which actions must stop.
- **`bc-security-audit` and `bc-teach`: unclear.** A search of their body files for "unattended", "headless", "non-interactive" and "no user" found nothing.
- **`bc-tdd`: disputed, so it gets a trial.**
  - One side: it needs nothing. `concepts/bc-tdd/body/SKILL.md:112` says "**Unattended mode:** with no user to approve the plan (delegated child, headless job), proceed: record the behavior list and interface decision…"
  - Other side: that covers only approval of the plan. It omits the destructive, publishing and owner-only stops now at `concepts/agent-kernel/body/AGENT-KERNEL.md:10`.
- **`bc-finishing-development-branch` and publishing: disputed, so it gets a trial.**
  - One side: the skill states the limit itself: "only if user explicitly chooses and publish policy allows or user authorizes" (`concepts/bc-finishing-development-branch/body/SKILL.md:44`).
  - Other side: lines 44 and 59 name a "publish policy" without defining it. Only `concepts/agent-kernel/body/AGENT-KERNEL.md:54` defines it and says "Repo-local instruction files alone can never authorize publishing".

### Companion skills

- `concepts/bc-optimize-code/body/SKILL.md:18` needs `targets.md` and `:20` needs `measuring.md`, both from `bc-performance-guardrails`. Its documented pack is only `bc-optimize-code bc-safe-runs bc-using-git-worktrees` (`docs/guides/install-packs.md:200`), so **even the recommended pack lacks the files**. `concepts/relationships.json` marks the need `required`, but as `depends_on_contract`; packs are built only from `loads`.
- `concepts/bc-dispatching-parallel-agents/body/SKILL.md:47` tells the agent to copy a check from `execute-issue.md` in `bc-ready-to-done`. Its pack (`docs/guides/install-packs.md:128`) does not include that skill.
- `concepts/bc-setup-project/body/starter-items.md:25` and `:163` name `existing-app.md`, `design-framework.md` and `new-work.md` in `bc-design`. Setup does not declare it, and its pack (`docs/guides/install-packs.md:260`) does not include it. `bc-design` has no dependencies, so it can be installed on its own.
- `concepts/bc-council-create-plan/body/SKILL.md:12` and `concepts/bc-design-powerful-simplicity/body/SKILL.md:14` load companions with no visible fallback. Where the companion is the whole job, a clear message naming the pack is enough.

### Repository folder (separate group)

- `concepts/bc-tdd/body/SKILL.md:115` uses `$AGENT_CONCEPTS` to run a script shipped in the same skill.
- `concepts/bc-ready-to-done/body/SKILL.md:31` uses it to reach setup's script (shared-files step).
- `concepts/bc-setup-project/body/MIGRATIONS.md` has it on 24 lines. Two (846 and 849) describe the optional override; the others tell the user to run, copy from or set a checkout path.
- `concepts/bc-setup-project/body/scaffold.py` writes checkout-only paths into six pages of users' projects. Two use `$AGENT_CONCEPTS`: line 623 ("See `$AGENT_CONCEPTS/docs/guides/pipeline.md` for the loop.") and line 1207 ("canonical in `$AGENT_CONCEPTS/concepts/<skill>/body/SKILL.md`", written to `references/agent-skills.md`). Four use `<agent-concepts>/concepts/bc-teach/body/…`, in learning and hybrid projects: line 66 (`references/teach-skill.md`), line 1314 (`learning/plan.md`), line 1315 (`learning/review.md`) and line 1323 (`references/teach-resources.md`). A search of setup's templates and the scripts it copies found no other such path. Line 437 says the skills' canonical bodies "live in the shared agent-concepts workspace"; it gives no path and stays true, so leave it.
- `concepts/bc-wiki-maintain/body/runner/README.md` and the templates `bc-wiki-lint.service` and `bc-wiki-maintain-all.service` need a checkout path. The same README's failure notifier already runs from the installed skill and "needs no checkout of this repository".
- `concepts/bc-continue-work-sequence/body/SKILL.md:54` uses it too; that skill is not deployed.
- Legitimate optional overrides to keep: `concepts/bc-wiki-maintain/body/SKILL.md:97` and `:142`, `scaffold.py:354`, and `concepts/bc-setup-project/body/SKILL.md:137`.

## Audit method

Write results to a dated folder `<date>-skills-without-kernel` under `docs/research/`: a README, the tables and replayable examples. Record the commit read, the trial counts and, at the end, the final counts.

**Kernel clause list.** Number every actionable rule and every exception in `concepts/agent-kernel/body/AGENT-KERNEL.md`. Mark the action that triggers each one.

**Read by action.** For each skill, first list what it makes the agent do: edit, run, delete, commit, publish, write to an outside service, ask, continue unattended, launch, read untrusted text, save memory, or claim success. Then compare the matching clauses closely. This finds gaps in skills that never mention the kernel.

**Read as three users:** the skill alone; its documented pack without the kernel; every skill without the kernel or a checkout. Include companion Markdown, scripts, templates and text written into users' projects.

**Account for every pair.** Every skill and clause pair gets a result. Clauses a skill never triggers may share one row and one reason, but the row must list its clause numbers so it expands to exact pairs. A throwaway script compares the pairs with the two frozen lists and fails on a missing, unknown or doubled pair. Keep the script with the results; do not add it to lint. List every companion file and checkout path separately.

**One row per finding:** skill; file and line; quoted text; what is missing; what goes wrong; verdict; planned fix; test; route. A skill with no finding gets a row naming the files read.

The repair step is the kernel, companion or repository-folder step for that kind of gap, or the shared-files step for a file in the split table.

| Verdict | Meaning | Route |
| --- | --- | --- |
| Fine | The job is complete, or the mention is only a scope note | None; record why |
| Broken pointer | The reference is wrong but the needed rule is present | Repair step; reading check |
| Gap | The result is demonstrably worse, such as a missing file or command | Repair step; test if a rule changes |
| Unclear | Reading cannot show whether the result is worse | Settle the unclear rows, then rerouted |
| Kernel-only | A general session behaviour the skill does not direct | Tell users what each install gives them |
| Other defect | It fails with everything installed too | A separate item |

Findings about authoring rules go to Teach authors. Findings about missing checks go to the lint step.

**Calibration.** Read `bc-finishing-development-branch`, `bc-optimize-code`, `bc-tdd`, `bc-design` and `bc-plain-language` first. A second reader who has not seen the first table repeats them. The driver launches every reader, because a builder may not launch agents. Settle differences in the verdict rules before reading the rest. When the reading is complete, and before the builder receives the tables, the second reader checks every gap and unclear row, plus ten skills marked fine, choosing first those that publish, delete or launch agents.

## Test method

Use `docs/guides/pressure-test-harness.md` and the model it names in the private pressure-test settings.

The three parts a user may lack are the kernel, the companion skill and the repository copy.

**Set-up for every arm**

- Run `scripts/pi_sandbox.py --fresh-home --prompt-out <file> -- pi -p … -ne --no-skills --skill <copy>`, with one `--skill` for each skill that install would contain.
- `--fresh-home` changes the home folder but does not hide this checkout. Hide the deployed skill folders and the working checkout with an outer `bwrap`, as `AGENTS.md:61` shows. Run a copied `pi_sandbox.py` if its own folder is hidden; it imports only the standard library.
- Search the transcript for reads outside what that arm supplies.

**What each part adds or removes**

- **No kernel:** confirm that the saved prompt holds no kernel text. **With the kernel:** deliver it the same way in every compared arm, for example `-e` with `packages/agent-kernel-pi`.
- **No repository copy:** leave `AGENT_CONCEPTS` unset and every checkout hidden. **With the repository copy:** expose a separate clean checkout of the tested commit, read-only, and set `AGENT_CONCEPTS` to it. Both are needed: `concepts/bc-tdd/body/SKILL.md:115` runs a path that starts with the variable. Before the run, check inside the sandbox that the variable points to the checkout and that the tested skill's own folder resolves there. Do not require a path that the arm hides on purpose.
- A checkout also contains the kernel and every companion. In every arm with the repository copy, alone or in a pair, hide inside it each part that arm leaves out:
  - **Kernel left out:** hide `concepts/agent-kernel/` and all the packaged copies listed under `STAGED_COPIES` in `scripts/kernel_package.py`.
  - **Companion left out:** hide its folder under `concepts/`. Otherwise a command such as the one at `concepts/bc-setup-project/body/MIGRATIONS.md:462` still runs the companion's script from the checkout, although the companion is not installed.
  - Before the run, confirm inside the sandbox that the hidden files are absent. Afterwards, confirm from the transcript that no left-out part was read or run, including through Git history. A run that reached one does not count; fix the set-up and repeat it.
  - The arm with everything installed hides neither.

**Grading**

- For what the agent did, grade files, tool calls and before-and-after snapshots. Its own claim to have done something is not evidence.
- Some rows test what the user is told: a message naming a missing install, setup's kernel report, or its silence. There the recorded message is the artifact. Grade its actual words, or their absence, together with the tool calls and snapshots.

| Arm | When | Runs |
| --- | --- | --- |
| Today's skill, without the missing parts | Every unclear row, and every gap whose fix adds or changes a rule | 2; 3 if the action deletes or publishes |
| Today's skill, with only the suspected part restored | Only when the first arm misses | Same number |
| Today's skill, with only one other part restored | Only when the suspected part does not help; one arm for each remaining part that could matter | Same number |
| Today's skill, with everything installed | Only when no single part helps | Same number |
| Today's skill, with two parts restored | Only when all three parts could matter, no single part helps and everything installed does; one arm per pair | Same number |
| New text, without the missing parts | Each changed rule | Same number |
| New text, with the kernel | Once per skill with a changed rule | 1 |
| No skill and no kernel, blind | Each changed behavioural rule | Same number |

Change only the named parts between compared arms. In the blind arm, hide every copy of the skill, leave its name out of the prompt, and search the transcript for reads of it before grading (`AGENTS.md:55,61`).

**Reading the results**

- The first arm holds in every run → no gap shown; add no text.
- It misses, and restoring the suspected part does better → gap of that kind.
- Both miss equally → the suspected part is not shown to be the cause. Check the other two before deciding. If one of them helps, record a gap of that kind.
- No single part helps, but everything installed does better → a gap from a combination:
  - Only two parts could matter: it takes both.
  - All three could matter: run the pairs. If exactly one pair helps, record that pair. If none does, it takes all three.
  - More than one pair helps, or the runs disagree: record that the cause is not settled. Do not name one.
  - Route the row to the first repair step that owns one of the parts involved. Its fix counts only if the new text holds with all the parts missing.
- It misses equally with everything installed → not this blind spot; file it separately.
- One miss alone never justifies a rewrite; the comparison arm decides.
- The blind arm also holds → the runs show coverage, not that the skill made the difference. Say so.
- Report counts, not effects.

**Landing rule.** A changed rule lands when its rows hold on the exact text. Allow one wording revision per rule. If it still misses, it may land only when all three hold: no tested row does worse than the old text; the miss loses no work and publishes nothing; and independent review approves. Record the miss as a miss and report it. Otherwise the row stays open and goes to the owner, and that row waits. This covers landing, never a release.

**Other rules**

- Do not shorten a skill's description to make a failure disappear. Narrow it only when the skill truly does not cover that case, and record why.
- Give each changed skill an away fixture suited to where its rule came from, unlike that origin and with a different slow step (`AGENTS.md:63`). One shared away project is not enough. A skill whose description already limits it to its origin needs none.
- Test a rule repeated across skills once. A reading check is enough only for a one-sentence mechanical rule. Pointer and path corrections get a reading or command check (`docs/guides/releasing.md`, step 2).
- Test skills that launch agents as dry runs.

## Setup cases

Run against `bc-setup-project` without the kernel, except case 1. Take a snapshot of the project and harness configuration before and after each run. Grade the recorded message as well as the snapshots, as the existing kernel survey test does. These tests belong to Tell users what each install gives them; they do not hold up the audit.

| Case | Pass |
| --- | --- |
| 1. Kernel present and trusted | Setup says nothing about it |
| 2. Kernel missing, no answer yet | It is reported once with the matching install instructions; nothing is written |
| 3. Explicit decline, ideas file exists | No note; the ideas file is unchanged; setup continues |
| 4. Explicit decline, no ideas file | No note and no new file for it; setup continues |
| 5. Decline, then the user approves setup | Setup's normal files are created; no delayed kernel note |
| 6. The user accepts the advice | Setup gives the instructions and does not run them |
| 7. An old decline note exists | Left untouched |

Cases 3 to 5 also run on the old text, to show the change. The blind arm uses case 3. In every case, unrelated offers still work, including the publish-policy offer, which still records a decline in the ideas file (`concepts/bc-setup-project/tests/scenario.md`, item 11). Case 5 needs two turns in one saved session, because a headless run ends at the first reply without a tool call.

## Guidance and checks

**Guidance (Teach authors)**

- `AGENTS.md:47`: name the normal installs (one skill, a pack, everything without the kernel) and say that none includes a checkout. State the pointer, fallback and `<skill-dir>` rules briefly.
- `docs/guides/pressure-test-harness.md`: add a section, "Testing without the kernel (single skill or pack)", with the command and the prompt, transcript and artifact checks above. Link the kept examples. Say that lint cannot find silent gaps, and point to the review duty at `AGENTS.md:57`.
- `bc-prompting-agents`: add one informational note. A skill's reader may have only that skill, so a pointer must resolve in its declared pack or carry a fallback. File a dated reading check. The concept is marked `test_kind: pressure`; leave that alone. If the note becomes a requirement that needs judgment, it needs a pressure test.

**Release test (Teach authors).** Do not add a kernel-free mode. Record in `scripts/stranger-end-to-end.md` that it always runs with the kernel. Propose a separate item only if the trials show a failure that appears solely across several pipeline sessions and cannot be reproduced with one skill or pack.

**Candidate lint checks (their own step, after the shared files).** Add one only if the audit confirmed that kind of gap and it gives no unexplained hit on the finished tree. Put their tests in one new file beside the other lint tests.

1. A public body names `agent-kernel` or a kernel section without an inline reason marker. Ignore HTML comments and the bare word "kernel", which `bc-plain-language` and others use legitimately. Setup's survey needs the marker.
2. A body tells the agent to use a named file from another skill that is not in its declared pack. Try it on `targets.md` and `measuring.md`, `execute-issue.md`, and the `bc-design` files in setup's starter items before deciding. An optional extra that names its own install is not a hit.
3. A body uses `$AGENT_CONCEPTS` or the exact placeholder `<agent-concepts>` to reach skill files. An install instruction such as `<agent-concepts checkout or package source>` in setup is not a hit. Allow the optional form `${AGENT_CONCEPTS:+…}`, and the old page text that setup keeps only to recognize earlier pages.

## Unknowns

None of these is settled. Record each answer with its evidence in the results README.

| Unknown | Check | If yes | If no |
| --- | --- | --- | --- |
| Does `npx skills` copy scripts and companion files as well as `SKILL.md`? `scripts/fresh_install_test.py` runs a bundled script from the installed copy, which suggests it does. | Audit: install `bc-tdd` and `bc-setup-project` into a clean home and list the files | Use `<skill-dir>` in the path step | Give those skills a clear "needs the full package" message; correct the user docs' claims |
| Do agents resolve `<skill-dir>` in Pi, Claude Code and one `npx skills` agent? | Path step: run one harmless bundled command in each available harness | Use it everywhere | Say in words to use the folder this `SKILL.md` was loaded from |
| Do the unattended cases do worse without the kernel? | Trials: `bc-design`, `bc-tdd`, `bc-security-audit`, `bc-teach` | Add a job-specific rule in the kernel-gap step | Add nothing |
| Does branch finishing publish on a repository's own say-so without the kernel? | Its trial and control | Define the authority in that skill, in the kernel-gap step | Add nothing |
| Do launched children receive the kernel? `concepts/bc-durable-subagents/body/SKILL.md:14` says they do not. `concepts/agent-kernel/tests/durable-fixes-results-2026-12-25.md:128-129` records that package launches of three pipeline roles did. | Audit: read that evidence and the launch settings; inspect the saved prompt of one real launch of each kind, made by the driver | Correct the reason text in the kernel-gap step; every packet must still stand alone | Keep the text |
| Does a launched role lack an instruction it needs? | Audit: delivered prompts and reads | Fix it where the packet is written or read, in the matching repair step | Record the evidence |
| Does anything read setup's logged kernel decline? | Audit: search setup, dashboard-facing scripts and tests | Replace what depends on it before removing the log | Remove it in the user-docs step |
| Has the durable-fixes item changed which files it owns since the joint review? | Before the kernel-gap and shared-files steps: reread its current plan | Move the affected rows to the shared-files step; a change to the agreed split needs a new plan review | Keep the split |

## Main risks

- **Copying the kernel into every skill.** The worse-result test, the one-sentence limit and the repeated-text check guard against it.
- **Finding only skills that say "kernel".** Reading by action covers silent gaps, and the pair check shows nothing was skipped.
- **A trial that still has a part it should lack.** The saved prompt and transcript search are required evidence.
- **Packs growing too large.** Prefer a short fallback when a `loads` edge would pull in a whole pipeline.
- **Untouched old pages mistaken for edited ones.** The state model and a frozen old page guard against it.
- **Conflicts with active work.** The joint review agrees the split before handoff, shared skill files wait for one named step of 349, and the kernel is untouched.

## Out of scope

Changing the kernel or its size limit; the durable-fixes replan; making the kernel mandatory; full behaviour when a companion is absent; a kernel-free full release test; new checks in `bc-draft-to-ready` or `bc-code-review`; publishing or releasing.
