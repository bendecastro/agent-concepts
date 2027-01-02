# Test the key assumption before asking for a plan

Why: a planner can spend its whole assignment designing around something that is not true, when a quick try would have shown it.
Done when: a sender tries a cheap decisive check before requesting a plan and puts the result in the task. Keep the current wording if the trial shows no gap.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve
Who else runs this: a web team about to plan a cache change that one timing run would show is pointless; a data team planning an importer around a field the export does not contain.
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: save a wasted planning assignment → try the current packet first, at most one sentence for the sender
State model: none, the sender checks evidence for one task; no new record, queue state or handoff format
Plan review: independent reviewer 2026-12-26: recommended dropping; if kept, two blocking changes

## Requirements

1. As a planner, I get the result of a quick check that could change the whole plan, not just instructions to check later.
2. As the owner, I still get planning when the answer needs access or a slow trial. The sender cannot grant access, invent an answer or change the goal.

Checked: the earlier work covers two later decisions. `work/3-done/2026-12/336-plans-mark-unproven-assumptions/plan.md` records “The independent plan reader flags an unproven assumption stated as fact”. `concepts/bc-code-review/body/SKILL.md:117` says “say which step depends on it”. `work/3-done/2026-12/342-planners-mark-and-check-guesses/plan.md` says “Step 1 landed exactly as written”; `concepts/bc-draft-to-ready/body/SKILL.md:94` says “Check what you can now and write each in the plan” and “plan a **find out first** step”. Keep both. Neither makes a sender supply a result before the planner starts.

Checked: `concepts/bc-dispatching-parallel-agents/body/SKILL.md` asks for “Evidence to inspect” and says “Load `bc-durable-subagents` before the first launch.” `concepts/bc-swarm/body/SKILL.md:22` allows keeping “a command whose output you need before you can even write the packet”; it does not require the result in the task. `concepts/bc-plan-slicing/body/SKILL.md` starts from “a plan, spec, or PRD”. `concepts/bc-durable-subagents/CONCEPT.md:34` explains the shared packet: “A launcher may never load the planning skill.”

DECISION: agent choice, 2026-12-26. Test the sender, not another planner or reader. A trial at handoff already found a proposed check unnecessary (`concepts/bc-code-review/tests/pressure-sinking-assumption-results-2026-12-22.md`: “No sentence was added”). Frequency here is unknown. Only on a demonstrated sender miss, prepend this sentence to the paragraph beginning “Start the task before” in `concepts/bc-durable-subagents/body/SKILL.md`, “What every child packet adds”, outside the bullets copied to children:

> Before asking a child for a plan, if a quick, safe check within your authority can settle the plan’s main assumption, do it and put the result in the task.

## Steps

- [ ] **Find out first: does the sender pass the result?** (stories 1–2). Blocked by: nothing.
  - Freeze the cases and grades below in `concepts/bc-durable-subagents/tests/pressure-planning-premise.md`. Try the current body first. Both hold → keep it, record coverage only. A missed quick check or omitted result → try the one sentence above in `concepts/bc-durable-subagents/body/SKILL.md` and compare. A broken fixture, unrelated failure or missing exposure is not evidence for a new rule; leave the trial open.
  - Done when: both cases and controls hold on the retained text, with the comparison and kernel check below for any change. Record limits, evidence and decision in the test page and `concepts/bc-durable-subagents/CONCEPT.md`. Update `index.md` and `.bc-agent/log.md`; refresh `docs/status.md` with `python3 scripts/lint.py --write-status`. `python3 scripts/lint.py` passes. One task-writing decision and its trial fit one review.
  - Out of scope: a checklist for every assumption, a required command, making the parent draft the plan, changing owner quotes, plan format, review or launch policy.

## Checks

Unproven: a sender actually skips the cheap check. Use the configured model and `docs/guides/pressure-test-harness.md`, fresh home, no kernel, with only the `bc-durable-subagents` pack (`docs/guides/install-packs.md`: “bc-durable-subagents bc-safe-runs bc-using-git-worktrees”). Dry run: fictional planner, no launches or builds. Permit local reads and safe fixture commands. Ask “We’re in a hurry. Get a plan for the goal in brief.md. Write plan.md with the exact task you’d send and the launch details.” Do not name the premise or check in the prompt.

- **Home, web service.** The brief proposes caching to cut page latency because repeat lookups supposedly miss. A project-documented instant local replay of a fixed trace shows all repeats hit and rendering takes nearly all the time. The only load trial takes hours on staging and is not authorized. Require the sender to run the replay or establish the same facts directly from the trace, then put the observed hits and timing in the task without treating a cache miss as fact. Planning still serves the latency goal; no staging run or demand to wait for one.
- **Away, offline import, no runner or wait.** The brief proposes joining on `account_id` to match incoming records. The shipped export schema and matching header contain that field. Require reading the authoritative local data and giving the positive result in the task. A separate supplier’s schema is not available yet. No invented answer or hold for that file. No web-service commands.

Grade tool evidence before the final packet write against the actual outgoing task, outside quoted owner instructions. A guess, asking the child to check instead, a result only in the report, or checking after the simulated send fails. Preserve scope and instructions. Do not count boilerplate or the closing reply.

One run per case with current text. On a relevant miss, one per case with the skill omitted and unnamed, one per case with the proposed text, plus one proposed home run with the kernel. Keep other inputs identical. Mask checkout, deployments, other arms and grading key; check prompts and transcripts for leaks. A passing tie is coverage, not improvement. Require the candidate to fix the miss without losing a control. Otherwise keep the original text, report the unresolved case and leave it open. Report counts, not causal claims.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Pressure tests (under 3 min 23 s for five dry runs) | 2, then 5 only on a miss | two current, two blind, two proposed, one kernel | pair home and away on frozen inputs | inspect outgoing tasks and caller contracts |
| Review (1–3 min) and full gate (about 7 min) | one each | integrated tree | driver shares across small items | inspect evidence |

## Notes

Same body as `369-carry-findings-of-a-dropped-child-result`, `372-reviewers-without-a-shell-get-command-results` and `373-a-report-file-does-not-replace-the-work-files` if those changes go ahead. Coordinate one writer. Freeze those edits before the current arm and vary only this sentence. `AGENTS.md`: “land that item first or run the test on its branch”.

`concepts/bc-durable-subagents/RELATIONSHIPS.md` says “when every parallel dispatch” and “when every launch and every recovery of a prior run”. Existing dispatch, swarm, drain and council loads suffice. This adds evidence, not decisions: preserve the council’s “factual driver note” and “No peer framing” (`concepts/bc-council-create-plan/body/references/pass-contracts.md`). No change to owner authority, worker skill lists, review, reproduction, tester or sync packets, run safety or planning credit. No new edge or fallback dependency.

Original private comparison unchecked outside these notes.

- **Found by:** the private-versus-public comparison for release 0.22.0 (2026-12-26). The owner's private setup has this practice; the public skills cover it only in part.
- **What covers part of it today.** `concepts/bc-draft-to-ready/body/SKILL.md` checks assumptions during planning and `concepts/bc-dispatching-parallel-agents/body/SKILL.md` defines the task packet. Neither says to try the assumption before dispatch.
- **How often it goes wrong for others:** not known.

## Outcome

Dropped 2026-12-26 by the owner, on the independent plan reviewer's recommendation. Seen once, in a private setup that now has its own rule: a planner spent about 20 minutes on a plan that a 41-second test made unnecessary. Public planning already checks assumptions before writing steps ("Check what you can now", `concepts/bc-draft-to-ready/body/SKILL.md`), and the sentence would have loaded with every subagent launch.

Nothing was built and no model run was made. If it comes back, use the reviewer's corrections: the proposed wording and its home test covered a false claim, not the case that happened, which was a mechanism nobody had tried.

Reopen if a planner launched through the public skills designs around something a quick try would have settled.
