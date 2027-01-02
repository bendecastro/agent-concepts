---
name: bc-council-mode
description: "Run a bounded supervisor-mediated advisor council. Use when the user asks for council mode, asks to convene advisors, debate a decision, cross-examine recommendations, or run /council. Pi only: needs the pi-subagents `subagent` tool."
---

# Council Mode

Council mode is parent-supervised advice for a material decision with real tradeoffs. It is not free-form agent chat, implementation work, a transcript dump, mutation authority, or a council UI.

The parent selects the roster, relays only curated claims, decides validity, and writes the memo. Advisors stay read-only and do not see peer transcripts by default.

Before launch, read [references/pass-contracts.md](references/pass-contracts.md).

Load `bc-durable-subagents` before the first launch. Else: before any launch, create a run folder that survives a reboot, write `manifest.md` there (key → artifact path → advisor → model + thinking → task) and state its path in chat; quote run-wide owner instructions in `## Owner instructions` (`none given` if empty), copy to packets, keep one open pointer to reread before waiting; never delegate data destruction, out-of-policy publishing or breaking quoted restrictions.

## Roster

If `~/.config/agent-concepts/overlays/bc-council-mode.md` exists, read it for this machine's tool names.

If the `subagent` tool is missing, stop and tell the user to install `pi-subagents` and restart Pi. Also stop when the `subagent` tool declares an `action` field, which means a version before 0.91.0: tell the user to update `pi-subagents` (`pi update --extensions`) and restart Pi. Otherwise run `subagent_agents({ search: "council-" })`, then choose 2-3 executable advisor names that start with `council-` (search also matches descriptions, and an unsearched list stops at 30 agents). The prefix is convention only. Where the machine has a quota check, skip an advisor whose provider shows no quota left, and name it and its reset time in the memo. Never use more than four advisors. If the user has no `council-*` profiles, point them to [examples/agents/](examples/agents/README.md): ready profiles with distinct stances and a placeholder model.

If fewer than two council profiles are available, fill with `oracle`, then `reviewer`. Launch every new advisor, scout and tie decider with `context: "fresh"`. Why: with no `context`, `oracle` copies this chat, including what you cut from the brief. Its role text expects that copy, so start its task with: `You have no copy of the parent's chat. This brief is your whole context; treat decisions it does not state as unknown.` Put any fact that exists only in this chat's tool output into the brief as evidence, redacted. Note fallbacks and known context modes in the memo. If fewer than two advisors remain, consult one `oracle` alone, launched fresh with the same opening line, and label it degraded mode.

`council-*` profiles live in user or project agent directories, not this package. A profile defines model, tools, context, output defaults, and persistent stance. Keep advisors read-only, disable inherited skills unless needed, and put stance in the profile body instead of inventing per-run role labels.

External-job/package advisors may join only when their provider is registered. Treat them as ordinary advisor names in `runs.all`, but honor their runner limits: they may lack repo tools, structured output, or resumability. On Pi a command-line advisor's reply over 64 KB also reaches you without its beginning: take the whole one from `external-<step>.stdout.log` in that run's async directory, not from a relaunch. Include evidence they cannot read, request JSON text instead of `outputSchema`, and use a fresh-context fallback when they cannot resume for cross-exam.

**Delivery.** Give an advisor run-folder paths if it can read them. If its sandbox reads only the repository and `.git` there is a directory, copy what this pass needs to `.git/council-<run-dir name>/` and give those paths. Otherwise (`.git` is a file, as in a linked worktree or submodule, or is missing, or the advisor has no file tools), put the full text in its task. Never follow a `.git` file or copy into tracked folders. Delete a copy you made once no advisor is still running, before you finish or stop. If you made none, delete nothing.

## Passes

Pass 1 is independent reports. Pass 2 is one cross-exam. Run Pass 3 only when `--max-passes 3` was requested and a material dispute can still be settled by evidence. Never run an unbounded loop.

## Protocol

1. Settle the brief opening in chat **before** creating the run folder, writing `manifest.md` or launching a scout or Pass 1. First replace credentials and anything marked private with neutral gaps (`[omitted: credential]`, `[omitted: private]`) everywhere, even in your own notes, the preview, manifest and task texts, and in every later owner instruction before you record it. Never name the person or subject in a gap.

   - **The owner's words:** quote every on-topic owner message in this session verbatim, oldest first, including any request alongside the invocation. Strip only the leading slash command; exclude assistant replies, unrelated topics and harness instructions.
   - **Driver note:** only factual pointers needed to resolve references (paths, symbols, logs or verified lookups). No recommendations or extra framing.

   Choose the start by what the owner has supplied:

   - **Missing question or target:** if neither the invocation nor earlier owner turns supply one the job needs, ask in one short line for the request in the owner's own words and any relevant draft or path. Stop without brainstorming. Their reply is a fresh request: quote it verbatim and proceed immediately without a preview. The bare start and your question are not earlier on-topic turns.
   - **Fresh request:** with no earlier on-topic turns, proceed immediately without a preview. This includes a bare chain with a default scope; the command alone leaves no words to quote.
   - **Earlier on-topic turns:** show the exact opening once, both labelled parts included, and **stop for `go` or edits**. Its **Driver note** says what each reference in the owner's words points to (such as “the package we talked about”), or `none`, so the owner can correct a wrong one. Leave references to your own earlier suggestions out of the note; only flag them, as follows. Flag each exact phrase pointing to an earlier suggestion of yours (such as “option 2”) as yours outside the quotes. Ask whether to keep neutral definitions as scope, drop the reference for fresh approaches, or use the owner's restatement. Why: silently filling in a suggestion anchors advisors before they form their own views.

   On approval apply edits without another pause. Keep the approved words verbatim, including added constraints; put requested neutral definitions in **Driver note**. Remove dropped references entirely, even from manifest, tasks and notes. Use the approved text, not the editing exchange, for run instructions.

   Now create the run folder and manifest. Write the brief there: the settled opening, then the question, scope, non-goals, evidence targets, roster, known advisor context modes, and pass cap. Keep your own view of the answer out of the whole Pass 1 brief and task: do not mention one you gave earlier in the chat, even as a claim to test. Why: each advisor reads the owner's intent for itself, and a driver's opinion, even labelled "challenge it", is read before the advisor forms its own.
2. Tell the user the roster, context modes, and pass cap.
3. Launch one async workflow script for Pass 1 with the script inside the call: `subagent_workflow({ script: "<js using runs.all>" })`, which runs in the background by default. Do not call it without `script`, which needs a separate ```` ```js workflow ```` block in the same reply; when that block goes missing the launch fails with no advisors run. Use stable keys, `phase: "Council pass 1"`, concise labels, and a distinct report path in the run folder per advisor. Apply Pi output capture from `bc-durable-subagents` to the effective tools on each launch or resume. If that guidance is unavailable, disable automatic binding with `output: false` and save each full advisor result yourself. Set `context: "fresh"` on every new launch, not on a `resume` entry.
4. Return one aggregate Pass 1 receipt. In direct and chained councils, use the [capture-time attempt rule](references/pass-contracts.md#pass-1-aggregate-receipt) for every pass and fallback, even when the chain uses its own report format. On completion, tell the user completion count, agreement count, dispute count, and whether Pass 2 is needed.
5. Synthesize the claim matrix in the parent: agreements, disputed claims, missing proof, owner decisions, and usually up to five material relay claims per advisor to bound their reading. Relay more only if you can name what the extra claims could change; keep the packet concise. Mark a claim an advisor neither proposed nor received as unexamined by that advisor, not disputed.
6. For Pass 2, tell the user which claims are relayed and why they matter. Resume each advisor with the [Pass 2 challenge packet](references/pass-contracts.md#pass-2-challenge) for its runner and council type. In the `runs.all` script each resume entry has `{ key: "cross-<advisor>", resume: "<Pass 1 runId>", task: "<challenge packet>", output: capture }`, plus `outputSchema: pass2OutputSchema` for native Pi. `capture` is the distinct bound path or `false` from step 3. Use `resume` (not `id`); do not add `agent` or `gate`. Record each new run id; if Pass 3 is authorized, resume the latest usable ids with new keys and the same packet rules.
7. Stop at convergence, pass cap, failed fallback, or user interruption. The parent writes the final memo.

If an advisor is not resumable, run the same profile fresh with its Pass 1 report and challenge packet. Label it a fresh-context fallback, not true cross-exam. Preserve the failed resume as a separate attempt before a fallback; a new attempt is not a new seat.

Do not set `clarify`, `worktree`, `gate`, tool budgets, or tight usage budgets on advisors. Bound work through the roster, pass cap, and report length.

## Memo

Converged means no disputed claim remains that both affects the recommendation and can plausibly be settled by advisor evidence. Put unresolved disputes in owner decisions. Do not add a round for polish or symmetry.

The memo states:

- question and scope
- recommendation and rationale
- accepted and rejected feedback with reasons
- owner decisions
- evidence and run ids
- confidence and what would change the decision
- roster, passes, fallbacks, and known advisor context modes

For direct councils, deduplicate supported `newLeads` against the claim matrix by claim and direction, not title. Keep existing dispositions and no formal tier. Apply the [lead attribution and seat record rules](contributions.md) in both council types.

Identify advisors by profile name. Escalate to a writer only after the memo and only when the user requests it.
