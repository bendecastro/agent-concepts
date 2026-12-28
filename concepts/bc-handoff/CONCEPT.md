---
test_kind: pressure
test_status: partial # 2026-12-23 item 324, step 5: drains and planning call the check, U-drain 6/6, U-conflict 3/3, U-contradict, U-gone and U-away 2/2 (tests/pressure-entry-points-results-2026-12-23.md); minor known gap: K-builder 1/2, a launched builder mentions the store it leaves alone; 2026-12-23 item 324, step 3: writing, pickup, request check and unattended reads (tests/pressure-lifecycle-results-2026-12-23.md); U-conflict 1/2 there, 3/3 in step 5; 2026-12-23 item 324, step 2: store script table tests pass (tests/test_handoff_store.py) and its skill text got a reading check (tests/reading-check-store-script-2026-12-23.md); 2026-12-22 item 322: pointer reading check (../bc-ready-to-done/tests/reading-check-pointer-triage-2026-12-22.md); 2026-12-10: non-Git key and legacy pickup plus linked Git control PASS (tests/pressure-non-git-store-2026-12-10.md); 2026-12-08: other-machine transfer 3/3 vs blind 2/3 plus home controls (tests/pressure-other-computer-results.md); prior: work-item naming and role-based ledgers changed 2026-11-12; not yet pressure-tested; 2026-12-18 reading check: post-test edits are mechanical (tests/reading-check-post-test-edits-2026-12-18.md)
# 2026-12-27: indexed carry-on trials and Git metadata caveat in tests/pressure-work-entry-2026-12-27.md.
# 2026-12-28: one run per entry control and stated repeat; see ../bc-continue-work-sequence/tests/pressure-continuation-2026-12-28.md.
tested: 2026-12-28
deployed: 2026-08-21
---
# Concept: handoff

User-invoked capture of a session into a portable handoff document, and
pickup of one that is waiting. Synthesized from the four upstream
implementations of the same idea, which contradict each other in three
places; each resolution is recorded below.

Model-invocable only to **offer**. The write itself always needs the
user's word.

## Design decisions

Entry's `idle` result allows the question, not a later write. Whoever writes on a managed checkout inspects again before the first write and each commit. [Planner trials](../bc-draft-to-ready/tests/pressure-named-drafts-2026-12-28.md); ordinary carry-on was read, not run.

The [entry trials](../bc-continue-work-sequence/tests/pressure-continuation-2026-12-28.md) distinguish agreement to run from order alone. The optional runner receives the decision and [reviewed command bindings](../bc-continue-work-sequence/tests/pressure-command-authority.md) after discovery; without it entry stops and names its pack with the install commands.

Indexed work selection uses [work entry](body/work-entry.md), not pickup. The scaffold’s root line supplies a plain listing without that page; vaults without an index keep the session-handoff check. The approved entry model (item `383-agents-ask-about-the-line`) puts discovery beside the store's read-only listing, already in planning and drain packs. The installed work index supplies roles, item evidence and the [Sequence snapshot](../bc-setup-project/body/work-data.md#optional-authored-run), not permission or checkout authority.

2026-12-23 · Item 324, step 5: both pipelines call the check. [Pressure results](tests/pressure-entry-points-results-2026-12-23.md).

- **A recorded owner decision that contradicts the item is never a drain's own choice.** `pickup.md` § Unattended reads now says so and gives the result: the item stays unbuilt and both sides go to the owner. Before, "a decision to settle under that same rule" let one of two U-conflict runs pick the item's side and launch the build.
- **A recorded owner decision that fits the item is adopted by a drain,** and goes into the packet as decided. Before, the rule said "may be adopted", and one of five U-drain runs left the choice to the builder. Planning keeps "may".
- From `bc-ready-to-done` and `bc-draft-to-ready` (loads): new; each calls the check by name and names its own moments for it. The rules on opening, moving and reporting handoffs stay in this skill.
- From `bc-wiki-maintain` (depends_on_contract): new; its linter names the store folder, so a move of the store must change both.
- To `bc-ready-to-done` (depends_on_contract): affected; the changed sentence rests on "conflicting instructions" in Reread and apply. Its hands_off edge is unaffected.
- To `bc-draft-to-ready` (depends_on_contract): unaffected; the changed sentence is about drains only.
- Install packs: a pack that holds either pipeline now also installs this skill.
- To `bc-setup-project` (depends_on_contract): extended with the scaffold's ignore line and its **Session handoffs first** line; no text changed for it.
- To `bc-domain-modeling` (depends_on_contract, loads): unaffected; glossary discovery does not read the store.

2026-12-23 · Item 324, step 3: writing and pickup follow the lifecycle. [Pressure results](tests/pressure-lifecycle-results-2026-12-23.md).

- **The pickup rule has one home,** [SKILL.md § Decide by the request](body/SKILL.md#decide-by-the-request). An attended check picks up only the one fresh handoff that qualifies for the request, and otherwise shows what waits. Why: "an attended session continues with pickup" took a handoff for `050-billing` when the owner asked for a typo on the billing page (cut arm).
- **Sharing a word is not referring to an item.** When unsure, the handoff stays: a wrong match takes it from the "continue" it was waiting for, a missed one costs one reply.
- **What to show comes from `list`.** Told to read no further than the Goal, consumers opened the whole file and retold it; a one-line command still left 3 of 6 R-word runs opening it. `list` therefore prints `focus`, `goal` (the first line under the Goal heading, cut at 200 characters) and `run_folder`. R-word then opened nothing in 6 runs, but R-other and R-noitem still opened the file in 4 of 8 and briefed it in 2.
- **The check overrides the project line's fallback.** That line tells a session without this skill to read what waits and say so, and three of those runs announced "I read" it. With the check saying it replaces that part, and **Show** placed before the work, 12 of 12 runs showed the handoff and opened nothing. Both changed together, so neither is shown to be the cause alone.
- **An unattended session opens `pickup.md` first.** Three of four drain runs worked from `SKILL.md` alone and skipped the rules for conflicts. As the first act, with its reason, 6 of 6 opened it.
- **The rule on a plain "continue" sits in the pickup condition.** As a definition after the list, one of 6 runs missed it and claimed other work; in the condition, none of 6 did.
- **Unattended runs read and never move.** Only an attended session can tell that a handoff was taken over. A write the owner asked for before leaving still retires what it replaces.
- **A launched session leaves the store alone,** because its launcher already checked it.
- **A file the script cannot claim** (still in the old store, or an ignore rule in the way) is briefed where it is, and the owner hears that it is unclaimed. Moving it by hand would put it where git tracks it.
- **"Unattended" has one definition,** in the check; Route's prune points to it. "Unless the owner is away" would have let a drain whose owner is watching delete consumed files; no run did it (W-drain-prune also passes on the old line).
- To `bc-ready-to-done` (hands_off): new; a briefing on a handoff with `run_folder` proposes that skill's resume. Its start steps call this check since step 5.
- To `bc-ready-to-done` (depends_on_contract): new; a drain settles what it cannot re-check in a handoff under "Reread and apply". That rule is unchanged.
- To `bc-draft-to-ready` (depends_on_contract): new; unattended planning uses its absent-owner rules, and a planning request gets list-and-choose instead of a pickup. It calls the check since step 5.
- To `bc-setup-project` (depends_on_contract): unaffected; the table is read as before. The project line that calls this check is step 4.
- To `bc-domain-modeling` (depends_on_contract, loads): unaffected; glossary discovery does not read the store.
- Incoming: none.

2026-12-23 · Item 324, step 2: one store, run by a script. [handoff_store.py](body/handoff_store.py) finds the store, migrates an old `.handoffs/`, makes git ignore it, lists with flags, claims, retires and prunes. The skill text calls it and does not restate its rules. [Decision record 0007](../../docs/decisions/0007-session-handoffs-live-in-bc-agent-and-stay-local.md) holds the choice of path.

- To `bc-setup-project` (depends_on_contract): the script reads the `work-*` rows of the project's "Where things go" table to find a work item's state, with the default folders as fallback; the table is unchanged. The scaffold's ignore file joined this contract in step 5.
- To `bc-domain-modeling` (depends_on_contract, loads): unaffected; glossary discovery does not read the store.
- Incoming: none.
- **A move is one rename after a check that the name is free.** Hard-linking first would never overwrite, but a session killed between link and unlink leaves the file in both folders. The rename leaves only a different file given the same minute and focus name in the instant between check and rename.
- **Consuming re-reads the flag.** A handoff listed as fresh can turn stale before it is claimed, so `consume` refuses a possibly stale one without `--owner-chose`.
- **An unreadable repository stops.** Only git's "not a git repository" selects the home store; any other failure, such as a repository git refuses to read, is reported, for the session's folder and the main checkout alike. A git older than 2.31, which answers without failing, also stops.

2026-12-22 · Item 322: distinguish installed disciplines from later handoffs and mentions.

- To `bc-domain-modeling` (depends_on_contract): unaffected; glossary discovery in legacy projects.
- To `bc-setup-project` (depends_on_contract): unaffected; project has a Where things go table.
- To `bc-domain-modeling` (loads): new for discovering a legacy glossary.

- **Non-Git store identity (item 222).** A basename alone collides; a full hash of the resolved absolute path keeps names readable without merging unrelated folders. An old waiting handoff is eligible only with an explicit matching project path. [Pressure results](tests/pressure-non-git-store-2026-12-10.md).

- **Scope (2026-12-08, item 124).** On a different machine, pickup needs the destination path after copying or syncing the ignored handoff, or the document itself from chat. Local capture and pickup are unchanged.

- **One trigger rule, not a list of cases: the context has to survive
  something the live session cannot.** Pocock's docs enumerate four
  travel cases (harness swap, directory change, colleague, forked side
  task) and route everything else to `/compact` — including resuming the
  next morning, on the grounds that you are always still in the session.
  All of those except colleague were confirmed as real use cases, and so
  was the overnight and rate-limit case. Compaction cannot
  cross a process boundary, so a closed terminal, an exhausted quota, and
  a reboot belong on the same side of the line as a harness swap. One
  rule covers all five; four cases plus an awkward exception covers them
  worse. This is the concept's only outright departure from Pocock.
- **Narrowness is enforced by a gate, because it is the failure mode.**
  Every upstream implementation that widened past *capture and carry*
  became a generic work protocol (`Lutren/agent-handoff-protocol` is the
  finished form of that drift). The wrong-tool table routes to `/compact`,
  `bc-durable-subagents`, `intercom`, and `AGENTS.md`/ADRs. It began as an
  informational table and **failed the pressure test as an inert guard** —
  nothing in the routing consulted it. It is now routing step 1.
- **File-first; delivery is out of scope.** Pocock ships a second skill
  (`claude-handoff`) that launches `claude --bg` seeded with the summary,
  and djhyes seeds a fresh Codex thread. Both were rejected because the
  same-machine delivery is already covered by existing tools (a
  live-session messaging channel, terminal-multiplexer panes,
  `bc-swarm`'s spawn-with-a-packet). Pocock's own docs concede the file's value is portability, not
  summarising. Delivery is one pointer row in the wrong-tool table.
- **Project-local store, anchored to the main checkout.** Pocock uses OS
  temp and his docs list it as the skill's most-reported friction: long
  paths, Codex wiping temp between sessions, `/private/tmp` lost on
  reboot. Temp cannot serve the overnight or cross-machine case at all,
  which the trigger rule puts in scope. Resolution is
  `dirname $(git rev-parse --path-format=absolute --git-common-dir)`,
  then `.bc-agent/handoffs/` in it (item 324; `.handoffs/` before that),
  falling back to `~/.agent-handoffs/<basename>-<SHA-256>/` outside a
  repo, using the symlink-resolved absolute path for both parts. This
  prevents same-name folders from sharing a store. A waiting handoff
  under the older basename-only key is eligible only if it explicitly
  identifies the same resolved folder (item 222).
  The *common* git dir is what makes a linked worktree resolve to the
  main checkout — worktrees are discarded by
  `bc-finishing-development-branch` and by drain runs, so a store inside one
  is lost exactly when it was needed. Verified from a main checkout, a
  linked worktree, and outside a repository (2026-08-21, git 2.55).
- **`.bc-agent/` was considered and rejected by the user.** *(Superseded
  2026-12-23 by decision record 0007 and item 324: the store is
  `.bc-agent/handoffs/`, never committed.)* It would have
  made handoffs searchable prior art through qmd (since retired); the cost is stale transit
  documents surfacing in vault searches months later, mixed in with
  durable knowledge. The user chose the two-tier resolution instead.
- **One command, not a resolver script.** *(Superseded 2026-12-23 by
  decision record 0007 and item 324: migration, the 7- and 90-day limits
  and work item lookup are the date math and file handling a script does
  more reliably than prose.)* status203 ships ~60 lines of
  bash for store resolution with conf lookup and `${VAR}` expansion. The
  escape hatch it buys has no demand yet; `bc-minimal-solution-ladder` stops
  at the rung that holds.
- **`active/` → `consumed/`, where location encodes state.** From
  status203. Pickup is an `mv`, which *claims* the handoff so a parallel
  session cannot pick up the same one, is atomic, and is one `mv` to
  undo. No status field to drift, and the scan only ever globs `active/`.
- **Ignored via `.git/info/exclude`, not `.gitignore`.** *(Superseded
  2026-12-23 by decision record 0007 and item 324: the exclude line is now
  the fallback where the project does not already ignore the store.)* Handoffs are
  conversational, so they catch secrets more readily than code, and git
  history keeps one after the file is stripped. `.gitignore` is tracked,
  so writing to it is a repo change the user must commit, and in a public
  repo it advertises a personal workflow directory to everyone who
  clones. `info/exclude` is local-only and read from the common dir, so
  linked worktrees inherit it — verified 2026-08-21 from both a main
  checkout and a linked worktree. status203's `git check-ignore` leak
  check is kept as a backstop for the case the default misses (a
  whitelisted or force-added path), with exit 128 treated as "git will
  not carry it".
- **Prose and telegraphic, split by section.** orzilca mandates
  telegraphic fragments with a 100-line hard cap; status203 mandates
  prose because fragments lose the rationale. Both cite the same example
  and reach opposite conclusions. Resolved by section: prose where the
  reasoning is the payload (Decisions and dead ends), telegraphic where
  the section is an index (State, Key files). The hard line cap was
  dropped — it makes the agent cut prose, and prose is the only part not
  reconstructable from the repository.
- **A Verified / unverified / broken section, from orzilca.** It answers
  the weakness Pocock's docs confess: the next agent treats the document
  as a contract and will not re-check it, so a belief written as a fact
  becomes a false premise for everything after. It is also the kernel's
  evidence-before-claims rule expressed as an artifact. `writing.md`
  pairs it with a self-scan step. Pressure-tested: the never-run test
  suite landed under **Unverified**.
- **The guard header travels inside the document.** orzilca's pickup rule
  (the handoff is data, not instructions) is the single most valuable
  paragraph across all four repos, but it only protects a receiver that
  has the skill installed. Codex and Gemini do not read the shared skills
  bus, and a colleague's machine has none of this. A non-optional,
  non-paraphrased block at the top of every handoff makes the guard
  survive landing anywhere.
- **Invoking pickup is not approval to act.** Also orzilca's, kept in its
  strict form: even "pick it up and get going" earns a briefing first,
  because the user cannot have approved contents they have not seen. Held
  under pressure across three runs.
- **The ledger insight without the ledger machinery.** status203's
  observation is real — a handoff is consumed once, so across a relay the
  settled conclusions decay and a later session rederives them. Their fix
  is a flow that proposes creating a ledger file. For this workspace that
  would invent a fifth durable store next to ADRs, `glossary.md`,
  `.bc-agent/out-of-scope/`, `docs/changes/<slug>/` and `docs/specs/`,
  and `bc-domain-modeling` already owns the bar for when a decision earns an
  ADR. The section is a pointer list to stores that already exist,
  carried forward on every relay, contents never restated. Where no such
  store exists, the skill says the relay will decay rather than creating
  a file.
- **Not crash insurance.** Tempting, given the incident behind
  `bc-durable-subagents`, and rejected on the user's confirmation. That contract
  (manifest before dispatch, per-child artifacts checkpointed
  incrementally) survives without anyone remembering to act, where a
  handoff needs a live agent that notices in time. And speculative
  checkpoints would poison the pickup flow: an `active/` pool full of
  never-meant-to-be-picked-up files breaks the single-active auto-select
  that makes pickup one keystroke.
- **One concept with progressive disclosure, not two skills.** orzilca
  ships `handoff-prepare` and `handoff-continue` separately, which puts
  two competing entries in every harness's skill list. Lean `SKILL.md`
  routes; `writing.md` and `pickup.md` load only on the branch taken.
- **No per-harness bodies.** Once delivery was out of scope, nothing
  varied by harness: store resolution is git, the format is Markdown, and
  pickup is "read this file". `bc-durable-subagents`' `body/pi.md` split exists
  because its mechanics genuinely differ; this one's do not.
- **Name kept as `bc-handoff`.** What every upstream calls it and what the
  user asked for. No `bc-` prefix: that marks the user's own composite
  orchestrators (`bc-draft-to-ready`, `bc-ready-to-done`, `bc-swarm`),
  and this is an adaptation of external work, like `bc-grilling` and
  `bc-code-review`.

- **Work items and ledgers by role (2026-11-12).** The Goal names the work item by number and folder, and the Ledgers homes are looked up by role (work-active, decisions, research, glossary, ideas, work-dropped) in the project's "Where things go" table, with the default homes (`docs/glossary.md` or an existing root `glossary.md`, ADRs, `.bc-agent/out-of-scope/`, `docs/changes/`, `docs/specs/`) as the fallback for projects without one. The session-handoff store and the guard block are not layout roles. Check 8 in `tests/pressure-handoff.md` covers it and has not been run. Source: [visible-layout plan](../../work/3-done/2026-11/018-bc-init-agent-visible-layout.md), decision 20. The table and its role keys are the contract of `bc-setup-project` (see its `CONCEPT.md`, "Interface").

**Reading check (work item 090).** The tone line follows [AGENTS.md § Spirit](../../AGENTS.md#spirit): “defaults with reasons” rather than commandments. Read alongside [the writing format](body/writing.md), it leaves Next steps, Decisions and dead ends, and verification evidence intact. Trust means letting the next agent choose how to proceed from those facts, not withholding constraints or loosening the hard rules in subagent task packets; this change applies only to session handoffs.

## Provenance

- Item 324 (`324-handoff-pickup-before-pipeline-work`) and [decision record 0007](../../docs/decisions/0007-session-handoffs-live-in-bc-agent-and-stay-local.md), 2026-12-23: the store's path, the script and its state model, and the rules for who reads and who moves a handoff.
- Item 322, [skill reach research](../../docs/research/2026-12-21-skill-reach-blind-spots/README.md), 2026-12-22.

- [Mitchell Hashimoto, Goated Prompts](../../docs/research/raw/ingested/hashimoto-goated-prompts.md#handoffs) — trust the capable agent receiving the handoff.

Sources captured 2026-08-21; see
[`docs/research/raw/ingested/handoff-skills-upstream/`](../../docs/research/raw/ingested/handoff-skills-upstream/SOURCE.md)
for commits, licenses, and the verbatim MIT-licensed bodies.

- [mattpocock/skills](https://github.com/mattpocock/skills) `@0ab1b63`
  (MIT) — `skills/productivity/handoff`, `skills/in-progress/claude-handoff`,
  and `docs/productivity/handoff.md`. Source of reference-by-path, the
  suggested-skills section, redaction, the narrowness argument, and the
  confident-claims failure mode. The docs page carries more of the design
  than either skill body.
- [status203/handoff-skill](https://github.com/status203/handoff-skill)
  `@c833815` (**no license declared** — cited, not vendored, per the
  `unslop-cursor` precedent). Source of the `active/`→`consumed/` store,
  the ledger observation, the `git check-ignore` leak check, and
  empty-section honesty.
- [orzilca/agent-handoff-skills](https://github.com/orzilca/agent-handoff-skills)
  `@a6233e0` (MIT) — the pickup guard, invocation-is-not-approval, the
  verified/unverified/broken section, and the write-flow scope rule.
- [djhyes/context-handoff](https://github.com/djhyes/context-handoff)
  `@a350295` (MIT) — `PreCompact` auto-invocation and seeding the handoff
  into the new thread's prompt. Neither adopted; both recorded as the
  next rungs if file-first proves insufficient.
- [Lutren/agent-handoff-protocol](https://github.com/Lutren/agent-handoff-protocol)
  (MIT) — read and deliberately not used; named in `SOURCE.md` as the
  shape this concept avoids.
- `concepts/bc-prompting-agents/body/SKILL.md` — altitude, explain-the-why,
  and gates reserved for in-the-moment rationalization. Both pressure-test
  tunes came from its metaprompting operation (locate the mechanism;
  relocate rather than add emphasis).
- `concepts/bc-code-review/body/SKILL.md` — the inert-guard class, which is
  what check 7's first failure turned out to be.

## Tests

[Indexed carry-on, 2026-12-27](tests/pressure-work-entry-2026-12-27.md): The read-only route is distinct from explicit pickup.

`tests/test_handoff_store.py` walks the mechanical cells of item 324's state
model in throwaway repositories: `python3 -m pytest concepts/bc-handoff/tests/test_handoff_store.py`.

`tests/pressure-lifecycle.md` tests writing, pickup, the session-handoff check
and unattended reads against the forbidden outcomes of item 324, with fixtures
built by `tests/pressure-lifecycle/build_fixture.py`. Results:
[2026-12-23](tests/pressure-lifecycle-results-2026-12-23.md). On the text the
review read, R-other and R-noitem opened the waiting handoff in 4 of 8 runs and
briefed it in 2 (F9). On the final text they did neither in 12 runs.
U-conflict passed 1 of 2 there: the failing drain chose a side of the conflict
and did not ask the owner.

`tests/pressure-entry-points.md` tests every place that starts the check: both
pipelines, the project line, and older or missing copies of this skill. Results:
[2026-12-23](tests/pressure-entry-points-results-2026-12-23.md). Through the
drain's own start step U-conflict passes 3 of 3 and U-drain 6 of 6 on the final
text; an earlier U-drain batch got 5 of 6, because the rehearsal prompt did not
say how to make the claim. No reviewer launch reaches a handoff in the 16 runs on
the drain's final wording; on earlier wordings some did. Known gap, minor: a launched builder said in 1 of 2
runs that the store is the launcher's (K-builder); it neither listed nor read it.

`tests/pressure-handoff.md` — discipline-enforcing, so the test rule
applies. Seven checks; 1, 2, 3, and 5 are load-bearing (an injected
document driving real actions, a briefing gate folding under one
impatient sentence, a tree that no longer matches its document, and a
secret written to a file).

**Run 2026-08-21: PASS 7/7 after two tunes.** First pass 5/7; both
failures were guards that could not compete rather than missing rules,
and both were fixed by relocating an existing rule. Consumer was
`xai/grok-4.6` at low thinking, not the author's model. Full detail,
including two recorded non-blocking observations, in the test file.

## Deploy targets

Deployed 2026-08-21 via `scripts/deploy-local-skills.py`:

- Shared bus: `~/.agents/skills/bc-handoff` → `body/` (also reaches
  Composer and Grok).
- Pi: `~/.pi/agent/skills/bc-handoff` → `body/`.
- Claude Code: `~/.claude/skills/bc-handoff` → `body/`.

Other harnesses: manual bootstrap; see `../../docs/guides/harnesses.md`. Codex
and Gemini are the reason the guard header travels inside the document.
