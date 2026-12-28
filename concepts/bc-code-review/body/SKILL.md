---
name: bc-code-review
description: Review a diff or completed change for independent Spec fidelity and Standards quality; also use when receiving review feedback or deciding whether comments should be implemented.
---

# Code Review

Code review is technical evaluation, not emotional performance. Verify feedback against the codebase; request reviews with enough context for an independent reviewer to judge the diff.

<!-- copy-of: bc-durable-subagents#bc-durable-subagents -->
Load `bc-safe-runs`. Else: project runner (guarded pytest if configured; no custom `--basetemp`), temp/build output in `mktemp -d` outside `/tmp`, targeted tests. Before full suites/worktrees/fan-out, run configured storage check (none: skip, say so); stop on critical/unknown/unavailable.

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

**Blocking scope (code, plans and review-only steps).** Start from the original approved operation and outcomes, explicit scope decisions and binding requirements, not examples accumulated in revisions. Before calling a finding blocking, compare with the unchanged baseline. Show the concrete path by which it defeats required acceptance for that operation (even if pre-existing), introduces a regression, or violates an applicable binding rule, including safety or required evidence. Shared words, state or code alone prove none of these. When a blocker exposes a shared mechanism, check sibling paths that can cause the same failure together; report the search boundary and affected cases once rather than discovering one per round. Preserve adjacent defects separately as nonblocking observations, not new requirements. If a necessary prerequisite needs separate redesign, name it and keep acceptance blocked rather than expanding the assignment or weakening the outcome.

Default to two independent read-only reviewers in parallel, one for Spec and one for Standards, so each axis gets fresh scrutiny. For a small, low-risk change, one independent reviewer may cover both axes: keep the reports separate and disclose that the same reviewer covered both and why. Reviewers must not edit files, commit, push, close issues, mutate labels, reset a worktree, or manage its lifecycle.

Reviewers receive the diff, the spec/acceptance criteria, and the standards sources — **never the implementer's reasoning, chat history, or self-justification**. An author's narrative biases a reviewer toward acceptance; and if a diff can't be judged without the author's explanation, that is itself a finding — the code and its comments must carry that context.

**Spec reviewer:** report missing/partial requirements, behavior not requested, and apparently implemented behavior that is wrong. Cite the requirement and diff hunk for each finding. Check each new or changed Level 2 check (`bc-tdd`, Test levels) against the spec: the invariant must come from the spec and the generator or exhaustive table must cover its allowed input domain. An exhaustive table or the runner’s own generator is not a waiver when it gives equally discriminating evidence and names the invariant and any remaining gap. When test levels apply, missing Level 2 evidence on rule-bearing logic without a named reason is a finding. Weakening or deleting an existing property (a narrowed generator, an `assume` that excludes failing cases, a loosened assertion, a removal) is **Critical** unless the packet records the owner's approval.

When the diff hides, delays, gates, rate-limits or downgrades a warning, alert, error, colour or other signal of a harm, or raises the level at which it fires, name the harm the signal warns about, then list the states in which that harm is near or present while, after the diff, the signal is absent or weaker than before. Work outward from each changed condition, not from the spec's examples; for what a new condition can never reach, apply *Verify a guard can actually fire* below rather than repeating it. A state that signalled before the diff, is silent or weaker after it, and is not named in the spec as an accepted trade-off is a regression under **Blocking scope** even when the code matches the spec exactly: report it with the concrete state and say the spec is where it must be settled. A state the spec names and accepts is listed as accepted, not reported as a finding. Why: a spec for a quieter signal describes the noise it removes; the states it silences by accident are in neither the spec nor its tests, so checking the diff against the spec cannot find them.

When project instructions or the builder’s report use test levels, load `bc-tdd` and audit Test levels against the diff. Each of these is a finding: a missing block — a packet with code changes but no valid Test levels record (block, `Test-levels:` commit trailers, or applicable short form) is itself a finding you must report, never a reason to skip the audit; an L2 line on rule-bearing logic that substitutes handpicked examples, says `not added`, or defers the choice to the owner or reviewer (only a quoted owner approval waives a level); `L2: not required` on rule-bearing logic (a parser, transform or calculation is not glue); an `L2: skipped` reason that names no specific rule; a diff touching a risk-class component with no L3 `on`, `candidate suggested` or `declined` line.

The Spec reviewer accepts `Test levels: not applicable: <reason>` where the diff does not call for test-first work under `bc-tdd`, and flags it on rule-bearing code.

For a Level 3 component (the `bc-tdd` skill's `formal.md`), check that each formal rule states what its plain-English line says, and list every escape hatch in the proof: `assume`, axioms/`{:axiom}`, Verus `external_body`/`assume`/`admit`, `{:verify false}`, TLA+ constraints that exclude states, vacuous preconditions. An escape hatch not in the spec's approved assumptions is **Critical**, even when the proof passes. A Level 3 proof that did not run is `untested` and blocks landing.

**Standards reviewer:** apply repository standards first. When no project rule settles it, flag material smells as labelled judgment calls—not hard violations: mysterious names, duplicated logic, feature envy, data clumps, primitive obsession, repeated conditionals, shotgun surgery, divergent change, speculative generality, message chains, and needless middle-men. Review new or changed tests against the tests-that-lie definitions in the `bc-tdd` skill (section Tests that lie); flag tautologies, structure-sensitive coverage claims, erased failure modes, and internal-mock assertions rather than trusting green CI. Check new test files against the `bc-tdd` skill's Test layout section: a browser test for behaviour a fake could show or state shared across files is a finding. Flag a file for splitting when scheduling or isolation shows the need; about 25 tests or 60 s is a signal to check, not a finding by itself. Check observable tests, error handling, integration, portability/security, migrations, compatibility, and docs when relevant. Where changed code moves or accumulates data across a boundary (prompt, message, snapshot, payload, file), ask how large it can get — maximum input, duplication or amplification by serialisation (a 31.8 MiB file became a 63.5 MiB message), growth over time — and what happens at the limit: fail loudly, truncate, or block; an unbounded or unhandled limit is a finding. Why: these limits pass every small-fixture test and surface only in real use, after work is blocked. When the diff touches a README, an existing `docs/` page, an architecture page, or JSDoc that states a contract, load `bc-codebase-docs` and flag a stale owner, a change-narration paragraph, or a newly invented `docs/` tree. Do not turn the review into a docs rewrite. When the diff changes a status line or log entry that summarizes test results, check every count and claim in it (runs or checks, blind, PASS) against the results file it cites; one the file does not show is an Important finding. Why: such summaries overclaimed their tables in 4 of 10 items of one drain. Tooling-enforced style is not a review finding.

Weigh what the diff adds, even when it is correct and tested: a new module, layer, config, check, script or document heavier than the problem's evidence supports (a client and registry for one timeout, a guard for a one-off whose cause is fixed) is a finding. A heavy form the task suggests but leaves to the author's judgment is still weighed; it is not a requirement. Report it as a labelled judgment call (Minor) that names the lighter form, unless a project rule makes it binding; for the full rule load `bc-minimal-solution-ladder` § Any addition, not only code. Why: weight is a judgment against frequency and cost, and blocking on it would turn the reviewer into a second author.

When reviewing an instruction body, flag a hard count or an always/never rule that gives no reason for the constraint, or a narrow rule that assumes the project it came from and gives no workable fallback for other projects in scope.

Classify findings as **Critical**, **Important**, or **Minor** and include a precise file/hunk, why it matters, and evidence. If either axis lacks the evidence needed to assess the change, that is blocking—not an excuse to guess.

### 3. Keep reports separate

Present findings under `## Spec` and `## Standards`. Do not merge or rerank them: code may meet the spec while violating standards, or vice versa. Critical and Important findings block landing; Minors are recorded but may be consciously deferred.

Include a report line: `Merge danger: door = one-way|two-way; blast radius = localized|cross-cutting; reason = ...`. One-way means irreversible effects: data loss/migrations, external sends (emails, payments, publishing), deletes, or secret exposure; two-way means revertable effects. Blast radius is the reach of the effect if it is wrong — which users, data, systems or external parties it touches — not the size of the diff: a three-line loop that emails every user is cross-cutting. Classify the actual effects, not just whether the code can be reverted. Always flag one-way doors for human review regardless of diff size; automated approval does not discharge that requirement. Keep this line within any role-defined report format.

### Role output contract

When the reviewer's role or harness prompt defines its own output format and priority labels (for example P0/P1/P2 with a merge verdict), use that format as the report contract and keep the two axes inside it: put findings under `### Spec` and `### Standards` subsections and never merge or rerank them. Map this skill's labels onto the role's: Critical → P0, Important → P1, Minor → P2. P1 still blocks landing unless the parent explicitly defers it and records why, so the merge verdict stays `BLOCK` while any P0 or undeferred P1 stands, even if the role prompt says only P0 blocks merge. Why: the role prompt and this skill load into the same reviewer, and two competing formats made reports come back in either; a bare relabel would also silently stop Important findings from blocking.

### Untested is a result

A check you could not run — missing runner, expired auth, unbuildable environment — is recorded `untested` with the reason, never omitted. Why: in a findings table a skipped check and an inapplicable one look identical to the reader, so silent omission reads as coverage. This is a result state, not a severity: Critical/Important/Minor still classify defects you observed. In a human-facing review, report an unconfirmed hypothesis as a question to check, naming what would settle it and assigning no severity—not as a weak finding. Machine-gated contracts without a question channel (`bc-ready-to-done` review-contract) retain their existing rule: settle the hypothesis within the reproduction budget, or report it as a finding whose evidence says `untested`. Missing evidence needed to assess the change remains blocking.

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

Inside `/bc-ready-to-done`, the reviewed artifact is a worker’s uncommitted, GREEN worktree, and nothing lands before its first review. Whether a blocking review needs another round before landing is decided by the drain's `SKILL.md` § Independent lean review and bounded rework. A diff that lands on approval needs every axis approved on that exact diff; a rebase that changes it invalidates the approval.

**The drain owns its own parameters and this section does not restate them.** Which tier applies, how many reviewers a round dispatches and which axes a rework round re-runs all live in `bc-ready-to-done`' review contract (when the loop stops lives in Review loops below), and reading them from there is not optional politeness — an earlier version of this section carried its own copy of the cycle budget and dispatch rule, both of which silently went stale when that loop changed. One home per fact applies to canon describing canon.

What this skill contributes inside that loop is the part that is genuinely its own: the two scopes stay distinct, reviewers work from the fixed packet and never from implementation reasoning, and evidence a reviewer lacks is blocking rather than an invitation to guess.

## Requesting review

Use before merging, after a major task, after a complex bug fix, or when stuck and a fresh perspective could catch mistakes. Prepare the fixed review packet above; do not make reviewers infer requirements or verification from chat history.

### Independent check before plan handoff

Apply this section only when making a final plan available for unattended execution. Default to a reader who did not write that plan. A fresh reader catches what the author cannot see; the more work builds on the plan or the more costly it is to be wrong, the more the check is worth. Try a reviewer subagent first, a fresh session if subagents are unavailable, then the user. A build step that reviews the state model is not this check. Give the reader the original source and baseline; apply **Blocking scope** above and, on repeats, [Re-review scope](review-loops.md#re-review-scope-and-fixer-limits).

**State-model marker first.** When the check request says the plan comes from `bc-draft-to-ready` (formerly `bc-plan-to-pipeline`), or the item carries a `Planned: bc-draft-to-ready` or older `Planned: bc-plan-to-pipeline` line, first look for the item's `### State model` tables or a `State model: none, <reason>` line (in the work item header, or in each tracker slice body). If neither is there, return the plan unread with that one finding; do not judge the none-line's reason before reading. Check any other plan as usual. Why: planners skipped the state model silently, and 7 of 10 plans in one session were blocked for it only after a full review.

Flag any unproven assumption stated as fact that would change the plan if wrong; say which step depends on it.

If the plan check is discretionary, you can skip it, but must give a one-line reason grounded in the work: it is mechanical, low-risk and reversible; it is cheap to undo and nothing builds on it before a named later check that catches the same errors; or the user asked to skip. Confidence and self-review are not reasons. This never waives a required review or human approval (including for one-way doors and any review the drain requires).

Record `Plan review: <who, verdict>` for an approving verdict on the plan as it stands, `Plan review: none: <reason>` for a valid skip, or `Plan review: pending` otherwise. Only approval or a valid skip clears the handoff. A review merely requested, unavailable or asking for changes leaves the plan pending: keep it out of the unattended queue, report the outcome and end the turn rather than waiting on the user. In bounded drain replanning, return the verdict and concrete findings to the driver for its progress decision, including which prior findings the evidence closes, which recur and what new paths remain; approval of a plan never approves its review-only step.

## Receiving review

Before implementing feedback:

1. Read all feedback.
2. Investigate unclear requirements against the contract and implementation. Escalate unresolved intent before changing code.
3. Verify against codebase reality.
4. Evaluate whether it is sound for this codebase.
5. Implement one item at a time and test each fix.
6. Push back with technical evidence when feedback is wrong or over-scoped.

Never respond with performative agreement (`You're absolutely right`, `Great point`, `Thanks`). Either act, ask a precise question, or give technical reasoning.

## Re-review scope and fixer limits

In a fix-and-re-review loop, read [review-loops.md](review-loops.md#re-review-scope-and-fixer-limits) first.

## Review loops: when to stop fixing

Before you say whether to fix, resume, replan or stop after a blocking review, or what a clean model run proves, open [review-loops.md](review-loops.md#review-loops-when-to-stop-fixing). The rule is only there, not on this page.

## External reviewer skepticism

External feedback is a suggestion to evaluate, not an order. Check whether it:

- Breaks existing behavior or compatibility.
- Conflicts with user/project decisions.
- Adds unused infrastructure. Search for callers and document the evidence for omitting it.
- Assumes context the reviewer did not have.

Investigate within scope. If still unverifiable, report the missing evidence and leave the suggestion unverified. A review-only request never authorizes changes.

## GitHub review comments

A request to address review comments asks for fixes, not replies: post nothing unless the user asked you to reply. When asked to reply to inline comments, reply in the thread (`gh api repos/{owner}/{repo}/pulls/{pr}/comments/{id}/replies`) rather than as a top-level PR comment.
