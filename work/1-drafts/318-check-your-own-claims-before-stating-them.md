# Check your own claims before stating them

Why: The agent kernel's Verification section covers completion claims and other agents' claims, but not the agent's own factual claims (counts, times, causes, what a change would have prevented) or the habit of handing a reviewer or the owner a question the agent could check itself in a minute. In one session on 2026-12-21 that gap cost several review rounds and owner decisions built on wrong claims; the owner asked for the fix to be lasting and for every vendor's agent.
Done when: the kernel (or the concept that planning finds to be the right home) carries the rule for every harness, a pressure test shows a weaker model checks or labels a claim where it now asserts it, and the drain's closeout no longer pushes a tree that no check ran on.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner instruction 2026-12-21 ("this has to be a lasting modus operandi"), in the session that ran the self-improve report 2026-12-21-agent-concepts-triage-drain-session (owner's report folder)

## Steps

- [ ] Plan this item.

## Evidence for a later keep, merge or drop decision (2026-12-21)

**The owner's words:** "i don't understand how you are so icompetent. to me it feels like it stems from lazyness", then "this has to be a lasting modus operandi, i will soon close this session but the behaviour cannot persist".

**Incidents, all in one session, each checkable at the time in about a minute:**
- A reflection proposal claimed three of four items "built a change that showed no effect" and that a baseline-first step would fix it. The three results files were in the repository, landed by the same session. A planner and a reviewer then found the rule would not have stopped any of the three (item 315, dropped; see `work/4-dropped/2026-12/315-baseline-arm-first-in-pressure-plans/`).
- A skill edit was committed while the agent already suspected it conflicted with `bc-file-findings`; it asked a reviewer to check about twenty lines it could have read first. The edit was reverted (see `work/1-drafts/317-filing-ends-at-drafts-with-evidence.md`).
- Numbers written from memory were wrong: a builder's start time (off by about half an hour), "four of six reviews" (it was four of eight), and several clock estimates about an hour ahead.
- An inbox question to the owner repeated a builder's reading of a one-run difference as an effect, before the reviewer corrected it.
- A closeout commit was pushed after lint in the agent's own checkout, where an empty folder still existed; a clean checkout failed lint (`work/2-active/` had no `.gitkeep`). The batch gate had run on the commit before closeout, so no check had seen the pushed tree.
- A child ran for hours while the same check time was repeated and its evidence folder was never looked at (also item 316).

**Where it did not happen:** claims that came from subagents were checked against artifacts throughout (landed-copy proofs, review packets), as the kernel already requires.

**What exists today:**
- `concepts/agent-kernel/body/AGENT-KERNEL.md` § Verification: "Evidence before claims. A completion claim you have not verified this turn is a guess presented as fact." and "Treat subagent, tool, and handed-off agent output the same way: confirm against artifacts, not self-report." Neither names the agent's own counts, times, causes or counterfactuals, nor doing a cheap check before delegating the question.
- An interim line was added the same day to the owner's private preferences file, which every harness loads for this owner. It covers the owner's machines only; strangers get nothing until the kernel changes.
- `bc-ready-to-done` closeout: the batch `Gate:` line names a commit that precedes the closeout commit, and the push follows the closeout.

**What a fix would and would not prevent:** a "read the source in the same turn or label it unchecked" rule addresses the first four incidents. It does not address the push (a procedure gap: closeout can change what lint sees, for example by emptying a stage folder) or the stalled child (item 316).

**Open points for planning:** the home (one clause extending the kernel's Verification opener, against a new bullet; the kernel is always loaded, so weight matters); whether "run a one-minute check yourself before asking a reviewer or the owner" belongs in the kernel or in `bc-code-review`'s requester rules; for the push, whether closeout runs lint in a clean checkout of the closeout commit, or the gate moves after closeout records; how to pressure-test a rule about unprompted honesty (a fixture where the cheap source contradicts the tempting claim).

**Rough cost:** one or two kernel sentences with a paired pressure test and an away fixture; one closeout step in `bc-ready-to-done` with its own test or reading check.

**Overlaps:** 316-check-a-child-at-its-missed-estimate (the stalled child); 317-filing-ends-at-drafts-with-evidence (same session, different rule).

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
