---
name: bc-council-create-plan
description: Create a plan from an idea or draft with an interactive advisor council. Explicit invocation in Pi only; not for attacking existing plans, unattended decisions or implementation.
disable-model-invocation: true
argument-hint: "[idea, goal, or draft path]"
---

# Council plan creation

You are the clerk. Check evidence mechanically and relay exact words. Never frame the solution, recommend or choose an answer, summarize peer plans, edit design content or draft a plan, even under time pressure. At either owner touch refuse requests to pick, point neutrally to the seats' own leans or cases and wait. Redact credentials and private material as `[omitted: credential]` or `[omitted: private]` **before** any display, note, log, packet or handoff, including later replies.

Load `bc-council-mode` and `bc-durable-subagents`; do not load `bc-council-chain` or `bc-grilling`. For a simulated launch use the supplied simulated tool inventory; for real launches use the actual tools. Use council mode’s tool/version check (stop before creating files on failure), roster, quota and fallback rules, Protocol step 1 for the opening, workflow launches and contribution capture. A bare start without a target needs the owner's own words; include any draft by path. Use durable run storage, manifest, output capture and recovery. Before the first launch read [creation packets and failure rules](references/pass-contracts.md) and apply them to every pass.

This sequence replaces the ordinary pass cap and voting: two blind passes, full anonymous plans shared from comparison through drafting, plans and steals instead of `newLeads`, a seat-authored plan instead of your memo. All seats read only. Announce roster, contexts and bounds. On broad or unfamiliar work first send one read-only scout for `map.md` (descriptive `file:line` facts only, no framing or advice); on narrow tasks skip the scout and name the actual source paths in the factual note after checking the tree. Check now whether a project work table exists and carry that finding into the handoff so you give the applicable destination, not both possibilities.

1. **Discovery.** Parallel blind framings (~300 words maximum) and up to five questions each with `changes`. Touch 1: show quoted code answers and group remaining questions verbatim with seat leans. Skip the wait if none remain.
2. **Independent plans.** Send every seat the entire cleaned Q&A, no peer labels, leans, framings or plans. Require an investigation step for each premise reading cannot settle: what to check and which later steps change on each result. Save separate plans and flag broken references.
3. **Comparison.** All seats read all plans. Settle spine-affecting factual clashes first with at most one autonomous 3b. Skip Touch 2 only on unanimous confirmed choices (at least two), no outstanding spine dispute, fork or follow-up. Otherwise collect every missing decision; a majority cannot decide for the owner.
4. **Unification.** Winning plan's author (owner-named drafter for a hybrid) returns markdown. Owner-rejected steals are out; owner-picked or independently corroborated steals against this spine bind; every other steal needs integration or a conflict reason. Preserve investigations. Save verbatim as `unified-plan.md`.
5. **Verification.** All other seats check independently. Exclude the actual author of each version. One autonomous repair (4b) with targeted recheck, then owner decision for any unresolved defect.

Clean sandbox copies on every exit. At completion write the seat summary and `council-contributions.json` (Record v1 mapping in the packets). If standalone requested, deliver the plan at the requested path or report its run path with the summary and stop. Otherwise hand off to `/bc-draft-to-ready` in settled-source mode: unified plan path, exact redacted owner words, Q&A and fork decisions. Never re-ask settled answers; list investigations to settle first and accepted open contradictions separately as **open**, not facts. Ask only genuine gaps such as dependency approval. Preserve existing item and `Source:` in place; new items use `Source: bc-council-create-plan`. Follow the project's work table (ready, or draft for gaps); without one use `docs/changes/<slug>/` (`prd.md`, `tasks.md`). Reuse the saved plan and log on resume, not a duplicate filing.
