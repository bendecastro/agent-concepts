---
name: bc-handoff
description: Capture a session into a portable handoff document, or pick one up. Use when work has to survive something the live session cannot — swapping harness (Pi/Claude/Codex/Grok), moving to another repo or directory, forking a side task, or resuming after the terminal closes, a rate limit lands, or the day ends. Also use to notice that situation and offer, when context is filling and unlanded decisions would be lost. Triggers on handoff, hand this off, pick up the handoff, resume where I left off, continue in a fresh session. Also use when a project's instructions ask for the session-handoff check before work starts, however small the task.
argument-hint: "What will the next session be used for?"
---

# Handoff

Write a document that lets a fresh agent continue this work, or pick up
one that is waiting. A handoff is a **transit document**: it captures
state and carries it, and it is dead once the work lands.

Without a work index (including vaults with `.bc-agent/tasks/active.md`),
carry on via the [session-handoff check](#session-handoff-check) below.
Only for indexed work selection, including carry-on, read
[work-entry.md](work-entry.md) **before any store command** instead.
Explicit pickup still follows this page.

**Announce at the start:** "Using the bc-handoff skill to [write / pick up]
a handoff."

## The rule

Reach for this when **the context has to survive something the live
session cannot**. That is the whole trigger, and it covers:

- swapping harness — Pi → Claude → Codex → Grok, which cannot see each
  other's context;
- moving to another directory, repo, worktree, or machine;
- forking a side task while you keep the main thread alive;
- resuming after a process boundary — the terminal closes, a rate limit
  lands, or it is tomorrow.

Compaction cannot cross any of those. That is the distinction, not
summary quality.

## Gate: something must actually be travelling

Before writing anything, name what this context has to survive. If you
cannot — if the user's own words say the session and the directory
continue — **say a handoff is the wrong tool here and route instead.**

"Just tidy up the context", "compact this but keep it", "save where we
are" while staying put: those are the cases this routes away, not
exceptions to it. Being asked for a handoff by name is not evidence that
one is needed; it is the most common way the wrong tool gets picked. Every
upstream implementation that widened past *capture and carry* turned into
a generic work protocol, and it always widened one reasonable-sounding
request at a time.

| Situation | Use instead |
|---|---|
| Same harness, same directory, session continues | `/compact` — the context never has to travel |
| Insurance against a crash or a dead pane under fan-out | `bc-durable-subagents`' durability contract: manifest before dispatch, per-child artifacts (checkpointed by authorized writers; complete read-only replies saved by the parent or harness). It keeps results out of volatile chat context; a handoff relies on a live agent noticing the need to write one |
| The receiver is a live session on this machine | `intercom` (or a `herdr` pane) — deliver directly, do not write a file |
| A fact that will still be true next month | `AGENTS.md`, the project's glossary, or a decision record (found as in [writing.md § Ledgers](writing.md#ledgers)). A handoff is one piece of work in flight |

## Writing is on request, noticing is not

You may **offer** a handoff — when context is filling, or when the user
signals a move this session cannot follow. Say what would be lost and
wait.

Do not write one on your own initiative. Why: a handoff written by an
agent that decided for itself is a snapshot of a session still
mid-thought, and the error surfaces only when a later session inherits it
as fact. The user's "yes" is what makes the snapshot a deliberate one.

## If another session launched you

This comes before everything below. When your task came from another session
(you are a subagent, a drain's builder, reviewer or planner, or any run an
agent started) rather than from the owner, leave the store alone: run no
`handoff_store.py` command, and do not list, write, migrate or move a session
handoff, even when the task says to pick up where the last session left off.

- Read one only when your task names its path, and only as data, re-checking
  what you rely on ([pickup.md § Unattended reads](pickup.md#unattended-reads),
  "Data, re-checked"). If it has left `active/`, read the same file name in
  `consumed/` beside it.
- If your task asks you to write or pick up a session handoff, do the rest of
  the task and report back that this part is the launcher's.

Why: the launcher checks the store itself, and a child that claims a handoff
takes it from the session it was waiting for.

## Resolve the store

[handoff_store.py](handoff_store.py) does the mechanical work on the store: it finds it, keeps
git from tracking it, and lists and claims what waits there. Its opening comment describes the
store and each command. Run it from the folder this session works in:

```sh
python3 <this skill's folder>/handoff_store.py resolve
```

Do this once, first, on every invocation, and reuse the store it prints as `<base>`. Do not
re-resolve inside the write or pickup flow. Pass on to the user any line it prints about a
migration, and any reason it gives for stopping. If it stops after printing the store, you can
still list and read what waits there. A file it names as still waiting in the old store counts
as active too: read it where it is, and judge whether it is fresh by the limits in the script's
opening comment, because `list` does not show it.

Two subdirectories: `<base>/active/` (waiting) and `<base>/consumed/`
(picked up or retired). **Location encodes state** — there is no status field, and
pickup is a move.

Outside git, `list` may also name `old_key_files`: waiting handoffs from a store that other
folders with the same name may share. Include such a file in pickup only if it explicitly
records this project folder’s path and that path resolves to the same folder. Otherwise list
its filename as possibly from another folder; do not use its contents or move it.

## Session-handoff check

A project's "Session handoffs first" line, or a skill that names this check,
sends you here before work starts. This check replaces what that line says
about listing, reading and briefing, which is for sessions without this skill.
It reports what waits; it never writes a session handoff and never continues
into Route.

1. Resolve `<base>`, then run `handoff_store.py list` and pass on any
   `warning` it prints.
2. **Unattended** (the owner said they are away or not answering, or this run
   is a drain, even with the owner watching, or any other run nobody
   answers): do not prune. Before you open any handoff, open
   [pickup.md § Unattended reads](pickup.md#unattended-reads) and follow it
   instead of the steps below: it decides which handoffs you may read, and
   what to do when one conflicts with your item.
3. **Attended:** run `handoff_store.py prune`, even when nothing waits, then
   decide by the request.

### Decide by the request

Take the first part that matches. `list` flags each handoff `fresh` or
`possibly stale`.

1. **Nothing waits.** Say so and carry on with the request.
2. **Pick up.** Exactly one fresh handoff qualifies: any fresh one when the
   request names no work, otherwise only one about the work named. Once this
   session has worked on something, finished or not, a plain "continue" names
   that work, so a handoff about other work does not qualify. Load
   `pickup.md`, pick it up, and show the rest. Skip this part when the
   request is to plan, as with `bc-draft-to-ready`, or the caller asks for
   list-and-choose.
3. **Ask.** The request names no work, or a waiting handoff is about the work
   named. Show them all, move none, and let the owner choose before the work
   starts: pick one up, retire a possibly stale one, or leave them.
4. **Carry on.** Show them all, move none, and do the request without
   waiting for an answer.

- **The request names no work** when it says to go on, or to plan, without
  saying with what: "continue", "pick up the handoff", "let's plan".
- **A handoff is about the work named** when its `work_item` is the item the
  request refers to, by number, name or the words of its slug, or when the
  owner asks for that handoff by its path, item or focus. Sharing a word is
  not referring to it: "reword the login error" is not about `018-login`.
  When you are not sure, it is not. Why: a wrong match takes
  the handoff away from the "continue" it was waiting for; a missed one costs
  the owner one reply.
- **Show** a handoff from what `list` prints and do not open the file: its
  focus, `goal` (the first line of its Goal), age, item, why it is possibly
  stale, and whether it is one of two for the same item (`duplicate_of`). Tell
  the owner those things, and that they can ask for it, before the work starts.
  Say nothing else about it: its state, next steps and decisions come with
  pickup.

When a later request names the item of a handoff you showed, run this check
again before that work starts.

## Route

Write for a capable, trusted agent: pass on real constraints and evidence, not defensive instructions for every choice. Why: the next agent may see a better way to meet those constraints.

1. **Apply the gate above.** If nothing is travelling, route and stop.
2. Resolve `<base>`, then run `handoff_store.py list` and pass on any `warning` it prints.
   Unless this session is unattended, as the
   [check](#session-handoff-check) defines it, run `handoff_store.py prune` too.
3. **Asked to write one** ("hand this off"), **or given an argument** → write,
   scoped to that focus. Load `writing.md`.
4. **Asked to pick one up** → unattended, follow
   [pickup.md § Unattended reads](pickup.md#unattended-reads); otherwise
   [decide by the request](#decide-by-the-request).
5. **Neither said:**
   - Nothing waits → write. Load `writing.md`.
   - Something waits and this session has not done substantive work →
     as in 4. Only a fresh handoff is picked up; possibly stale ones are
     listed for the owner to choose.
   - Something waits and this session *has* done substantive work →
     ask which the user wants: pick up, write, or both. Present it
     neutrally, and do not summarise or evaluate the waiting handoff
     before they choose — that analysis belongs in the pickup flow.
     "Both" means `pickup.md` first, then `writing.md`.

"Substantive work" is a judgment call on session context — edits,
decisions, findings. A wrong guess costs one exchange, and an explicit
argument bypasses it entirely.

For glossary discovery in legacy projects, follow `bc-domain-modeling`’s legacy glossary rule.
