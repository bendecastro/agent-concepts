---
name: bc-plan-slicing
description: Break a plan, spec, or PRD into independently-grabbable vertical tracer-bullet slices — dependency-ordered and finalized by the agent without waiting for human approval. Use when splitting resolved work into agent-ready tickets.
---

# Slicing into tickets

Break a plan into independently-grabbable units using **vertical slices (tracer bullets)**. This is the reusable **slicing discipline** — it does NOT publish anywhere and does NOT touch any parent ticket. The caller publishes the final slices: `/bc-to-tickets` creates GitHub issues; `/bc-draft-to-ready` publishes them as part of the planning run.

## Process

### 1. Gather context
Work from whatever is already in the conversation. If the caller passes a ticket reference (number, URL, or path), fetch it (`gh issue view <n> --comments`) and read the full body and comments.

### 2. Explore the codebase (optional)
If you haven't already, explore the code. Slice titles and descriptions should use terms from the project glossary (“Where things go” → glossary) and respect ADRs in the area you're touching. Look for **prefactoring** opportunities: "Make the change easy, then make the easy change."

### 3. Draft vertical slices
For a **split assessment** of a draft blocked by shelved work, return only a proposed partition to the caller: what is useful and testable without that prerequisite, how to verify it, and what still needs which blockers. Return “no split” if nothing qualifies. Stop there; the normal breakdown comes when the caller supplies the resulting plan. Why: a prefactor or placeholder alone does not deliver independent value.

Break the plan into tracer-bullet slices. Each slice is a thin vertical slice that cuts through **all** integration layers end-to-end — NOT a horizontal slice of one layer.

<vertical-slice-rules>
- Each slice delivers a narrow but COMPLETE path through every layer (schema, API, UI, tests).
- A completed slice is demoable or verifiable on its own.
- An ordinary slice fits one fresh agent context window; split it before it needs a handoff.
- Size for the executor's whole ticket lifecycle, not implementation alone: consider audit + build + independent review + likely rework and explain fit in qualitative scope/risk terms. When risk or interaction breadth makes an end-to-end slice implausible to verify and rework safely, split at independently verifiable behavior boundaries; never hand back work you judge unsafe to verify and rework as one slice as agent-ready. This is a sizing judgment, not a numeric drain-readiness gate: child-token totals and former token thresholds do not determine whether work is drain-ready. Do not invent per-slice token estimates; classify fit qualitatively from scope, compatibility surface, external semantics, migration risk, and likely rework.
- Put prefactoring in its own first slice when several slices need it or it has meaningful verification of its own. Otherwise fold it into the slice that uses it so a small enabling edit does not need a separate handoff.
- A step that installs or deploys the item's own change is either driver-run after landing and before the final gate, with its rollback, or left out: a separate item that starts after the install checks it and installs nothing. If the project releases only versions that passed the final gate, as for a live service, use the separate item. Never put it between the final gate and closeout, and never let a builder install from its worktree. Why: in one planning run, review blocked three items twice each because the install and gate or closeout waited on each other, or the install would have linked to a worktree later removed.
</vertical-slice-rules>

### 4. Check the breakdown yourself, then finalize
Do not stop to ask the user to approve the slices; the owner trusts the agent's slicing, so no human gate sits here. Review the draft yourself before finalizing: Is the granularity right (too coarse / too fine)? Are the dependency relationships correct? Should any slices merge or split? Revise until the answers hold, then finalize and continue.

Show the final breakdown in your reply so the user can see what was decided — for each slice: **Title**, **Blocked by** (which slices must finish first), **User stories covered**, and **Lifecycle fit** (a brief qualitative scope/risk reason; never an invented token estimate). This is a report, not a question: do not wait for an answer.

Exception: when the user asked in this request to review the slices before they are finalized, present them as a numbered **draft** and wait for approval.

### 5. Hand back the final slices
**Wide-refactor exception.** When one mechanical change has a codebase-wide blast radius and no vertical slice can stay green, use expand–contract instead: first add the new form beside the old; then migrate callers in green batches sized by blast radius; finally remove the old form only after every batch lands. Each migration batch is blocked by the expand step, and the contract step is blocked by all batches. Do not disguise a wide refactor as a fake vertical slice.

Return the final breakdown in **dependency order** (blockers first), each slice in the template below, so the caller can publish them and fill real "Blocked by" references. Load `bc-safe-runs` and use its `schedule.md` to return one `## Schedule` for the whole breakdown, outside the individual tickets. Do not publish; do not create, close, or modify any parent ticket.

For work items, record facts that affect execution in the item's Notes: call out when an item changes the very tool that builds or gates it, when items share a file, or when a step is slow. Use `Blocked by:` only for real ordering needs. Pass an external prerequisite to the planner with its exact project key and full item name even if unavailable; flag missing identity evidence rather than inventing it. Keep step ordering local. The driver decides the number of drain runs: do not prescribe it or ask the owner for it.

<ticket-template>
## Parent
A reference to the parent ticket (e.g. `#42`), if the source was an existing ticket — otherwise omit.

## What to build
A concise description of this vertical slice — the end-to-end behavior, not layer-by-layer implementation. Avoid file paths or code snippets (they go stale). Exception: a prototype snippet that encodes a decision more precisely than prose can (state machine, reducer, schema, type shape); inline just that part and note it came from a prototype.

## Acceptance criteria
- [ ] Criterion 1
- [ ] Criterion 2

## Blocked by
- `#NN` (the blocking ticket/slice), or "None — can start immediately".
</ticket-template>

For glossary discovery in legacy projects, follow `bc-domain-modeling`’s legacy glossary rule.
