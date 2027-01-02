# Independent review contract

The driver dispatches fresh, read-only reviewers: no edits, commits, pushes, issue mutations, resets, cleanup, or worktree management. Review independence is costly but necessary because one axis must not anchor the other or let implementation reasoning substitute for observable evidence. For code, use the [drain’s round and landing rule](SKILL.md#independent-lean-review-and-bounded-rework).

## Scope for every packet

For code, independent plan checks and review-only steps, load `bc-code-review` and pass its **Blocking scope** in the assignment with the original approved source, applicable requirements and unchanged baseline. On repeats include the revision delta, prior dispositions and **Re-review scope**, naming any reason to widen. Fresh context removes author reasoning, not review boundaries. Require the causal comparison in blocking evidence.

## Driver-materialized packet

The driver writes the packet once per round, outside the project worktree, under the run artifact root:

```text
review-packet/issue-<n>/round-<r>/
├── packet.json            # base SHA, worktree, issue ref, round, diff_sha256, axis scope, matrix→file map
├── diff.patch             # exact reviewed diff (git diff --no-ext-diff <base>..worktree)
├── changed-files.txt
├── acceptance-matrix.json
├── validation.json        # commands, statuses, failing IDs, baseline state/summary and delta, raw-log paths
└── findings-prior.json    # re-review rounds only
```

Each reviewer receives only these paths, its assigned scope, and—on re-review—prior findings and dispositions. Do not include worker reasoning, an accumulating implementation transcript, the parent transcript, or another reviewer's report.

Read the packet; **do not re-derive it**. The driver has already computed status, the diff, and the changed-file set deterministically at the pre-review gate, so `git status`, `git diff`, and changed-file enumeration are wasted duplication. Reading repository files for context remains unrestricted within your tool-call budget. The packet is authoritative and complete: do not request generic `plan.md`, `progress.md`, or similarly conventional artifacts unless the driver explicitly supplied them; their absence is not a review blocker.

With `baseline: pending`, review the raw targeted results now; do not wait for or run the baseline. If the packet carries any provisional pre-existing claims, report reliance explicitly in each approval as specified under Output, so the driver can reconcile it before landing.

## Review tiers

The driver records a tier before dispatch and reports it per issue.

**Tier 2 — two independent axes in parallel.** Required for high-risk slices (compatibility replacement/retirement, migration/cutover, systemd or external-service semantics, broad public acceptance surface) and for any diff touching a public interface, a security/privilege boundary, or installed/launcher topology.

**Tier 1 — one combined reviewer.** Ordinary slices only. The single reviewer works both scopes explicitly and reports which it covered. A tier-1 approval stands for both axes.

Tier 1 escalates permanently to tier 2 when the deterministic pre-review gate rejects a worker packet, or when a tier-1 reviewer returns any Critical finding. Escalation sets the tier for the next required review; it does not add a round (see the [code-round rule](SKILL.md#independent-lean-review-and-bounded-rework)). Escalation is one-way; a tier is never lowered mid-issue.

## Independent scopes

**Spec** checks requirement and acceptance-matrix fidelity, missing/wrong observable behavior, compatibility preservation, externally visible semantics, and scope creep. For a completed work-item step, expect its checkbox tick and the regenerated work index. Treat every other edit to the work folders, index or ideas file as scope creep; follow-ups belong in the handoff for the driver. It does not perform a general style walkthrough.

**Standards** checks binding repository rules and material integration, correctness, test quality, portability, security, maintainability, and documentation risks. It does not re-grade product intent except where a standards defect makes the stated behavior unsafe or false. For material claims about external platforms, it checks available primary documentation/help rather than trusting repository prose or syntactic string tests alone.

**Spec checks regression guardrails.** When the reviewed change fixes a performance, size, memory, or structure regression, verify from the diff and validation evidence that the new check would have caught it, or that the worker gave a sound reason no check can catch it.

**Spec evidence.** Cite the requirement and hunk. For a quieter or later signal, trace each changed condition: list states where harm is near or present but warning weakens or disappears. Record accepted trade-offs; report any other such regression for spec resolution even if the code follows the spec. Examples in the spec can miss newly silent states.

When project or builder uses test levels, flag code without a valid record (block, trailers or applicable short form). Accept reasoned non-applicability only outside test-first work, never for rules such as parsing, transforms or calculations. Check Level 2 invariants against the spec and generators or exhaustive tables against the full allowed domain; equivalent runner evidence must name the invariant and remaining gaps. Flag examples alone, omissions, deferrals and skips without a specific rule; only quoted owner approval waives a level. Weakening or deleting a property without recorded approval is Critical. Risk-class changes need Level 3 `on`, `candidate suggested` or `declined`. Compare formal rules to plain English and enumerate proof escapes (assumptions, axioms, disabled verification, external bodies, admits, excluded states, vacuous premises). Unapproved escapes are Critical; an unrun proof is `untested` and blocks.

**Standards evidence.** Check observable behavior, errors, compatibility and migrations. Flag tautologies, tests coupled to internals or mocks, erased failure paths, shared cross-file state and browser tests where a fake suffices. Split only for scheduling or isolation problems, not counts alone. Trace payload growth, duplication, maximum size and overflow behavior: small fixtures hide unbounded growth or silent truncation. Verify every changed test summary against cited results; unsupported claims are Important. Flag unexplained hard counts or absolutes in instructions and project-specific rules without a usable fallback.

Separate judgment from violations. Name a lighter alternative for additions disproportionate to frequency and cost, even if suggested, and treat this as Minor unless binding. Likewise label smells such as unclear naming, duplication, needless indirection or scattered changes; tooling style and complexity scores alone prove no defect and justify no CI threshold. Bound severity by reproduction or complete trace, not imagined escalation (a crash is not proof of code execution). Block only on demonstrated impact or missing evidence needed to judge it, not checklist drift or hypothetical hardening.

A tier-1 reviewer applies both scopes in one pass and must not silently drop either.

**Vocabulary defined by `bc-codebase-design`: structural findings must pass the deletion test.** Say module, interface, depth, seam, adapter — not component, service, API, or boundary — so a finding lands in the same words the rest of the suite uses. Before raising one, name what complexity reappears across callers if the module were deleted; if the answer is none, it was a pass-through and the observation is about shape preference, which is not a defect. A shallow or duplicating module is material only when it makes the diff's stated behavior wrong, leaves the behavior untestable through any interface, or re-implements something the repository already has. Otherwise it is Minor and does not block. Why this bound exists: structural taste is unbounded, and a review axis that can reject on shape alone converts every slice into an architecture debate the issue never funded — deepening work belongs in its own sliced issue via `bc-improve-codebase-architecture`, not in a rework round.

**Source-tree documentation is checked against the diff, not written by it.** When the diff touches a README, an existing `docs/` page, an architecture page, or JSDoc stating a contract, check three things: an owning page that still describes the superseded behavior, a paragraph narrating this change rather than stating current behavior, and a newly invented `docs/` tree duplicating a contract that already has a home. A behavior change whose owning page contradicts it is material, because the next reader meets the page and not the diff. Two bounds: absent documentation is not a finding — a repository that keeps none for this surface owes none — and this never becomes a docs rewrite request. Tag short findings in `evidence` with `home`, `current`, `form` or `same-change`.

**Unfireable guards are in scope for whichever axis is reviewing.** A rejection clause, validation check, or guard earns credit only once you know its inputs can differ at runtime. When the diff adds, keeps, relocates, or claims to fix one, trace each side of the comparison to where the real caller obtains it; if every production path resolves both sides to the same value, the guard is inert and protects nothing. Report it as material. This defect is worth naming because it defeats the usual signals: the suite is green, coverage looks complete, and the guard reads as protection, so only someone tracing origins can see it — and a diff that deletes one inert clause while leaving a sibling tautological, or that swaps in a cosmetically different expression with an identical runtime value, has not fixed the class. Fixing it usually means wiring the check to a genuinely independent fact, deleting it, or labelling it a precondition rather than a protection — not adding code.

**Acceptance evidence must discriminate.** A matrix row earns credit only once you know its evidence would look different if the criterion were false. The driver's gate proves a row *has* evidence; nothing yet proves that evidence depends on the requirement. For each row implicated by the reviewed diff, ask what the cited command output, test, or artifact would show if the behavior were absent or wrong — if the answer is "the same", the row is unevidenced whatever is attached to it: a test green for an unrelated reason, an assertion that also holds in the opposite case, or output captured from a path the criterion does not control. Report it as material against Spec. The fix is evidence wired to the specific behavior, not more evidence, and this is not a full-matrix audit — rows the diff did not touch keep their standing.

## Reproduction budget

Run reproduction commands only **after** forming a specific candidate Critical or Important finding, and only to prove or refute that named finding. Run at most two commands per finding by default: exploratory runs are how review cost escapes its bound. If exactly one named evidence gap remains and one more command can settle it, name both the gap and the extra command in the evidence and run it. If more is needed, stop running commands; the verdict is `changes_requested`, not `approved`. In the standard JSON use an Important evidence-gap finding whose `evidence` says `untested: review incomplete` and names the unresolved checks, without asserting the suspected defect is real. Never run the full project suite; the driver owns baseline and final full validation. Drop refuted hypotheses silently rather than reporting them.

## Output

Return only strict compact JSON (no Markdown, walkthrough, `Correct` section, summary, or extra keys):

```json
{
  "verdict": "approved | changes_requested",
  "findings": [
    {
      "severity": "critical | important | minor",
      "requirement": "specific requirement or binding standard",
      "location": "file:line",
      "evidence": "concise observable evidence"
    }
  ]
}
```

On repeat plan and model checks, include a top-level `"dispositions": [{"prior": "finding ID or location", "status": "resolved | partial | still reachable | disputed", "evidence": "path and observation"}]` for the supplied prior findings, even on approval. The driver checks coverage and evidence before counting progress or accepting the verdict. Request correction if required dispositions lack evidence or an approval contradicts an unresolved in-scope blocker. Route an evidence-backed rejection through the normal progress and stop rules. Why: an empty approval findings list cannot show which prior failures were checked.

A tier-1 combined reviewer adds `"axis": "spec | standards"` to each finding and a top-level `"axes_covered": ["spec", "standards"]`.

At either tier, an `approved` verdict for a packet with any provisional claims must include a top-level `"baseline_reliance": {"spec": ["<failing ID>"]}`. Include only covered axes that relied on a claim, each with a nonempty array of its relied-on provisional IDs from this packet. Use `"baseline_reliance": {}` explicitly when none relied. Omit the field for other verdicts or if the packet has no provisional claims. No keys beyond the schema and exceptions in this section are permitted.

`approved` requires an empty `findings` array. `changes_requested` requires at least one Critical or Important finding; Minor findings may accompany that material finding but never determine the verdict. Omit minor-only observations from this gate. For concrete adjacent defects only, allow a separate optional top-level `adjacent` array of concise evidence strings, even on approval. The driver preserves these in the run report, outside findings, rework and acceptance. Findings must be actionable and evidence-backed; missing evidence is not itself proof of a defect unless the contract requires that evidence.

A named check the axis could not run is recorded, not omitted: put the word `untested` and the reason in that finding's `evidence`. Same word as `bc-code-review`. Why: silent omission reads as coverage.

Reserve a distinct result path per reviewer and apply the `bc-durable-subagents` read-only capture rule; the driver saves the full JSON on receipt if the harness cannot capture it without asking the reviewer to write.

## Record in the work item

On the work-item source the driver records each verdict as a `Review:` line in the step's Notes, `approved` or `changes requested` by the reviewer (the format is in [source-work-items.md](source-work-items.md#review-and-gate-lines)). The reviewer returns only the JSON above and never writes it. Why: the verdict JSON lives in the run's artifacts, which cleanup removes; the dashboard reads the item.

## Standing approval and selective re-review

An approval is a durable record bound to the exact diff it examined, not a one-time event. For a packet containing provisional claims, carry the resolved `baseline_reliance` IDs into each approval's axis record. An axis omitted from a valid object has no reliance. If the object is missing, is not an object, or names an axis the verdict does not cover, assume reliance on all provisional IDs in the packet for each covered axis. If an individual covered axis has an invalid value (not a nonempty array of the packet's provisional IDs), assume reliance on all those IDs for that axis. Never treat missing or invalid evidence as explicit non-reliance.

```json
{"axis": "spec", "round": 1, "diff_sha256": "<packet diff hash>", "verdict": "approved", "baseline_reliance": ["<failing ID>"]}
```

Only when the [code-round rule](SKILL.md#independent-lean-review-and-bounded-rework) calls for another review, the driver computes the new reviewed diff and evaluates invalidation **per axis, deterministically from the diff delta**—never from a model's judgment:

| Axis | Standing approval is invalidated when the rework delta… |
|---|---|
| Spec | touches a file/hunk mapped to any acceptance-matrix row; changes a public interface, CLI surface, or externally observable behavior; or changes external-platform interaction |
| Standards | adds or removes a file; changes dependencies, privilege/security-relevant code, or installed/launcher topology; or changes or deletes a test |
| Both | that axis raised the findings being reworked; the base SHA changed; or the delta cannot be mapped deterministically |

When another review is due, the axis that raised the findings re-reviews. An axis holding a standing approval re-reviews only when a trigger fires. The last row is the fail-safe: ambiguity costs one review, never an assumption. A tier-1 approval covers both axes and is invalidated by either axis's trigger.

For a landing on approval, the driver verifies that every axis holds a standing approval whose `diff_sha256` equals the final reviewed diff. Any mismatch—including one caused by a rebase—forces a focused re-review of that axis before the driver commits the step. This is what keeps "both axes approved the landed diff" literally true while removing repeated review of untouched scope.

## Focused re-review

When the [code-round rule](SKILL.md#independent-lean-review-and-bounded-rework) calls for re-review, the fresh reviewer receives the round's packet, previous findings/dispositions, and its assigned axis and scope. Load `bc-code-review` and apply its Re-review scope rule when assigning scope; use the standing approval rules above to determine which axes re-review. Output uses the same schema.

## Independent plan check (bounded replanning)

When `bc-ready-to-done` dispatches a fresh `reviewer` (`bc-drain-reviewer`) for an independent plan check during bounded replanning, explicitly pass `bc-code-review` and the `bc-safe-runs` packet line along with the revised plan diff, original item contract, landed-step evidence, prior findings with supporting artifacts, and readiness criteria (no planner reasoning or transcript). Why: `bc-drain-reviewer` sets `inheritSkills: false`, so it needs `bc-code-review`'s **Independent check before plan handoff** contract explicitly passed rather than relying on code-diff review rules alone.
