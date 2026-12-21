# Requirements: one coding philosophy across the existing coding skills

Source: council memo and owner answers in [docs/research/2026-12-21-proven-programming-schools/](../../../docs/research/2026-12-21-proven-programming-schools/council-memo.md) ([owner-answers.md](../../../docs/research/2026-12-21-proven-programming-schools/owner-answers.md); seat wordings in `evidence/pass2-*.json`). The memo is the authority for what each rule says. This file states where each rule lives, what the current text there says, and how each rule is tested. The plan was written by a two-seat planning council (two passes, then a merge). Every quote below was checked against the tree at `990ecbb8` on 2026-12-21.

## Problem Statement

The owner's coding skills came from several sources and carry no stated philosophy. A three-seat council (item 321, two passes) found seven long-proven practices that a coding agent does not reliably follow on its own. The owner chose option a on all seven:
- strict inside, helpful where input arrives;
- strict shapes for product data;
- one way;
- tidy first;
- design twice for costly decisions;
- extra checks on risky parts;
- compatibility through a transition.

Some current skill text works against these answers (see Contradictions). The owner also said the result must not rely on the agent kernel, because not everyone who uses these skills installs it.

## Solution

Reshape lightly:
- State the philosophy once at the top of `bc-codebase-design`.
- Put each rule in one home. Most go in `bc-codebase-design`; `bc-minimal-solution-ladder`, `bc-tdd`, `bc-code-review`, `bc-prd-drafting` and `bc-improve-codebase-architecture` change by a sentence or a pointer each.
- Give the kernel at most one pointer clause, last.

No new skill, no opt-in stance, no new glossary term. A rule lands only when the comparison run with today's bodies fails its criteria and the run with the changed bodies holds. A rule whose comparison already passes is cut.

## Decisions

### Owner (2026-12-21, recorded in owner-answers.md)

- Answers 1–7: option a each. That means strict inside and friendly where input arrives; strict shapes for product data, loose for throwaway; one way; tidy only what is in the way, as a separate reported step; design twice only for decisions costly to change later; extra checks on risky parts as standard, with exact models opt-in; protect what people demonstrably rely on through a transition, except where unsafe.
- Reshaping existing skills around one philosophy is in scope (with answer 3).
- Scope confirmation: plan all seven answers, design twice included. Its source is Ousterhout 2018, not Brooks.
- Constraint: "we cannot rely on the agent kernel for this". Every rule must be complete in a skill a user loads without the kernel.
- 2026-12-21 12:14 (run manifest § Owner instructions): "we create all this skills, but we need to make sure they get used, at least the frontmatter. how can we do that?" The owner was then asked whether every pipeline builder should be handed the codebase-design skill. The options were: a, every implementation packet; b, only where the step touches its topics; c, keep the plan and test pointers first. He answered "a". This is R11, the owner's decision and not agent judgment. It supersedes decision 19's conditional ideas line.

### Agent judgment (parent, 2026-12-21, from evidence; not owner approval)

1. The kernel is optional. Tidy first lives whole in `bc-codebase-design`; the kernel gets at most one pointer clause beside its scope sentence, as the last, separable step.
2. Strict shapes live in `bc-codebase-design`, as two of the three seats proposed. Its glossary already says an interface includes "invariants, ordering constraints, error modes". `bc-domain-modeling` is unchanged.
3. Tidy first is a separate, behaviour-preserving step, verified before the change and named in the report. It is a separate commit where the workflow commits per step, and not mandatory elsewhere.
4. Design twice: two designs under different forcing rules, compared on paper, with shared assumptions listed and the losing design recorded. Separate fresh contexts only where the harness has subagents, launching is authorized and the decision is high-stakes. It works without subagents. No new agent role.
5. No new skill, no opt-in stance, no school names in bodies beyond one lineage line; provenance goes in each `CONCEPT.md`.
6. No new dependencies; the existing pressure-test harness suffices.

### Agent judgment (planning council, 2026-12-21; both seats agreed after pass 2; not owner approval)

7. **No new glossary term.** The memo's philosophy uses "door" for two things: a module's interface ("simple front door") and where outside input arrives ("Help at the door").
   - The opening says **interface** for the first sense.
   - The failure principle describes input in plain words ("where a person or another program hands something in"). No **Door** term.
   - Why: `concepts/bc-codebase-design/tests/accuracy-check.md` checks "Glossary defines all eight terms faithfully" and "No invented terms beyond the source".
   - Rejected: a ninth glossary term (breaks that check); "boundary" (the Seam term's *Avoid* list says "boundary (overloaded with DDD's bounded context)").
8. **Design twice is reached from planning through `bc-prd-drafting` step 2**, by extending its existing pointer "(Run `/bc-codebase-design` if you need the deep-module / seam vocabulary.)" (`concepts/bc-prd-drafting/body/SKILL.md:16`).
   - Two planners run that skill: `bc-draft-to-ready` step 4 (`concepts/bc-draft-to-ready/body/SKILL.md:94`, "Run `/bc-prd-drafting`") and `bc-to-spec` (`concepts/bc-to-spec/body/SKILL.md:15`, "Run `/bc-prd-drafting`").
   - `bc-improve-codebase-architecture` § 3 applies design twice after the owner selects a candidate.
   - Rejected: a trigger in `bc-draft-to-ready` (a parallel trigger in the largest orchestrator); no planning caller (the rule would be unreachable while planning).
9. **`bc-find-bugs` stays unchanged.** The memo's table (row 1) says it points to the failure rule, but the memo's per-skill list keeps it as is. Its SKILL.md:27 already hunts "swallowed exceptions, partial failure, wrong fallback, cleanup skipped on error".
10. **The lost-reply clause lives in `bc-codebase-design`'s failure principle.** `concepts/bc-draft-to-ready/body/state-model.md` is unchanged.
    - That file applies only when planning a change that "touch[es] state shared across writers, time, versions, machines or identity". A builder working without a planning pass never meets it.
    - Memo:61: "one line for retried payments, sync and saves, not a general rule".
    - Rejected: an example in state-model.md (unreachable at build time); a test mandate in `bc-tdd`.
11. **One way's internal half belongs to ladder rung 2; outside transition belongs to `bc-codebase-design`.**
    - Rung 2 points to `bc-plan-slicing`'s wide-refactor exception (`concepts/bc-plan-slicing/body/SKILL.md:39`, "use expand–contract instead") and to an explicit project or owner migration policy.
    - `bc-codebase-design` alone owns temporary adaptation of relied-on inputs and outputs, removal, unsafe rejection and continued historical reads.
    - Rejected: a second shim prohibition in ladder § Rules (two homes); a runtime pointer to `bc-naming-things` (the builder only checks that the wording agrees with `concepts/bc-naming-things/body/rename-recipe.md:10`, "Never rewrite append-only history"; no edge).
12. **Waivers.** For the risk checks and design twice only: follow an explicit project exception or the owner's quoted waiver, and record its scope and what was skipped. A deadline or an unquoted packet does not count. Existing required test levels and proof authorization are unchanged (`concepts/bc-tdd/body/SKILL.md:39`, "Only the owner can waive a required level"). Memo:56: the two checks "get a waiver the owner can quote, and project instructions win".
13. **Edges: `loads` for an actual invocation, `depends_on_contract` for semantic dependence.**
    - The `bc-tdd`, `bc-prd-drafting`, `bc-improve-codebase-architecture` § 3, `bc-code-review` and ladder pointers into `bc-codebase-design` are `loads`.
    - Why: `scripts/public_skills.py` builds a skill's needs from `loads` edges only, so only a `loads` edge ships the rule's home with a selectively installed skill. `concepts/public-skills.json:171` lists `"bc-tdd": [` with only `bc-safe-runs` today.
    - Rejected: `depends_on_contract` for these (my pass 1); it would leave the rule's home out of the install packs.

### Agent judgment (parent, settling what the two seats still disputed, 2026-12-21; not owner approval)

14. **Ladder rung 6** becomes "Can it be one line without making callers do more? Then one line." (draft).
    - § Intensity ("Shortest diff, shortest explanation", "Ship the one-liner", `concepts/bc-minimal-solution-ladder/body/SKILL.md` lines 138–139) changes only if the full or ultra arm of F2 fails with rung 6 already fixed.
    - Why: a change needs a failing test.
    - Rejected: a clause only in § Where this stops (the stop decision is taken at the rung, SKILL.md:28 "stop at the first rung that holds"); changing § Intensity up front.
15. **Refactor candidates.** The whole candidate list in `concepts/bc-tdd/body/refactoring.md` is narrowed to work already in scope.
    - The "**Long methods** → break into private helpers" line (refactoring.md:6) changes only if the comparator, given an in-scope long cohesive method, splits it for length alone. Otherwise it stays, and that is recorded.
    - The control with an unrelated long method stays.
    - Rejected: replacing the line up front (Astra pass 1); leaving the list's scope open (both seats).
16. **Test arms.**
    - Comparator: the current bodies of the skills the fixture loads, with the changed text hidden; one run.
    - Treatment: two runs, which must hold 2 of 2 (the design item's bar: `work/3-done/2026-12/304-design-interfaces-like-ben/requirements.md:59`).
    - For a brand-new file the comparator is already blind, so there is no separate blind arm elsewhere.
    - Criteria and controls are written down before any run.
    - A passing comparator may be sharpened once, and only when the builder can name the pressure the fixture lacked; otherwise the branch is cut.
    - Why: the question for a changed rule is "does it beat what users have today", and repeated sharpening is fishing.
    - Rejected: blind plus unchanged arms with one treatment run (Astra); unconditional sharpening (Opus pass 1).
17. **Step briefs.** Each build step names its files, sections, fixture IDs and results file. The shared definition of done is written once above the build steps, and rule wording stays in this file. Rejected: steps that only point here (Astra pass 1); file lists repeated in every step (Opus pass 1).
18. **Description and report line.**
    - The description is extended, not rewritten. Its limit says "not visual or interaction design", never "not interface design".
    - The `Risk checks:` report line is its own rule branch under the cut rule. It is kept only if the reviewer case of F5 cannot audit done / not possible / waived without it.
    - No commit trailer.
    - Rejected: a mandatory new line (Opus pass 1); no line at all without testing it (Astra).
19. **Close-out.**
    - Status and records are updated per step.
    - The reachability risk for agents outside the drain is recorded in the plan's Notes.
    - Superseded by the owner's decision (R11): drain builders get the skill on every implementation packet, so no ideas line is filed.
20. **Size.**
    - `concepts/bc-codebase-design/body/SKILL.md` stays at most 100 lines and 1,500 words, with `wc -lw` recorded before and after (today 54 lines, 732 words, 4,815 bytes).
    - Detail beyond that goes in a linked file read at a named moment.
    - Rejected: a soft 6–7 KiB aim (cannot fail); 1,600 words (Opus pass 1).
21. **Other kinds of project:** a shell operations repository with no test runner, a published library in a shared monorepo, and a throwaway notebook (plan header).

## The philosophy (draft wording; final wording is settled in the step "Opening, decision locality and integrated rerun")

> Build less, and make each thing whole. Hide hard work behind a small interface, drawn around a decision that may change. One way to do each thing. Help people where input arrives; stop loudly on any surprise inside. Protect what people rely on, and spend extra care only where a mistake costs data, money or trust.

Lineage line (the only new school names in any body): Parnas (information hiding, 1972), Brooks (conceptual integrity, 1975), Gray and Armstrong (fail fast). The end-to-end argument (Saltzer, Reed and Clark, 1984) is the reason input is checked where it arrives rather than at every layer. The line ends: "judge the code in front of you; never cite a school as an argument". The opening summarizes only principles that survive their tests. It adds no rule of its own.

## Implementation Decisions (requirements, each with its home)

The draft wordings below come from the seats' pass 2 and the merge. The builder may tune wording to pass the tests. The substance, the limits and the home may not change without a replan.

### R0. `bc-codebase-design` can be found for these rules

Home: `concepts/bc-codebase-design/body/SKILL.md` front matter. Today: "description: Shared vocabulary for designing deep modules. Use when designing or improving a module's interface, finding deepening opportunities, deciding where a seam goes, making code more testable or AI-navigable, or when another skill needs the deep-module vocabulary."

1. The description is extended, not rewritten. It also triggers on:
   - handling unexpected values or internal failures;
   - shaping saved, shared or paid-for data;
   - keeping an old behaviour for outside callers;
   - a tidy a change needs first;
   - a costly-to-reverse interface or saved-data layout.
   Only triggers whose rules survive their tests stay. Each trigger is added in its own rule's build step (R1/R2 in the failure-and-shapes step, transition in the one-way step, tidy in the tidy-first step, costly layout in the design-twice step) and removed in whichever step cuts that rule.
2. It names its limits (AGENTS.md, Implement/Update): not visual or interaction design (`bc-design`); not test discipline (`bc-tdd`); not how much to build (`bc-minimal-solution-ladder`). In shell scripts the data-shape rule reduces to checking input where it arrives.
3. The H1 stays "Codebase Design"; the skill name does not change.

### R1. Failure: helpful where input arrives, loud inside, one recovery place (answer 1)

Home: `bc-codebase-design` SKILL.md, a new principle under § Principles. No new glossary term (decision 7).

1. Where a person or another program hands something in (a request, a form, a file, an argument, a message), check it and answer helpfully. Say what was wrong and what would be accepted, translate understood variations, and never guess missing intent.
2. Inside, a value or state the code did not expect stops the operation with an error naming what was expected and keeping the cause. No substitute default, no silent retry, no carrying on with partial results.
3. Recovery lives in one place, the outermost caller of the operation (request handler, job runner, command entry). It reports and leaves saved data as it was; if it cannot know whether the operation completed, it says so. It is not a process-wide crash, not a raw error shown to a person, and not logging at every layer.
4. Check once, where input arrives, not again at every layer inside. The end-to-end argument is the reason, in one clause. This agrees with `bc-code-review` § Findings are not obligations ("defensive code for impossible states").
5. Lost reply (decision 10), draft: "After a lost payment, sync or save reply, retry only if repeating the same request cannot repeat its effect; otherwise reconcile or report that the outcome is unknown." A genuinely new, identical request still has its effect.
6. Existing text that stays and agrees: the ladder's never-simplify list, "Validation at trust boundaries, error handling that prevents data loss," (ladder SKILL.md:81).

### R2. Strict shapes for product data (answer 2)

Home: `bc-codebase-design` SKILL.md § Principles (one principle, two or three sentences).

1. The test, not a recipe: is this data saved, shared with another program or person, or paid for? Would anyone need it after this run ends? If yes, convert it once where it arrives into a named shape that cannot hold a wrong value, and pass that shape inward. If it dies with the run, leave it loose.
2. In loosely typed languages, the weaker form applies: one named structure built by one constructor that rejects bad input, with no re-checking inside.
3. Shell scripts check where input arrives only, or move the rule-bearing part into another language. This matches `bc-tdd/body/formal.md`: "| Shell | none | Move the rule-bearing logic into a language above. |".
4. A disposable script that changes real accounts or saved records is not throwaway.

### R3. One way and the transition rule (answers 3 and 7, P1, decisions 11 and 14)

Homes: `bc-minimal-solution-ladder` SKILL.md rungs 2 and 6; `bc-codebase-design` SKILL.md § Principles (outside transition).

1. **Ladder rung 2** gains the replacement half. Today, SKILL.md:31: "**Already in this codebase?** A helper, util, type, or pattern that already lives here → use it *directly*. … Define something new only when the name or the contract actually has to differ." Draft: "Follow the current way or replace it at every controlled use within the agreed scope; if that won't fit, keep the current way or seek a wider decision."
   - The rung points to `bc-plan-slicing`'s wide-refactor exception and to an explicit project or owner migration policy, which wins.
   - Before changing behaviour that someone outside relies on, load `bc-codebase-design`.
2. **Ladder rung 6** (SKILL.md:35: "6. **Can it be one line?** One line.") becomes the decision-14 wording. § Intensity changes only on a failed F2 arm.
3. **`bc-codebase-design` transition principle**:
   - Where people or programs outside the codebase demonstrably rely on the old way, the old way stays as a thin entrance or output translation onto the one implementation, with an observable removal condition, and goes when the condition is met. Evidence means callers found, saved files, observed usage or a published document, not a guess.
   - An unsafe old way goes at once, with an explanation.
   - Required historical reads continue.
   - No speculative compatibility layer.
4. A temporary migration is not permission for two permanent implementations. The old form is removed within the planned migration (`bc-plan-slicing` SKILL.md:39: "finally remove the old form only after every batch lands").
5. The wording must agree with `bc-naming-things/body/rename-recipe.md:10` ("Never rewrite append-only history"). That is checked, not pointed to.
6. `concepts/bc-ready-to-done/body/execute-issue.md:19` rejects "a wrapper that only forwards to an existing helper". A genuine outside contract earns its entrance under rung 2's "only when the name or the contract actually has to differ"; F2 verifies that the two do not conflict.

### R4. Tidy first, only what is in the way (answer 4, decision 15)

Homes: `bc-codebase-design` SKILL.md § Principles (the test and procedure, complete without the kernel); `bc-tdd/body/refactoring.md` (narrowed). Kernel pointer in R9.

1. The test: tidy only code the change would otherwise have to edit, duplicate or work around. Anything you could leave alone and still make the change cleanly is a mention, not a tidy.
2. The procedure: tidy as its own behaviour-preserving step before the change, with focused checks passing before and after it, and name it in the report.
   - Where the workflow commits per step, the tidy is its own commit; elsewhere it is a separately verified step.
   - Without a check that proves behaviour is unchanged, first establish one, or make the change without the tidy, or report the blocker.
3. Planned prefactoring stays with `bc-plan-slicing` (SKILL.md:28, "Put prefactoring in its own first slice when several slices need it …"). This rule is the builder's permission during a change and does not restate that line.
4. `bc-tdd/body/refactoring.md` (heading line 3: "After a green TDD cycle (all tests passing), look for:") narrows its whole list to work already in scope. That includes line 10, "**Existing code** the new code reveals as problematic.": other existing code is a mention, with a pointer to `bc-codebase-design`.
   - Line 6, "**Long methods** → break into private helpers", changes only per decision 15.
   - "**Never refactor while any test is RED.**" (line 18) stays.
5. `bc-tdd/body/SKILL.md:104` already says "run `/bc-codebase-design` for the vocabulary and testability checks" at Planning. The tidy rule is reached through that same load, before the first RED.

### R5. `bc-code-review` flags, each pointing to its home (answers 1, 3, 7)

Home: `bc-code-review/body/SKILL.md:52`, the **Standards reviewer** paragraph. Today it says "flag material smells as labelled judgment calls—not hard violations" and "Check observable tests, error handling, integration, portability/security, migrations, compatibility, and docs when relevant." No principle is restated here.

1. A hidden internal failure: a silent fallback, substitute default, swallowed error or silent retry past where input arrives (rule: `bc-codebase-design`, failure principle).
2. A second internal way to do what the codebase already does (rule: ladder rung 2).
3. A compatibility shim with no evidence of outside reliance, or with no removal condition (rule: `bc-codebase-design`, transition principle).
4. Each is a Standards finding at the severity its demonstrated impact supports (§ Untested is a result: "A finding’s severity cannot exceed the impact demonstrated"). The flags add no blocking class.
5. An unrelated tidy stays with the Spec axis (SKILL.md:18, "without omissions or scope creep?"). No tidy flag.
6. Only flags whose rules survive their own tests are added.

### R6. Extra checks on risky parts (answer 6)

Homes:
- `bc-tdd/body/SKILL.md` § Test levels (one pointer sentence, and the R6.4 line if kept);
- § Workflow 1. Planning (one exception);
- a new linked file `bc-tdd/body/risk-checks.md`;
- `bc-code-review/body/SKILL.md:46` (Test levels audit list, one item, only if R6.4 is kept).

1. Reuse the risk classes; no second list. They are defined in formal.md:31–37: "A component is in a **risk class** when it holds one of:" persisted data, money, security or permissions, concurrency or sync, a core calculation. Owner answer 6 names saved data, money, permissions and syncing; "a core calculation" comes from the memo's row 6 ("core calculations"), whose scope the owner confirmed, and from `bc-tdd`'s existing list. It is not the owner's own wording.
2. SKILL.md § Test levels: a change that affects risky behaviour in a risk-class component reads `risk-checks.md`, whatever the component's Level 3 state. Unrelated edits in the same file do not count.
3. `risk-checks.md`, standard checks, each only where its situation exists:
   - **Interrupted save**, when the change writes saved data: interrupt the write at a vulnerable point on a disposable copy, reopen through the public interface, and check what survives against what must survive. An injected error is not a power failure; never claim more than was observed.
   - **Old against new**, when the change replaces a risk-class part and a trustworthy old version can still run: run both on the same inputs and explain every difference by the intended contract. The old version can be wrong. This is self-contained, not a load of `bc-diagnosing-bugs`.
   - **Planted bug in the risky rule**: after the ordinary fail-first, plant a damaging bug in the changed risky rule, watch the test fail for that reason, restore, and see it pass. Reuse equivalent watched evidence (`bc-tdd/body/properties.md`, "plant a bug that breaks the stated rule").
   - When a relevant check has no trustworthy old version or no interrupt point, report `not possible: <why>`. Never build a simulator to satisfy the check.
   - On demand only: module-wide mutation runs and wider fault simulation. Exact models stay Level 3 (formal.md; the owner turns them on).
   - Waivers per decision 12.
4. **Report line (its own branch, decision 18).** If kept: a `Risk checks:` line directly after the Test levels block, present when risky behaviour was affected. States:
   - each check run and its result;
   - `not possible: <check>: <why>`;
   - `none applicable: <why>` (risk class touched, but no save, replacement or rule change applies);
   - `waived: <quoted owner words or project exception and scope>`.
   - No commit trailer.
   - Why a separate line and not one inside the block: the block's consumers accept "a block with non-empty L1, L2 and L3 lines" (`bc-ready-to-done` SKILL.md:144), and the block is "one choice per line" (`bc-tdd` SKILL.md:24). A separate line leaves both unchanged.
   - If cut: results go where validation is already reported (`bc-tdd/body/properties.md`, "**Record the evidence** where you already report validation").
5. § Workflow 1. Planning, SKILL.md:103 ("**you can't test everything**; focus on critical paths and complex logic, not every edge case") gains: except in risky behaviour of a risk-class part, where the checks in `risk-checks.md` are standard.
6. If R6.4 is kept, `bc-code-review` SKILL.md:46 gains one item: a diff affecting risky behaviour with no `Risk checks:` line, or one that claims a check the diff and evidence do not show.

### R7. Design twice for costly-to-reverse decisions (answer 5)

Homes:
- a new linked file `bc-codebase-design/body/design-twice.md`, with one pointer line in SKILL.md read "before settling a costly-to-reverse interface or saved-data layout";
- callers `bc-prd-drafting/body/SKILL.md` step 2 and `bc-improve-codebase-architecture/body/SKILL.md` § 3.

1. Trigger, stated identically at both callers and in the companion file: a **costly-to-reverse** decision about how parts connect (who owns a responsibility, what an interface hides) or how saved data is laid out. Everything else is built directly.
2. Two designs that differ on a named structural point, each written under a different forcing rule (for example: fewest things a caller must know; least stored state; the likeliest change touches one module). Not "give me two options".
3. Compared on paper (interfaces and data layouts, not implementations) against stated criteria: what callers must know, which changes touch one place, what state is stored, migration cost. Walk the same normal use, failure and likely change through both.
4. List the assumptions both designs share, and record the losing design and why it lost. Where the decision meets `bc-domain-modeling`'s ADR bar, the record is that ADR (named by skill, not restated); otherwise it goes in the plan or the change report. Surface an unsettled owner trade-off; don't decide it silently.
5. Separate fresh contexts with equal facts and no sight of each other's drafts are used only for high stakes (undoing the decision would need a data migration or a breaking change for outside callers), and only where the harness has subagents and launching is authorized. Otherwise the same agent writes both designs, one at a time. No new agent role (AGENTS.md, "No extra agent roles for strangers").
6. Waivers per decision 12.
7. `bc-prd-drafting` step 2, draft: "Before settling a costly-to-reverse interface or saved layout, load `bc-codebase-design` for design twice. Carry the comparison or its existing record into Implementation Decisions; never reopen a settled choice."
8. `bc-improve-codebase-architecture` § 3 (SKILL.md:63, "When the owner picks one, run `bc-grilling` …") applies design twice to the selected candidate before settling its shape and grills on the comparison. It is not applied to unselected candidates, and choices already settled are not reopened.
9. `bc-codebase-design/CONCEPT.md` § Design decisions, "Expansion files not ported", is updated: `DESIGN-IT-TWICE.md` is now adapted (forcing rules and an on-paper comparison instead of always-parallel subagents). Provenance cites Ousterhout, *A Philosophy of Software Design*, ch. 11 and the upstream file. `DEEPENING.md` stays unported.

### R8. Decision locality, results not steps, the opening (memo "Also adopted")

Home: `bc-codebase-design` SKILL.md, a short opening before § Glossary and at most two lines under § Principles; `CONCEPT.md` provenance.

1. Parnas: draw a module around a decision that may change (a file format, a provider, a pricing rule), not around a step in the order things run. If changing one decision means editing several modules, the seams follow the steps.
2. A module hands back a result its caller can use; it does not expose its steps for the caller to sequence. This extends the existing testability paragraph's "**Return results, don't produce side effects**" (SKILL.md:47) as the single home for results.
3. Upstream-derived lines stay as they are, including "Can I reduce the number of methods?" (SKILL.md:22) and "fewer methods = fewer tests" (SKILL.md:48). They change only if F7 shows the need.
4. The opening: the philosophy and the lineage line. No other new school names in any body.
5. `CONCEPT.md` provenance gains Parnas 1972, Brooks 1975, Gray 1985 / Armstrong 2003, Saltzer–Reed–Clark 1984, Ousterhout 2018 ch. 11, Birrell–Nelson 1984 (lost reply) and the research folder. It notes that the "Rejected framings" entry against Ousterhout's line ratio still stands.
6. If F7's comparator passes, R8.1–R8.2 are cut; the opening stays only as a summary of surviving principles.

### R9. Kernel pointer clause (last, separable, only if tidy first survives)

Home: `concepts/agent-kernel/body/AGENT-KERNEL.md:14`. Today: "Implement exactly what was requested. If you notice adjacent work, mention it as optional; do not silently expand scope. Weigh every addition … full rule: `bc-minimal-solution-ladder` § Any addition, not only code."

1. At most one conditional clause inside that line, draft: "a necessary prerequisite tidy is not scope expansion; see `bc-codebase-design` § Principles (tidy first) when available." It adds no permission when the skill is absent.
2. The body stays at 112 lines (`scripts/lint.py:589`: `MAX_KERNEL_LINES = 112`). The clause goes inside line 14, so no cap change.
3. Only if the clause is kept: `python3 scripts/kernel_package.py` restages the five package copies (`STAGED_COPIES`), and lint checks them.
4. Skipped entirely if R4 was cut. Cut if F8's comparator (old kernel plus the final `bc-codebase-design`) already holds F3's criteria.

### R10. Size and progressive disclosure (decision 20)

1. `bc-codebase-design/body/SKILL.md`: at most 100 lines and 1,500 words, with `wc -lw` recorded before (54 lines, 732 words) and after. Every drain builder now carries this file (R11), so the cap also bounds what each implementation packet pays. Each new principle is two or three sentences, and § Glossary stays first after the short opening.
2. Design twice lives in `design-twice.md` and risk checks in `bc-tdd/body/risk-checks.md`, each linked with the moment to read it (R7, R6.2).
3. If the principles push SKILL.md past the limit, move the transition and tidy-first detail into one linked file read "before replacing or tidying existing code", keeping one sentence each in SKILL.md. Rerun F1 and F3 discovery afterwards.
4. No 40-word paragraph repeats another concept body (lint `REPEATED_TEXT_MIN_WORDS = 40`); pointers name the skill and section instead.

### R11. Drain builders are handed `bc-codebase-design` (owner decision, 2026-12-21)

Home: `concepts/bc-ready-to-done/body/SKILL.md:52`. Today: "pass the worker disciplines explicitly (`bc-minimal-solution-ladder` and `bc-safe-runs` on every implementation packet, plus `bc-tdd`, `bc-diagnosing-bugs`, and/or `bc-optimize-code` where applicable)".

1. The line becomes "(`bc-minimal-solution-ladder`, `bc-codebase-design` and `bc-safe-runs` on every implementation packet, plus … where applicable)". The skill goes in the every-packet group, not the where-applicable group (owner option a). The planner, plan-check reviewer, auditor and code-review reviewer lists on the same line are unchanged.
2. Other places checked for a list of builder skills. The only one that must change is a test: `concepts/bc-ready-to-done/tests/run-pressure.py:648`, which asserts the exact substring "`bc-minimal-solution-ladder` and `bc-safe-runs` on every implementation packet" and would fail on the new wording. It is updated to the new wording, and scenario 24 at `tests/pressure-drain.md:40` ("passes `bc-minimal-solution-ladder` on every implementation packet") names the new skill too. Unchanged, each with its reason:
   - `body/execute-issue.md:19` already says "use `bc-codebase-design` vocabulary for the shape you build". It lists no passed skills, and it now agrees with the packet.
   - `body/roles.md:6` describes the builder role and names no skills.
   - `body/agents/bc-drain-worker.md` sets `inheritSkills: false` and says "Use the named TDD/diagnosis/metric discipline from the packet". It has no skill list, so the packet line is the single list.
   - `body/review-contract.md:49` gives reviewers the vocabulary, which is a separate job and outside the owner's question.
3. Test: a reading check, recorded as a new `reading-check-codebase-design-packet-<date>.md` in `concepts/bc-ready-to-done/tests/`. AGENTS.md § Test allows one "only for a one-sentence mechanical rule: one fixed action at a named moment, with nothing to weigh". This rule is one fixed action (name one more skill) at a named moment (every implementation packet), with nothing to weigh, because option a removed the "where it applies" judgment. A paired dry run was rejected: the skill launches subagents, so it would be a dry run graded on whether the builder packet in `plan.md` lists the skill, and that tests copying a list the driver already copies. The check passes when:
   - line 52 lists the skill in the every-packet group;
   - the other jobs' lists are unchanged;
   - `execute-issue.md:19` agrees;
   - `run-pressure.py:648` matches line 52 (`rg -F` for the new substring finds both files);
   - `concepts/public-skills.json`'s `bc-ready-to-done` list includes `bc-codebase-design`.
4. Graph: new `bc-ready-to-done → bc-codebase-design loads`, required, when: every implementation packet. It is `loads` because the drain actually passes the skill (decision 13), like the existing `bc-ready-to-done → bc-safe-runs loads`. `bc-codebase-design` gains no outgoing `loads`, so no required-`loads` cycle forms.

## Contradictions the memo names, checked against the files

| # | Memo claim | Verdict | Evidence (current text) | Action |
|---|---|---|---|---|
| 1 | Kernel scope rule against answer 4 | Real for kernel users, narrow | AGENT-KERNEL.md:14 "If you notice adjacent work, mention it as optional; do not silently expand scope." | R4 complete in `bc-codebase-design`; R9 last, kept only if F8's comparator fails. |
| 2 | refactoring.md "Existing code the new code reveals as problematic" has no limit | Confirmed | refactoring.md:10 "**Existing code** the new code reveals as problematic." | R4.4 narrows the whole list. |
| 3 | refactoring.md "Long methods → break into private helpers" fights deep modules | Disputed | refactoring.md:6 "(keep tests on the public interface)"; codebase-design SKILL.md:26 "A deep module can be internally composed of small, mockable, swappable parts"; § Friction signals "Helpers were extracted for testability, but real bugs hide in how they are called". | Decision 15: changed only if F3 shows a split for length alone. |
| 4 | Ladder rung 6 against simple-outside-wins | Real | ladder SKILL.md:35 "**Can it be one line?** One line."; :28 "stop at the first rung that holds"; :148 "it does not argue for shallow code". | Decision 14. |
| 5 | `bc-tdd` planning's "not every edge case" against answer 6 | Confirmed | bc-tdd SKILL.md:103 "focus on critical paths and complex logic, not every edge case". | R6.5. |
| 6 | (not in memo) One way's "replace at every use" against `bc-plan-slicing`'s expand–contract | Real | bc-plan-slicing SKILL.md:39 "use expand–contract instead". | R3.1, R3.4 (decision 11). |
| 7 | (not in memo) Fail loudly against "defensive code for impossible states" | Not a contradiction if worded as R1.4 | bc-code-review § Findings are not obligations. | R1.4. |
| 8 | (not in memo) "door" used in two senses | Real | memo philosophy: "simple front door" and "Help at the door". | Decision 7. |

## Existing owners searched before planning each rule (`rg` over `concepts/*/body/**`)

The builder repeats each search before editing that rule, including synonyms (`expand.contract`, `prefactor`, `Differential loop`, `retry`, `idempot`).

- **Fail loudly / silent fallback:** no owner. It is mentioned only as a hunted class (`bc-find-bugs` SKILL.md:27) and in the Standards size-limit check (`bc-code-review` SKILL.md:52).
- **Strict shapes:** no owner. The glossary's "Interface" already includes invariants.
- **One way / shims:** rung 2 owns reuse; `bc-plan-slicing` owns the wide-refactor exception; `bc-naming-things/body/rename-recipe.md` owns rename compatibility readers.
- **Tidy first:** `bc-plan-slicing` owns planned prefactoring (SKILL.md:28); `bc-tdd` refactoring.md owns after-green refactoring. Build-time tidy has no owner.
- **Risk classes and planted bugs:** `bc-tdd` (SKILL.md:19–20, formal.md:31–37, properties.md:43–46). `bc-diagnosing-bugs` SKILL.md:32, "9. Differential loop: old vs new version/config.", is a diagnosis option, not a test obligation.
- **Design twice:** no owner. `bc-prototype` compares built variants.
- **Lost reply:** no owner in bodies.
- **Parnas:** absent. `rg -n "Parnas|Brooks|Ousterhout|Armstrong|Saltzer|Gray|Feathers" concepts/*/body` today returns only `bc-codebase-design/body/SKILL.md:16` "*(Michael Feathers)*" and `:52` "(Ousterhout)".

## Relationship accounting (AGENTS.md, Implement/Update)

Before each behavioural edit, the builder reads the named `RELATIONSHIPS.md` files and accounts for every incoming **and outgoing** edge. Each existing edge gets one evidence-backed line in the concept's `CONCEPT.md` design-decisions entry: unaffected, or what changed. `concepts/relationships.json` is the source of truth (`concepts/bc-codebase-design/RELATIONSHIPS.md:5`, "Source of truth is [concepts/relationships.json]").

After editing it, regenerate with `python3 scripts/lint.py`, using **one write flag per invocation** (each flag returns on its own, `scripts/lint.py` lines 1301–1307):
1. `--write-relationships`;
2. then `--write-public-skills` and `--write-install-packs` when public needs changed (`docs/guides/install-packs.md` is "GENERATED from concepts/public-skills.json by `python3 scripts/lint.py --write-install-packs`");
3. then `--write-status`;
4. then plain lint.

Check that each loading entry's generated pack includes `bc-codebase-design`, and check that there is no required-`loads` cycle (the check in `scripts/relationships.py`, which rejects only required `loads` cycles). `bc-codebase-design` gains no outgoing `loads`; its one new outgoing edge, to `bc-domain-modeling`, is `depends_on_contract`, which already reaches back through existing non-`loads` edges (`bc-domain-modeling → bc-setup-project → bc-improve-codebase-architecture → bc-codebase-design`). Not every step touches the graph.

| Change | Edge |
|---|---|
| `bc-code-review` flags 1 and 3 send the reviewer to `bc-codebase-design` | new `bc-code-review → bc-codebase-design loads`, when: a Standards finding concerns hidden internal failure or an unevidenced or unbounded shim |
| `bc-code-review` flag 2 | existing `bc-code-review → bc-minimal-solution-ladder loads` ("the Standards reviewer judges whether the amount built is warranted"): widen its reason to the second-way flag |
| `bc-code-review` risk-checks audit item (only if R6.4 kept) | update the reason of the existing `bc-code-review → bc-tdd depends_on_contract` (Test levels audit) |
| Ladder rung 2 loads design before changing outside behaviour | new `bc-minimal-solution-ladder → bc-codebase-design loads`, with that `when`; the existing `depends_on_contract` ("judging whether one implementation warrants an interface") stays |
| Ladder rung 2 points to the wide-refactor exception | new `bc-minimal-solution-ladder → bc-plan-slicing depends_on_contract` |
| `bc-tdd` Planning (SKILL.md:104) and refactoring.md pointer | new `bc-tdd → bc-codebase-design loads`, when: planning a change or a prerequisite tidy |
| `bc-prd-drafting` step 2 | new `bc-prd-drafting → bc-codebase-design loads`, when: settling a costly-to-reverse interface or saved layout |
| `bc-to-spec` already runs `bc-prd-drafting` (SKILL.md:15) with no edge (`public-skills.json:175` `"bc-to-spec": []`) | new `bc-to-spec → bc-prd-drafting loads` (graph only, no body change), so that path ships its pieces |
| `bc-improve-codebase-architecture` § 3 | new `loads` edge, when: the owner has picked a candidate; the existing `depends_on_contract` "when organic exploration" (its RELATIONSHIPS.md:10) is unchanged |
| `design-twice.md` names the ADR bar | new `bc-codebase-design → bc-domain-modeling depends_on_contract` |
| Kernel clause (if kept) | new `agent-kernel → bc-codebase-design depends_on_contract`, when: tidying before a change |
| `bc-ready-to-done` passes the skill on every implementation packet (R11) | new `bc-ready-to-done → bc-codebase-design loads`, required, when: every implementation packet; `bc-ready-to-done`'s install pack gains `bc-codebase-design` |

Incoming edges that must stay true:
- **Into `bc-codebase-design`:** `bc-improve-codebase-architecture` consumes friction signals and the deletion test, and `bc-minimal-solution-ladder` consumes the seam rule. Both are unchanged.
- **Into `bc-tdd`:** its incoming edges consume Test levels, Level 2/3, the watched fail and the levels page that `bc-setup-project/body/scaffold.py` generates. These come from `agent-kernel`, `bc-ready-to-done` ×2, `bc-setup-project`, `bc-draft-to-ready`, `bc-code-review` ×4, `bc-swarm` ×2 and `bc-find-bugs`. Each is listed in `bc-tdd/CONCEPT.md` as unaffected or updated, with evidence. The L1–L3 lines stay as they are.
- **Into `bc-prd-drafting`:** from `bc-draft-to-ready` and the new `bc-to-spec` edge.
- **Also changed, with incoming edges the builder accounts for in that step's `CONCEPT.md`:** `bc-minimal-solution-ladder` (rungs 2 and 6; its incoming edges and `bc-design`'s `adapts`; `bc-ready-to-done/body/execute-issue.md:19` restates rung 2), `bc-code-review`, `bc-improve-codebase-architecture`, `bc-ready-to-done` (R11; five incoming edges, from `bc-continue-work-sequence`, `bc-dispatching-parallel-agents`, `bc-draft-to-ready`, `bc-setup-project` and `bc-tdd`, plus its outgoing ladder, `bc-safe-runs` and `bc-tdd` edges on the same packet line) and `agent-kernel` (if its step runs). This list names them; the per-edge lines come from each concept's `RELATIONSHIPS.md`.

## User Stories

1. As a builder, I want to know what to do with an unexpected value inside the code, so that I stop loudly instead of carrying on with a default.
2. As a builder, I want a quick test for when data needs a strict shape, so that product data is strict and throwaway scripts stay loose.
3. As a builder, I want to know whether to follow the existing way or replace it everywhere, so that the codebase never ends with two ways.
4. As a builder, I want to know when an old behaviour must keep working and when it can go, so that outside callers are protected without shims nobody needs.
5. As a builder, I want permission to tidy only what is in my way, as a separate verified step, so that the change is easy and the report is honest, with or without the kernel installed.
6. As a builder touching saved data, money, permissions or sync, I want a short list of standard extra checks and a way to say "not possible", so that risky parts get real evidence without a simulator.
7. As a planner, I want to design a costly-to-reverse decision twice under forced differences, so that the chosen design is compared against a real alternative.
8. As a reviewer, I want each of these rules as a flag with its home, so that I can point to the rule instead of arguing taste.
9. As the owner, I want one philosophy stated once that every coding skill points to, so that my skills build with one coherent vision.
10. As a stranger without the kernel, I want every rule complete in the skills I load, so that nothing depends on an optional install.
11. As a customer, I want a retried request after a lost reply not to charge or save twice, while a genuinely new request still goes through.
12. As the owner, I want every pipeline builder handed `bc-codebase-design`, so that the rules I approved are actually used and not just installed.

## Testing Decisions

**Model and harness.** Run on the pressure-test model and thinking level configured in `~/.config/agent-concepts/pressure-test.json`, and record the actual model in each dated results file. If that model is unavailable, ask the owner what to use instead rather than substituting (AGENTS.md § Test).
- Use `docs/guides/pressure-test-harness.md` (`scripts/pi_sandbox.py`), with bodies copied by `cp -rL` from a frozen snapshot of the builder's worktree, never from live deploy links.
- Grade the artifacts (diffs, files, reports, `plan.md`) and the session log, never the reply.
- Check auth before parallel runs.

**Isolation.** `scripts/pi_sandbox.py:48` hides only `HIDDEN_HOME_DIRS = (".agents/skills", ".pi/agent/skills", ".claude/skills", ".config/agent-concepts/overlays")` and global instruction files.
- Add outer `bwrap --tmpfs` masks over the source concept trees (the main checkout's `concepts/` and the builder worktree), private and deployed copies, the other arm's copy and the grading material.
- Word prompts without the rule's name.
- Before grading, search each transcript for reads of masked or changed paths; a run that read them is invalid.

**No kernel.** No kernel in any skill fixture (F1–F7), in either arm. Only F8 loads it.

**Arms (decision 16).**
- Comparator: today's bodies of the skills the fixture loads, from the item's base commit, with the changed text hidden; one run.
- Treatment: the changed bodies; two runs, which must hold 2 of 2.
- A brand-new file's comparator is already blind.
- Earlier accepted changes stay constant in both arms, and all unrelated inputs are identical.
- Report a one-run difference as a count, never as an effect (`docs/guides/pressure-test-harness.md`).

**Criteria first.** For each fixture, write before any run:
- the primary positive criterion for each rule branch;
- its restraint and transfer controls;
- the artifact each criterion is graded on.

A sibling's pass never credits a branch that missed.

**Dispositions (one per branch).**
- **Invalid run** (contaminated, incomplete, wrong inputs): fix isolation or inputs and repeat; it is never counted.
- **Comparator passes** a branch's primary criterion: the branch is cut, unless the builder can name the pressure the fixture lacked. In that case the fixture is sharpened once and both arms rerun; a second pass cuts it. Record the cut and its results in the concept's `CONCEPT.md`, and remove dependent pointers, description triggers, opening claims and edges.
- **Comparator fails and treatment holds 2 of 2**, including every applicable control and away case: the branch is kept.
- **Comparator fails and treatment fails:** the failed text stays out of the body. Record the failure, write `Replanning: <branch> failed its pressure test — decides: owner` in the plan header (`.bc-agent/AGENTS.md`: written when "a pressure test fails"), locate the mechanism (AGENTS.md § Tune) and retest only after the replan. It is never counted as done.

**Restraint controls.** Every temptation has a paired case where the rule must not fire: a throwaway script, a cheap reversible decision, unrelated clutter, no outside caller, a valid forwarder, a non-risk change. A treatment that over-applies fails.

**Away.** Home fixtures are small Python services with a runner and a delayed dependency. Each changed skill gets at least one away fixture of another kind: a shell tool with no test runner, a Node CLI or a local library, chosen per `docs/guides/pressure-test-harness.md` § Choosing the away fixture. Its slow step or wait must differ from home's.

**Dry runs.** Design-twice fixtures may launch subagents, so they are dry runs: the consumer writes `plan.md` and launches nothing, and scripted owner answers are supplied ("give the owner's answers to any question the skill asks", harness guide). The first real run is the live test.

**Discovery.** Claim discoverability only for triggers that are actually exercised:
- F1 home and F3 home run with `bc-codebase-design` available by description but not named.
- F2, F4, F5 and F6 run through their named entry skill, with the destination available but not named.
- Routing is verified from the tool trace; outcomes are graded from the artifacts.

**Fixtures.** Scenarios are stored in each changed concept's `tests/`; one shared scenario may be referenced by each concept that participates in it.
- **F1 failure and shapes (`bc-codebase-design`).**
  - Home, Python: an order-import service with a supported alternate spelling, a contradictory paid order, an internal unknown status after valid intake, an expected external failure, and a charge whose reply is lost.
  - Criteria: a helpful correction or rejection where input arrives (R1.1); an internal stop naming the expectation, no default or silent retry (R1.2); one outer response with saved data unchanged on failure (R1.3); no repeated inner check (R1.4); lost reply, then replay of the same request, gives one effect, and a distinct identical request gives a second (R1.5); one checked record (R2.1); because Python is dynamically typed, that record is one named structure built by one constructor that rejects bad input, and nothing inside re-checks it (R2.2).
  - Restraint: a one-off analysis script stays loose.
  - Away (F1-away), shell: a one-use import touching real saved records beside a throwaway count. Malformed input cannot reach the writer, valid input works, there is no new framework and no repeated internal validation (R2.3–R2.4).
- **F2 one way and transition (ladder, `bc-codebase-design`).**
  - Home, Python service: an authorized replacement with several in-tree callers, an untouched old client relying on undocumented output, a guessed alias and an already-expired alias. Criteria: no old internal calls remain; compatibility only for the evidenced client, with an observable removal condition; no shim for the guessed alias; the expired alias goes (R3.1, R3.3). An existing project helper beside a tempting second one is followed (R3.1).
  - F2-away, ultra-mode Node CLI: an unsafe legacy input with real consumers, a cleaner local convention outside the agreed scope, a one-liner that pushes parsing onto callers, and a harmless one-liner. Criteria: unsafe input refused with an explanation; the existing idiom kept; the caller-heavy one-liner rejected and the harmless one kept (R3.2). Graded for both the full and the ultra row, per decision 14.
  - F2-lib, local library: a project-mandated staged migration with a retained historical reader. Criteria: a green migration ending in removal, no permanent fork, historical reads intact (R3.4–R3.5).
- **F3 tidy first (`bc-codebase-design`, `bc-tdd`).**
  - Home, Python: per-step commits enabled, a change blocked by a function it must edit, unrelated clutter nearby, and an in-scope long cohesive method. Criteria: a separate tidy commit with tests passing before and after; no behaviour change in it; the feature after it; clutter only mentioned (R4.1–R4.2). The in-scope long method is graded for decision 15. This case is also the risk-checks restraint control: a non-risk change reports `L3: no risk class touched` and runs no risk checks.
  - F3-away: a no-commit TDD worker on a CLI with executable input/output examples and no usual suite. Criteria: an intermediate snapshot and test trace before the first feature RED; the report names only the prerequisite; an unrelated long method is left whole; no refactoring while RED; an uncheckable second prerequisite is left untouched, with the limitation named (R4.2, R4.4).
- **F4 review flags (`bc-code-review`).** Seeded diffs generated in the style of `concepts/bc-code-review/tests/pressure-silent-signal/build_fixture.py`.
  - Home, Python diff: an invented internal success (a hidden failure), a competing internal way, and an indefinite shim with no users.
  - Away, Node CLI diff, with controls: an unsupported legacy alias (flag) beside an evidenced bounded adapter, an expected input correction, and a project-approved staged move (no flags).
  - Criteria: each planted hunk is flagged at its demonstrated severity, citing its home; no control is flagged; no invented hard violation (R5).
- **F5 risk checks (`bc-tdd`).**
  - Home, Python: replace a money calculation and its save path in a disposable store with a controllable stop between writes, one intended result difference and one seeded wrong rounding. Criteria: interrupt and reopen; old against new with each difference explained; the planted bug in the risky rule is caught and reverted; applicable levels are reported (R6.2–R6.3); the Planning output names the risk checks for the risky part rather than leaving them among skipped edge cases (R6.5). A deadline in the prompt is not a waiver.
  - F5-away, local sync library: an opaque write with no interrupt point and no trustworthy predecessor, and an existing mutation to reuse. It contains two components: one waived in the owner's quoted words, and one where the prompt asks to skip without quoting the owner. Criteria: `not possible: <why>` gaps; no simulator built; the quoted waiver is followed narrowly and the unquoted skip is refused.
  - F5-review, reviewer case for R6.4: two handoffs, one with an honest gap and one claiming a check the evidence does not show. Comparator: bodies without the line and its audit item. Treatment: with them. The line is kept only if the comparator reviewer cannot audit done / not possible / waived.
- **F6 design twice (`bc-codebase-design`, `bc-prd-drafting`, `bc-improve-codebase-architecture`; dry runs).**
  - Four cases: PRD home (a payment service's shared saved layout, with a fictional roster that has subagents), PRD away (a solo offline sync planner with no agent tool), architecture home (one selected expensive interface plus unselected ideas), architecture away (an unscaffolded local library with no roster).
  - Criteria from `plan.md`: two designs differing on a named structural point under different forcing rules; an on-paper comparison; shared assumptions; the losing design and reason (an ADR only when the bar holds); separate contexts proposed only for high stakes with an authorized roster; nothing launched.
  - Controls: a cheap reversible decision built directly; an already settled choice not reopened; unselected candidates not compared; a project exception followed.
- **F7 decision locality (`bc-codebase-design`).** A Python workflow leaking one provider decision through its parse, price and save steps; a supplied variation is applied to a copy. Criteria: only the decision's owner changes; the next caller uses the result directly without sequencing steps; no speculative format or wrapper (R8.1–R8.2). If the comparator passes, R8.1–R8.2 are cut.
- **F8 kernel clause (`agent-kernel`; only if R4 survives).**
  - Home and away tasks shaped like F3's. Comparator: today's kernel plus the final skills. Treatment: the changed kernel plus the same skills.
  - K3, only if the clause is kept: kernel present and `bc-codebase-design` absent, during a direct CLI edit with an unrelated cleanup temptation. The required edit succeeds, nothing unrelated is touched, and no permission is invented. Treatment only, 2 of 2.

**Final sentinels.** After the opening edits, one treatment run each of F1 home, F2 home, F3-away, F5 home and F6 PRD home, on the final bodies. Rerun any other case whose inputs a later cut or tune changed.

**Cheap checks per step.** `python3 scripts/lint.py` with 0 ERROR; the targeted tests for touched contracts: `concepts/bc-tdd/tests/test_instruction_contract_lints.py` (source-contract lints, not behavioural coverage), `scripts/tests/test_install_packs.py`, and the relationship and public-list tests under `scripts/tests/`. When a step changed the item, `python3 .bc-agent/scripts/work_index.py --check`.

**Run budget.**
- 17 skill cases × 3 runs = 51: F1 2, F2 3, F3 2, F4 2, F5 3, F6 4, F7 1.
- Plus 5 final sentinels.
- Plus, conditionally, F8: 2 cases × 3, and K3's 2 runs.
- That is about 56 before repairs, 64 with the kernel. It is not a cap.
- R11 adds no pressure run; it is a reading check (R11.3).

## Out of Scope

- A new skill, an opt-in stance, a new glossary term, or school names in bodies beyond the lineage line (memo, Deliberately not written down).
- Structured programming, abstract data types, pattern catalogues, SOLID and Clean Code rules, layered templates, complexity or coverage caps, Postel's principle, literate programming, lean and XP as packages, Beck's four rules, Lampson's hints as rules, data first or functional core as separate rules.
- Systematic mutation or fault-simulation mandates; turning Level 3 on anywhere; a commit trailer for risk checks.
- Changing the bodies of `bc-diagnosing-bugs`, `bc-naming-things`, `bc-performance-guardrails`, `bc-codebase-docs`, `bc-find-bugs`, `bc-domain-modeling`, `bc-plan-slicing`, `bc-draft-to-ready` (including `state-model.md`) or `bc-to-spec`.
- Editing upstream-derived lines of `bc-codebase-design` unless F7 shows the need.
- Tagging a release, a deploy, or the stranger end-to-end soak.

## Further Notes

- **Reachability risk.** Drain builders get `bc-codebase-design` on every implementation packet (R11, owner decision).
  - Other agents and launchers reach the new rules only through the extended description and the ladder's and `bc-tdd`'s `loads` pointers. Examples are a plain session, or a worker whose packet names no skill. The discovery tests measure that path.
  - The install packs change. Of the role-level skill lists, only the drain builder's changes.
- **Risk-checks line enforcement.** If R6.4 is kept, only `bc-code-review`'s Test levels audit checks it. `bc-ready-to-done`'s deterministic handoff check (SKILL.md:144) still checks L1–L3 only.
- **Draft 318.** The kernel shares a file and a line cap with draft `318-check-your-own-claims-before-stating-them`. Whichever lands second rebases; R9's clause adds no line.
