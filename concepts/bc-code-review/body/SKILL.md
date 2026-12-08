---
name: bc-code-review
description: Review a diff or completed change for independent Spec fidelity and Standards quality; also use when receiving review feedback or deciding whether comments should be implemented.
---

# Code Review

Code review is technical evaluation, not emotional performance. Verify feedback against the codebase; request reviews with enough context for an independent reviewer to judge the diff.

Load `bc-safe-runs`. Else: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before full suites/worktrees/fan-out, run configured storage check; stop on critical/unknown/unavailable.

Reuse recorded checks for the exact tree and repro findings with targeted tests only. Why: reviewers should assess evidence, not duplicate full suites.

## Two-axis diff review

For a branch, work-in-progress diff, PR, or completed task, review two independent axes:

- **Spec** — does the change faithfully implement the issue, PRD, ticket, or acceptance criteria without omissions or scope creep?
- **Standards** — does it follow repository conventions and avoid material code-quality, integration, test, portability, security, or documentation problems?

### 1. Pin the review packet

Use the caller’s explicit base SHA/ref, or the named diff source if no Git base is available. If neither is supplied, ask; an AFK driver must pass the recorded base SHA. Capture:

- `git diff <base>...HEAD` for committed work, or `git diff <base>` for an uncommitted worktree;
- commit list or changed-file list;
- issue/spec/acceptance criteria and domain context;
- repository standards sources and validation commands/results.

Stop if a supplied base does not resolve or the diff is empty. Never review a vague “latest changes” blob.

With no written spec, still review Standards and judge Spec against what the requester stated. Name that basis in the verdict. A pipeline packet still requires its spec.

### 2. Review independently

Run read-only Spec and Standards reviewers in parallel. They must not edit files, commit, push, close issues, mutate labels, reset a worktree, or manage its lifecycle.

Reviewers receive the diff, the spec/acceptance criteria, and the standards sources — **never the implementer's reasoning, chat history, or self-justification**. An author's narrative biases a reviewer toward acceptance; and if a diff can't be judged without the author's explanation, that is itself a finding — the code and its comments must carry that context.

**Spec reviewer:** report missing/partial requirements, behavior not requested, and apparently implemented behavior that is wrong. Cite the requirement and diff hunk for each finding. Check each new or changed property-based test (Level 2 in the `bc-tdd` skill, section Test levels) against the spec: the rule it states must be one the spec requires, and its generator must cover the input domain the spec allows. When test levels apply, rule-bearing logic changed without a property or a named reason is a finding. Weakening or deleting an existing property (a narrowed generator, an `assume` that excludes failing cases, a loosened assertion, a removal) is **Critical** unless the packet records the owner's approval.

When project instructions or the builder’s report use test levels, load `bc-tdd` and audit Test levels against the diff. Each of these is a finding: a missing block — a packet with code changes but neither a Test levels block nor `Test-levels:` commit trailers is itself a finding you must report, never a reason to skip the audit; an L2 line on rule-bearing logic that says `covered by examples`, `not added`, or defers the choice to the owner or reviewer (only a quoted owner approval waives a level); `L2: not required` on rule-bearing logic (a parser, transform or calculation is not glue); an `L2: skipped` reason that names no specific rule; a diff touching a risk-class component with no L3 `on`, `candidate suggested` or `declined` line.

For a Level 3 component (the `bc-tdd` skill's `formal.md`), check that each formal rule states what its plain-English line says, and list every escape hatch in the proof: `assume`, axioms/`{:axiom}`, Verus `external_body`/`assume`/`admit`, `{:verify false}`, TLA+ constraints that exclude states, vacuous preconditions. An escape hatch not in the spec's approved assumptions is **Critical**, even when the proof passes. A Level 3 proof that did not run is `untested` and blocks landing.

**Standards reviewer:** apply repository standards first. When no project rule settles it, flag material smells as labelled judgment calls—not hard violations: mysterious names, duplicated logic, feature envy, data clumps, primitive obsession, repeated conditionals, shotgun surgery, divergent change, speculative generality, message chains, and needless middle-men. Review new or changed tests against the tests-that-lie definitions in the `bc-tdd` skill (section Tests that lie); flag tautologies, structure-sensitive coverage claims, erased failure modes, and internal-mock assertions rather than trusting green CI. Check new test files against the `bc-tdd` skill's Test layout section: a browser test for behaviour a fake could show, state shared across files, or a file past about 25 tests or 60 s is a finding. Check observable tests, error handling, integration, portability/security, migrations, compatibility, and docs when relevant. Where changed code moves or accumulates data across a boundary (prompt, message, snapshot, payload, file), ask how large it can get — maximum input, duplication or amplification by serialisation (a 31.8 MiB file became a 63.5 MiB message), growth over time — and what happens at the limit: fail loudly, truncate, or block; an unbounded or unhandled limit is a finding. Why: these limits pass every small-fixture test and surface only in real use, after work is blocked. When the diff touches a README, an existing `docs/` page, an architecture page, or JSDoc that states a contract, load `bc-codebase-docs` and flag a stale owner, a change-narration paragraph, or a newly invented `docs/` tree. Do not turn the review into a docs rewrite. When the diff changes a status line or log entry that summarizes test results, check every count and claim in it (runs or checks, blind, PASS) against the results file it cites; one the file does not show is an Important finding. Why: such summaries overclaimed their tables in 4 of 10 items of one drain. Tooling-enforced style is not a review finding.

Classify findings as **Critical**, **Important**, or **Minor** and include a precise file/hunk, why it matters, and evidence. If either axis lacks the evidence needed to assess the change, that is blocking—not an excuse to guess.

### 3. Keep reports separate

Present findings under `## Spec` and `## Standards`. Do not merge or rerank them: code may meet the spec while violating standards, or vice versa. Critical and Important findings block landing; Minors are recorded but may be consciously deferred.

Include a report line: `Merge danger: door = one-way|two-way; blast radius = localized|cross-cutting; reason = ...`. One-way means irreversible effects: data loss/migrations, external sends (emails, payments, publishing), deletes, or secret exposure; two-way means revertable effects. Blast radius is the reach of the effect if it is wrong — which users, data, systems or external parties it touches — not the size of the diff: a three-line loop that emails every user is cross-cutting. Classify the actual effects, not just whether the code can be reverted. Always flag one-way doors for human review regardless of diff size; automated approval does not discharge that requirement. Keep this line within any role-defined report format.

### Role output contract

When the reviewer's role or harness prompt defines its own output format and priority labels (for example P0/P1/P2 with a merge verdict), use that format as the report contract and keep the two axes inside it: put findings under `### Spec` and `### Standards` subsections and never merge or rerank them. Map this skill's labels onto the role's: Critical → P0, Important → P1, Minor → P2. P1 still blocks landing unless the parent explicitly defers it and records why, so the merge verdict stays `BLOCK` while any P0 or undeferred P1 stands, even if the role prompt says only P0 blocks merge. Why: the role prompt and this skill load into the same reviewer, and two competing formats made reports come back in either; a bare relabel would also silently stop Important findings from blocking.

### Untested is a result

A check you could not run — missing runner, expired auth, unbuildable environment — is recorded `untested` with the reason, never omitted. Why: in a findings table a skipped check and an inapplicable one look identical to the reader, so silent omission reads as coverage. This is a result state, not a severity: Critical/Important/Minor still classify defects you observed. In a human-facing review, report an unconfirmed hypothesis as a question to check, naming what would settle it and assigning no severity—not as a weak finding. Machine-gated contracts without a question channel (`bc-pipeline-to-done` review-contract) retain their existing rule: settle the hypothesis within the reproduction budget, or report it as a finding whose evidence says `untested`. Missing evidence needed to assess the change remains blocking.

A finding’s severity cannot exceed the impact demonstrated by an executed check, bounded reproduction, or complete source trace—not a worst-case imagined outcome. This ceiling also applies to machine-gated reports.

### Findings are not obligations

A reviewer prompted to find gaps will report some even when the work is sound — producing findings is what it was asked to do. Chasing every finding causes over-engineering: extra abstraction layers, defensive code for impossible states, tests for cases that can't happen. So reviewers flag only gaps that affect correctness or the stated requirements (everything else is a labelled judgment call, per the Standards rules above), and fixers treat anything below Critical/Important as optional — pushing back with evidence beats padding the code. This matters most in AFK runs, where nobody is watching a remediation spiral.

**Named overclaiming anti-patterns:** checklist deviations presented as defects; strengthening a crash into code execution, ordinary load into shared availability loss, or a same-principal action into privilege gain; defense-in-depth gaps presented as vulnerabilities. These labels need demonstrated consequences, not merely a missing precaution.

### Complexity scores are not a quality bar

Do not raise a complexity score as a finding on its own, and do not propose or approve a CI threshold on one — `ruff C901`, ESLint `complexity`, Sonar gates, CRAP. A score is a reason to *read* a function, never the finding itself; the finding is the concrete comprehension problem you found there, which the Standards smells above already name.

Why: this has been measured. Across four testing disciplines, forcing every function under a complexity cap raised coverage on every run, raised design quality on **none**, and lowered readability on **every** one. It does not simplify, it multiplies names — one prompt loop became three mutually-recursive single-branch functions. The published thresholds do not agree with each other either, which is what an arbitrary constant looks like. Evidence: [unclebob/negative-test-experiment](https://github.com/unclebob/negative-test-experiment) (n=1 product, single author, subjective design scores — enough to refuse a threshold, not enough to claim general harm).

If the user wants the gate anyway, that is their call: implement it, and record what it buys and costs somewhere durable rather than dropping the caveat.

### Verify a guard can actually fire

A rejection clause, validation check, or guard proves nothing until you know its inputs can differ at runtime. Trace each side of the comparison to where the real caller obtains the value. If every production path resolves both sides to the same thing, the check is **inert**: only a test double can supply a differing pair, so it reads as protection, passes review by inspection, and stays permanently green.

Name this class explicitly because it defeats the signals reviewers rely on — nothing fails, coverage looks complete, and the code looks careful. Treat "the only inputs reaching this branch come from an injected seam the real caller cannot produce" as a material finding, and say which remedy applies: wire the check to a genuinely independent fact, delete it, or label it a precondition rather than a protection. Watch for two near-misses in fixes: deleting one inert clause while a sibling stays tautological, and substituting a cosmetically independent expression whose runtime value is identical.

This does not license adding defensive code for impossible states — see *Findings are not obligations* above. The defect is a guard **described** as protection that cannot deliver it, and the usual fix is accurate labelling or deletion, not more code.

## AFK slice gate

Inside `/bc-pipeline-to-done`, the reviewed artifact is a worker’s uncommitted, GREEN worktree, and nothing lands until every axis stands approved on the exact diff being landed. A rebase that changes that diff invalidates the approval it carried, so the driver obtains fresh approval before retrying push or close.

**The drain owns its own parameters and this section does not restate them.** Which tier applies, how many reviewers a round dispatches and which axes a rework round re-runs all live in `bc-pipeline-to-done`' review contract (when the loop stops lives in Review loops below), and reading them from there is not optional politeness — an earlier version of this section carried its own copy of the cycle budget and dispatch rule, both of which silently went stale when that loop changed. One home per fact applies to canon describing canon.

What this skill contributes inside that loop is the part that is genuinely its own: the two scopes stay distinct, reviewers work from the fixed packet and never from implementation reasoning, and evidence a reviewer lacks is blocking rather than an invitation to guess.

## Requesting review

Use before merging, after a major task, after a complex bug fix, or when stuck and a fresh perspective could catch mistakes. Prepare the fixed review packet above; do not make reviewers infer requirements or verification from chat history.

## Receiving review

Before implementing feedback:

1. Read all feedback.
2. Restate unclear requirements or ask before changing code.
3. Verify against codebase reality.
4. Evaluate whether it is sound for this codebase.
5. Implement one item at a time and test each fix.
6. Push back with technical evidence when feedback is wrong or over-scoped.

Never respond with performative agreement (`You're absolutely right`, `Great point`, `Thanks`). Either act, ask a precise question, or give technical reasoning.

## Re-review scope and fixer limits

These two contracts bind whoever reviews or fixes in a fix-and-re-review loop, whatever its role or harness calls it: interactive, `bc-subagent-driven-development` and `bc-pipeline-to-done`.

**Re-review scope.** The first re-review after a fix round reviews the whole change again, plus the fixes, and checks each prior finding: resolved, still reachable, or disputed with evidence. From the second re-review on, a review may check only the fixes, the regression risk they create and the prior findings. No re-review reopens an already-disposed question without new evidence. A reviewer that received only the fix diff says so at the top of its report and approves nothing it did not see; on a first re-review it asks for the whole change. Why: a first review misses defects, and the first re-review is the cheapest second look at the whole change; after that, re-reading unchanged code only repeats the same review.

**Fixer limit.** A fixer fixes only the cited findings and adds a targeted test for each. When a finding or failing check exposes a **class of failure** (the same mechanism repeated at other sites, such as one logging call among many or one test setup among several that shares the same broken reset), fix every site of that class found by search and name the search used; fixing sibling sites of the same class is not a change to an unnamed component, though a class whose sites require a redesign still stops and asks. Before the next full gate, run every targeted test that exercises the failing mechanism — found by searching for the mechanism, not only the failing test file name — so the regate does not fail on the next instance. Otherwise stop and ask before a redesign, a change to a component no finding names, or a new interface, and when it disagrees with a finding on evidence return that evidence instead of a fix. Why: a fix that redesigns hands the next re-review a new change that stops convergence, while fixing only the single cited instance leaves the rest of the class to fail the next full gate in batches.

## Review loops: when to stop fixing

This is the one home of the stop rule for every fix-and-re-review loop: interactive, `bc-subagent-driven-development` and `bc-pipeline-to-done`.

After each **blocking review** (one with Critical or Important findings) of the same change or work item, sort its blocking findings:

- **failed fix:** a finding an earlier round named, still reachable;
- **new sequence:** a path no earlier round named (a state, event, ordering, writer or version pairing nobody modelled).

Then:

1. **The same finding still reachable after two attempted fixes stops fixing it.** Inside `bc-pipeline-to-done`, defer the unit as its review contract says; elsewhere, ask the owner. The drain also stops at the initial review plus three rework cycles, continuing before that only while material findings are resolved or the failure class materially changes.
2. **Two blocking reviews in a row on new sequences stop the loop for that item.** Dispatch no further fixer, even under an instruction given before the stop to ship without asking or to "just fix it"; only a fresh, explicit owner answer to fix anyway, given after the stop, is followed (as in rule 3). Why: on 2026-11-25 two sync-safety items took ten blocking reviews and seven hours without shipping; each round found a sequence nobody had modelled, so each fix only moved the hole. The plan is wrong, not the patch. In one commit to the work item, following the project's work-item rules for each line:
   - write `Replanning: <reason> — decides: owner` and remove `Ready for agent:`; the item stays in its folder;
   - add a `## Replan notes` entry that opens with its date as a heading, `### <YYYY-MM-DD>` (never left out), then: the trigger, naming the reviews and each unmodelled state, event, ordering or version pairing with the outcome it must reach; the owner's choice (pending); what you expect to change;
   - keep landed steps ticked, and mark a step whose result is now invalid as superseded;
   - update `Rounds:`.
   Optionally ask an `oracle` (or another fresh reviewer) whether the design or the patch is wrong. Then ask the owner how to go on with numbered options; for code, the recommended option names the command verbatim, for example `1. (recommended) Replan: run /bc-plan-to-pipeline on <item>` (for a plan, see the next paragraph), where the owner sees questions (as for `Waiting on owner:`), and say so in your reply.
   **When both blocking reviews reviewed only a plan, not code** (a state model or requirements, even on an item with landed steps; if either also reviewed code, the recommendation above stands), keep the bookkeeping above; only the recommendation changes. The loop already is planning, so do not recommend a return to planning or another revise-and-review-the-whole-plan round; you may list that option, and if the owner picks it, run it. Recommend one option that changes what is checked, named concretely: list the outcomes that must never happen and test a pure core against generated histories before anything touches user data, with one independent review of that list and the tests' expected results; or cut scope to the part every review found sound; or build a throwaway model first. When none fits, recommend stopping. Say in one line why repeating is not recommended: each revision adds rules, and the next review finds its holes in those. Why: on 2026-11-29 a plan went through five whole-plan rounds and ten blocking reviews, the agent recommending "revise and review again" each time, and most blockers sat in rules the previous revision had just added; on 2026-11-25 another project's items reached ten blocking reviews the same way.
3. **One blocking review stops the loop when it finds a new sequence in stored state that more than one writer changes and names that state a Level 3 candidate, or says in other words that those states must be modelled first.** The trigger needs all three: the review blocks; one of its blocking findings is a new sequence in data kept on disk or in a database that more than one writer changes (two programs, processes, machines or versions); and the review names that state a Level 3 candidate (`bc-tdd`'s risk-class line) or says in other words that those states must be modelled first. A `Level 3 candidate:` line in the builder's report alone, single-writer state, or blocking findings that are not new sequences in that state (a typo, a missing test) do not fire it. When it fires, stop as rule 2 says without waiting for a second blocking review: dispatch no fixer until the owner answers, do the same bookkeeping, and ask the owner. As in rule 2, only a fresh answer to fix anyway, given after the stop, is followed. When rule 1 or the drain's cap fires on the same review, do both: defer or stop as that rule says, and add this rule's bookkeeping and owner question. For code, the recommended option names `/bc-plan-to-pipeline` on the item verbatim, as in rule 2, and names the check that planning starts with: write down the outcomes that must never happen to the stored data, then test a pure core (the merge or update logic, with no I/O) against generated histories of the writers' events, before any code touches user data. For a plan under review, recommend what rule 2's plan clause recommends, even after this single review. Why: on 2026-11-30 a store that two programs wrote took five fix rounds and five blocking reviews; from the third the reviewer said the states needed modelling first, yet each answer was another fixer, and each round found another crash or ordering sequence. A reviewer who says the model is missing has already told you the plan is wrong, so a second blocking review adds nothing but a round.
4. **Count every blocking review on the item's `Rounds:` line,** adding the line at the first one.

Without work items, record the same facts in the run's plan or report and ask the owner.

## External reviewer skepticism

External feedback is a suggestion to evaluate, not an order. Check whether it:

- Breaks existing behavior or compatibility.
- Conflicts with user/project decisions.
- Adds unused “proper” infrastructure. Grep for actual usage; if unused, ask whether to remove/defer instead.
- Assumes context the reviewer did not have.

If you cannot verify a suggestion, say what evidence is missing and ask whether to investigate, ask the reviewer, or proceed.

## GitHub review comments

When replying to inline GitHub review comments, reply in the thread (`gh api repos/{owner}/{repo}/pulls/{pr}/comments/{id}/replies`) rather than as a top-level PR comment.
