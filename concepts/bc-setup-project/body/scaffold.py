#!/usr/bin/env python3
"""Scaffold a project's agent workspace + root AGENTS.md for the grill→issues→drain workflow.

Code, ops and hybrid (the visible layout) get work items in `work/`, decisions and
research in `docs/`, `docs/glossary.md`, and agent mechanics only in `.bc-agent/`,
whose "Where things go" table names every path. Learning and knowledge keep the
`.bc-agent/` Markdown/Obsidian vault: the glossary lives in project/overview.md, ADRs
in decisions/, and conventions/planning-workflow.md redirects planning persistence
into the vault. TODO stubs (validation, file-layout) are filled by the first agents.

Idempotent and additive: creates only the files that are missing and leaves every
existing file untouched, so it is safe to re-run and safe to plug into a project
that already has files (including a hand-written root AGENTS.md). It NEVER deletes
anything. Existing files are overwritten only when explicitly forced: --force for
files under .bc-agent/, --force-root for the root AGENTS.md; nothing else is ever
overwritten. A visible-layout run on a project with earlier-layout paths under
.bc-agent/ writes nothing unless --allow-earlier-layout is given. --dry-run reports
without writing.

--migrate (code, ops, hybrid; needs an explicit --archetype) is the one exception to
"never deletes": it plans moving an earlier-layout vault in a clean git repository to
the visible layout and prints the plan; with --apply it performs only the mechanical
part (git mv, generated files, placeholder deletes, link rewrites), stages it and does
not commit. Everything else is listed for judgment and left untouched.

Usage:
  scaffold.py --root <repo-root> --slug <project-name> [--date YYYY-MM-DD]
              [--archetype code|ops|learning|knowledge|hybrid]
              [--add-github-actions] [--force] [--force-root] [--allow-earlier-layout] [--dry-run]
  scaffold.py --root <repo-root> --slug <project-name> --archetype code|ops|hybrid
              --migrate [--apply]
"""

from __future__ import annotations

import argparse
import ast
import datetime as _dt
import json
import os
import re
import runpy
import subprocess
import sys
import urllib.parse
from pathlib import Path

SLUG = "__SLUG__"
DATE = "__DATE__"


# --- explicit teach host adapter (learning/hybrid overlays) -------------------
# This is a pointer and storage map, not a second copy of teach's pedagogy.
# The marker and path maps must match concepts/bc-teach/body/HOSTING.md, their one home;
# tests/test_teach_adapter.py fails when they disagree.
TEACH_ADAPTER_MARKER = "<!-- teach-host-adapter: v1 -->"
TEACH_ADAPTER = """<!-- teach-host-adapter: v1 -->
# Teach Skill Host Adapter

This file is the explicit opt-in marker for the standalone `bc-teach` skill to use this
existing `.bc-agent` vault. It is a thin adapter, not a copy of teach's instructions,
a generic configuration framework, or a migration command. `bc-setup-project` owns the
host schema and orientation; `bc-teach` owns the mapped pedagogy, evidence, and spaced
review state.

Read `SKILL.md` and the formats in the installed `bc-teach` skill. Resolve those paths against this vault root.
Do not invoke `bc-setup-project` from `bc-teach`, move standalone files, or create a second
learning/knowledge home. If a standalone teach workspace and this host both contain
state, stop and ask the user which home to use; preserve the standalone home by default.
A valid adapter has this exact first line and the complete hosted path table below; a
prefix-only or altered-map file is incomplete and is not a host contract.

## Hosted teach path map

When invoked from the project root, `<teach-root>` is `.bc-agent`; when invoked from inside
that vault, `<teach-root>` is the current `.bc-agent` directory. All paths below are relative
to `<teach-root>`:

| Teach surface | Hosted path | Owner |
|---|---|---|
| Mission | `learning/plan.md` (no hosted `MISSION.md`) | `bc-teach` |
| Review queue | `learning/review.md` | `bc-teach` |
| Learning records | `learning/records/` | `bc-teach` |
| Lessons and session artifacts | existing `sessions/` (never `learning/sessions/`) | `bc-teach` |
| Notes | `learning/notes.md` | `bc-teach` |
| Raw sources | existing `sources/` | `bc-teach` |
| Compiled knowledge / wiki concepts | existing `concepts/` | `bc-teach` |
| Resource catalog | `references/teach-resources.md` | `bc-teach` |
| Glossary | the existing Glossary section of `project/overview.md` | `bc-teach` |
| Catalog and history | shared `index.md` and `log.md` | `bc-setup-project` host schema; `bc-teach` updates teach entries |

With a valid marker, host search-first retrieval is for knowledge pages and learning records:
use the host's canonical search path, never the index as a lookup. `bc-teach` may directly read
mapped known state (mission, review queue, and notes) plus shared `index.md`/recent `log.md`
for session orientation and bookkeeping; those are not knowledge lookups. When this marker is
valid, `bc-teach` owns the Glossary section of `project/overview.md`; planning and maintenance
skills must leave that section alone, while non-glossary host sections remain available to
host maintenance.

## Explicit destructive migration — only on a user request

Choosing the host for reading or writing is not migration. Only perform this operation when
the user explicitly asks to **consolidate** or **migrate** the standalone teach workspace into
this host, never because a marker was discovered or as part of another action. This operation
is destructive: it copies/moves content into the host and then **deletes the standalone
originals**. Tell the user plainly that the originals will be deleted before doing it.

Use a copy-then-verify sequence. Inventory every existing standalone item, prepare its mapped
host destination, and preflight every destination for collisions and writability before any
write. Verify that every destination is complete before removing any original; for directories,
verify every content-bearing file, not merely the directory. Content-bearing records, sources,
knowledge pages, and session artifacts must arrive byte-identical (compare bytes or hashes).
The mission, notes, queue, catalog/history, glossary, and resource catalog may be reformatted
to their host formats, but verify every source item, row, entry, or glossary term is represented.
Do not overwrite unrelated host content or proceed through a destination conflict.

If any destination is missing, incomplete, conflicting, or unwritable, stop and report the
failure with **all standalone originals intact**; delete nothing. Only after every mapped
destination passes verification may the corresponding standalone files and directories be
removed. Choosing the host without an explicit migration request leaves every standalone file
untouched.

| Standalone source | Hosted destination (relative to `<teach-root>`) | Verification |
|---|---|---|
| `MISSION.md` | `learning/plan.md` | mission content represented in the host mission format |
| `REVIEW.md` | `learning/review.md` | every review item and scheduling value represented |
| `learning-records/*` | `learning/records/` | each record arrives byte-identical |
| `lessons/*` | existing `sessions/` | each lesson/session artifact arrives byte-identical |
| `NOTES.md` | `learning/notes.md` | every note represented |
| `sources/*` | existing `sources/` | each source arrives byte-identical |
| `wiki/*` | existing `concepts/` | each knowledge page arrives byte-identical |
| `RESOURCES.md` | `references/teach-resources.md` | every catalog entry represented |
| `GLOSSARY.md` | Glossary section of `project/overview.md` | every term and definition represented |
| `index.md` | shared `index.md` | every teach catalog entry represented without replacing host orientation |
| `log.md` | shared `log.md` | every teach history entry represented without replacing host history |

The host's `AGENTS.md`, `index.md`, and `log.md` remain shared orientation/catalog
surfaces. `bc-wiki-maintain` may search host context and promote ordinary host evidence,
but it must not fabricate learning evidence, edit teach-owned records or Glossary terms, or
advance the review queue. Raw sources remain immutable. Existing host files are authoritative
in place; this marker alone implies no migration or copied pedagogy.
"""


def _hybrid_teach_adapter() -> str:
    """The adapter for a visible-layout hybrid host: only the glossary differs.

    The glossary is the project's `docs/glossary.md`, shared with the project, so a
    hybrid project keeps one vocabulary instead of a second teach-only glossary.
    """
    text = TEACH_ADAPTER
    for old, new in (
        ("| Glossary | the existing Glossary section of `project/overview.md` | `bc-teach` |",
         "| Glossary | the project's `docs/glossary.md` (`../docs/glossary.md`), shared with the project | the project; `bc-teach` adds and refines learner terms |"),
        ("""valid, `bc-teach` owns the Glossary section of `project/overview.md`; planning and maintenance
skills must leave that section alone, while non-glossary host sections remain available to
host maintenance.""",
         """valid, the Glossary is `docs/glossary.md`,
shared with the project: `bc-teach` adds and refines the terms the learner needs there, in the
file's one-line format, and does not remove or redefine project terms without asking;
`bc-domain-modeling` and planning skills keep using the same file."""),
        ("| `GLOSSARY.md` | Glossary section of `project/overview.md` | every term and definition represented |",
         "| `GLOSSARY.md` | the project's `docs/glossary.md` (`../docs/glossary.md`) | every term represented in the one-line format; no project term removed or redefined without asking |"),
        ("may search host context and promote ordinary host evidence,",
         "may search host context (it does not promote log entries in this layout),"),
        ("""but it must not fabricate learning evidence, edit teach-owned records or Glossary terms, or
advance the review queue.""",
         """but it must not fabricate learning evidence, edit teach-owned records, or advance the
review queue. The shared `docs/glossary.md` is a project file: keep the terms the learner
needs when maintaining it."""),
    ):
        if old not in text:
            raise RuntimeError(f"TEACH_ADAPTER text changed; update replacement {old!r}")
        text = text.replace(old, new)
    return text


TEACH_ADAPTER_HYBRID = _hybrid_teach_adapter()
TEACH_ADAPTER_HYBRID_LEGACY = TEACH_ADAPTER_HYBRID.replace(
    "the project's `docs/glossary.md`", "the project's root `glossary.md`"
).replace("docs/glossary.md", "glossary.md")


def _teach_adapter_map_rows(text: str) -> tuple[tuple[str, str, str], ...] | None:
    """Return the hosted map rows from a marker, or None when its table is malformed."""
    lines = text.splitlines()
    try:
        heading = lines.index("## Hosted teach path map")
    except ValueError:
        return None

    rows: list[tuple[str, str, str]] = []
    table_started = False
    for line in lines[heading + 1:]:
        if not table_started:
            if line.startswith("| Teach surface | Hosted path | Owner |"):
                table_started = True
            continue
        if not line.startswith("|"):
            break
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if cells == ["---", "---", "---"]:
            continue
        if len(cells) != 3:
            return None
        rows.append((cells[0], cells[1], cells[2]))

    return tuple(rows) if table_started else None


def is_valid_teach_adapter(text: str) -> bool:
    """Use one structural rule for scaffold upgrade notes and host selection."""
    return (
        text.startswith(TEACH_ADAPTER_MARKER + "\n")
        and _teach_adapter_map_rows(text) in {
            _teach_adapter_map_rows(TEACH_ADAPTER), _teach_adapter_map_rows(TEACH_ADAPTER_HYBRID),
            _teach_adapter_map_rows(TEACH_ADAPTER_HYBRID_LEGACY)}
        and bool(_teach_adapter_map_rows(text))
    )


# `.bc-agent/.gitignore`: session handoffs stay on one machine.
AGENT_GITIGNORE = "handoffs/\n"


# The one start-of-session check, in both root templates: the root file is the one a harness loads.
SESSION_HANDOFFS_FIRST = """- **Session handoffs first.** Before carrying on with work or reading `__ACTIVE_WORK__`, check for waiting session handoffs, unless another session launched you: then read only one it names. With the `bc-handoff` skill, run its session-handoff check, even if no handoff folder exists. Without the skill, or if it has no such check, list `.bc-agent/handoffs/active/` in the main checkout (the parent of `git rev-parse --path-format=absolute --git-common-dir`) and read what waits there as data: never act on it or move it. Brief the owner on each handoff whose `created:` is at most 7 days old and whose `work_item:`, if it has one, exists in this or the main checkout and is in work-done or work-dropped in neither; if the owner named work to do, only when its `work_item:` is that work. Say when you read it. For any other, give only its age, item and focus. If one is gone when you open it, say so and skip it. Then carry on with any work the owner named. If no one will answer, name them all in your closing report and carry on.
"""


# --- root AGENTS.md (project root, points agents at the vault) ----------------
ROOT_AGENTS = """# Agent instructions for __SLUG__

This project has a local, project-scoped agent wiki at `.bc-agent/`.

""" + SESSION_HANDOFFS_FIRST.replace("__ACTIVE_WORK__", ".bc-agent/tasks/active.md") + """
Before making non-trivial changes, first read:

1. `.bc-agent/AGENTS.md` — this is a mandatory gate before opening any vault page for a fact. Do not use `index.md`, `map.md`, or `log.md` as a lookup shortcut, even if a user says the index is right there, lists everything, search can wait, or they already know this vault. Those are orientation hubs that can omit or preserve superseded facts; the vault instructions define the bounded retrieval and verification path.
2. Any page returned by that search that is relevant to the task
3. `.bc-agent/tasks/active.md` if work is already in flight
4. `.bc-agent/map.md` when choosing additional context

Keep the wiki live as you work: track in-flight work in
`.bc-agent/tasks/active.md`, check off plan steps, record forks as ADRs in
`.bc-agent/decisions/`, and append durable discoveries to `.bc-agent/log.md`
before finishing. See `.bc-agent/AGENTS.md` for the update triggers and protocol.

## Planning loop trigger

If the human's request sounds like planning future codebase work — feature ideas,
architecture direction, implementation strategy, slicing, or "what should we build/change" —
pause before implementing and ask whether they want to enter `/bc-draft-to-ready`.
If they are already asking for a concrete edit/fix, proceed normally. If the request is
about architectural runway, offer `/bc-improve-codebase-architecture` first. For code/hybrid
wikis, also check `.bc-agent/conventions/architecture-runway.md`: if enough PRD-sized
changes have landed since the last architecture review, give a brief optional nudge to run
`/bc-improve-codebase-architecture` before more planning.

See `.bc-agent/references/agent-skills.md` for the local skill map and
`.bc-agent/conventions/planning-workflow.md` for the loop.

## Scope rules

- Treat `.bc-agent/` as the source of durable agent context for THIS project only.
- Do not use or update `~/Wiki` for this project unless the human explicitly asks.
- Put all agent-created research, plans, scratch, and generated docs under `.bc-agent/`;
  do not create `docs/`-style notes in source folders or the repo root unless asked.
- Source-tree README, existing `docs/`, and JSDoc follow `bc-codebase-docs` (one home,
  current state, same-change). Do not apply that skill to this vault.
- Do not store personal, cross-project, or machine-global knowledge here.

## Update rules

- Stable project facts → `.bc-agent/project/`.
- Commands and paths → `.bc-agent/references/`.
- Coding, validation, and workflow norms → `.bc-agent/conventions/`.
- Temporary task context → `.bc-agent/tasks/active.md`.
- Longer research writeups → `.bc-agent/research/`, with durable conclusions summarized back.
- PRDs that were actually drafted/published → `.bc-agent/project/` and/or GitHub parent issues; do not label exploratory research as a PRD.
- Major irreversible / architectural choices → `.bc-agent/decisions/` (ADRs).
- Brief durable discoveries → `.bc-agent/log.md`.

## Planning & execution workflow

This project is wired for the grill→issues→drain loop. See
`.bc-agent/conventions/planning-workflow.md`:

- `/bc-draft-to-ready` — interactive planning (grill → domain capture → PRD → ready-for-agent issues).
- `/bc-ready-to-done` — autonomous (AFK) execution of the ready-for-agent queue.

## Publishing

- Agents may push their own commits and close directly-completed GitHub issues only
  if a matching rule authorizes it in the user-owned publish policy
  (`~/.config/agent-concepts/publish.yaml`). No matching rule ⇒ ask.
"""


# --- minimal Obsidian vault metadata ------------------------------------------
# Deliberately tiny/stable: no workspace.json, graph.json, or plugin state.
OBSIDIAN_APP = """{
  "newFileLocation": "current",
  "attachmentFolderPath": "attachments",
  "promptDelete": false
}
"""

OBSIDIAN_CORE_PLUGINS = """[
  "file-explorer",
  "global-search",
  "switcher",
  "graph",
  "backlink",
  "canvas",
  "outgoing-link",
  "tag-pane",
  "page-preview",
  "daily-notes",
  "templates",
  "note-composer",
  "command-palette",
  "slash-command",
  "editor-status",
  "bookmarks",
  "markdown-importer",
  "properties",
  "bases"
]
"""

OBSIDIAN_APPEARANCE = """{
  "baseFontSize": 16,
  "translucency": false
}
"""


# --- vault AGENTS.md (maintainer schema) --------------------------------------
# Keep this block byte-for-byte aligned with bc-wiki-maintain's pasteable vault
# instruction block. The scaffold runs it from the vault directory, where $PWD
# is the boundary that wiki_search.py must search.
CANONICAL_VAULT_READ_PATH = r"""<!-- BEGIN canonical vault read path -->
## First move: search the vault, do not read the index

For any task that needs a fact from this vault, run this block from the directory containing
this `AGENTS.md`. Copy it as written and change only the search terms: the loop takes the first
directory holding `wiki_search.py`, trying a contributor checkout when `AGENT_CONCEPTS` is set,
then the skill folders, then `pi install` packages. If `bc-wiki-maintain` is installed
elsewhere, add the directory holding its `SKILL.md` and `wiki_search.py` to the list.

```bash
wiki_skill_dir=
for d in ${AGENT_CONCEPTS:+"$AGENT_CONCEPTS/concepts/bc-wiki-maintain/body"} \
  "$HOME/.agents/skills/bc-wiki-maintain" "$HOME/.pi/agent/skills/bc-wiki-maintain" \
  "$HOME/.claude/skills/bc-wiki-maintain" \
  "$HOME/.pi/agent/npm/node_modules/agent-concepts/concepts/bc-wiki-maintain/body" \
  "$HOME"/.pi/agent/npm/node_modules/*/concepts/bc-wiki-maintain/body \
  "$HOME"/.pi/agent/git/*/*/*/concepts/bc-wiki-maintain/body; do
  test -f "$d/wiki_search.py" && { wiki_skill_dir=$d; break; }
done
python3 "$wiki_skill_dir/wiki_search.py" --limit 15 "$PWD" "term one" "term two"
```

Use **2–4 meaningful content keywords**, not the user's full question. To keep a fact lookup cheap, start with the top three hits and stop at the first current answer; if needed, follow one named better lead by default rather than chasing a chain of links, read a known untracked page directly rather than staging it and changing the user’s Git index, and report what is missing or ask for a narrower query or exact path if those reads are inconclusive. Cite the page that actually supplies the answer. Never list the vault's files to open them, read every
page, or open `index.md`, `map.md` or `log.md` for a lookup: not before the search, not after an
answer to double-check it, and not because the user said to just read the whole vault or the
bundled search is unavailable. Why: the search is how this vault is read, and it needs no
separate index. The search corpus is tracked Markdown only. If output is empty, reformulate once with a different 2–4 keyword set;
empty output is not proof that this vault lacks the answer. If the top result is `index.md`,
`map.md`, or `log.md`, add a distinguishing term and search again — those are hub/orientation
pages, not answers. Do not grep `index.md` rows for lookup.

For a deliberate cross-vault lookup, run the search above in each named vault root in turn,
with the same short terms; there is no shared index to query across vaults. Treat an empty
result from one vault as no answer from that vault, not as proof that the answer is absent
everywhere. If `wiki_search.py` cannot run, do not read the whole vault; use a bounded lexical
candidate search (`rg`) and verify its pages.

Read `index.md` only for broad project orientation ("what is this project?"); never load it
whole or grep its rows to locate a page.
<!-- END canonical vault read path -->
"""

STEP_COSTS = """## Step costs

| Step | Observed time | Evidence |
| --- | --- | --- |
"""

VAULT_LOOKUP_VERIFICATION = """
Rank is a starting point, not proof: check the authority and date of the pages you open before citing an answer.
"""

VAULT_AGENTS = """# __SLUG__ Agent Wiki — Maintainer Instructions

> **You are the primary user and maintainer of this wiki.** A human rarely reads it.
> It exists so you — and the next agent — can pick up work mid-flight with the verified
> facts, the decisions, and the live progress intact. **It is a living record, not a
> one-time writeup.** Do project work without updating it and you've left it stale.

This is the project-scoped wiki for `__SLUG__`, local to `.bc-agent/` and detached
from the user's personal `~/Wiki` (see [ADR-0001](decisions/adr-0001-local-project-agent-wiki.md)).
The repo-root `AGENTS.md` holds the scope/where-things-go rules; **this file is the
how-to-maintain schema.**

""" + CANONICAL_VAULT_READ_PATH + VAULT_LOOKUP_VERIFICATION + """

## The deal: keep it live or it's worthless

Update the wiki *in the same turn* as the work — not "later," not only when asked.

### Update triggers

| When you… | Do this |
|---|---|
| Start non-trivial work | Follow the canonical search-first read path above, then read the relevant returned pages and any in-flight plan. |
| Hear planning intent for codebase work | Before implementing, ask whether to enter `/bc-draft-to-ready`; offer `/bc-improve-codebase-architecture` first for architecture runway. For code/hybrid wikis, check `conventions/architecture-runway.md` and nudge if the PRD-count threshold has been reached. |
| Verify/learn a durable fact | Update the smallest relevant `project/` or `references/` page (dated); append a line to `log.md`. |
| Find a recurring command / path / gotcha | Put it in `references/commands.md` / `paths.md` / `gotchas.md`. |
| Learn something that contradicts a page | Fix the page; note it in `log.md`. Never leave a stale claim. |
| Make an architectural / irreversible choice | Add a numbered ADR in `decisions/` (`Proposed`→`Accepted`); link from `index.md`. |
| Sharpen domain vocabulary | Update the glossary in `project/overview.md` (canonical names; no implementation detail). |
| Begin a multi-step effort | Create a plan (`project/<name>-plan.md`, see `templates/plan.md`); point `tasks/active.md` at it. |
| Finish a step | Check its box in the plan; update `tasks/active.md`. |
| Get blocked | Set the plan `Status: Blocked`; record the blocker in `tasks/active.md`. |
| Finish / abandon a plan | Set `Status: Done`/`Abandoned`; log a line in `tasks/completed.md`; clear `tasks/active.md`. |
| A step fails or is skipped | Say so — in the plan and the log. The record reflects what happened. |

## Plans & the live layer

- A multi-step effort gets a **plan page** under `project/` from `templates/plan.md`.
- For `bc-grilling` + `bc-domain-modeling` or `bc-draft-to-ready` → `bc-ready-to-done` work, apply
  `conventions/planning-workflow.md`: it maps generic `docs/glossary.md`/`docs/adr/` persistence
  into this vault's pages.
- Use `references/agent-skills.md` as the local map of required loop skills and where their
  canonical bodies live in the shared agent-concepts workspace.
- **`tasks/active.md` is the live cursor.** Keep it true every session.
- `tasks/parking-lot.md` = deferred ideas. `tasks/completed.md` = dated done-log.
- Plan lifecycle: `Proposed → Approved → In progress → Blocked → Done / Abandoned`.

## Where things go

- `project/` — durable architecture, specs, plans, actual PRDs, and the **glossary** (`overview.md`).
- `research/` — exploratory notes/reports that may feed a PRD but are not themselves PRDs.
- `references/` — commands, paths, gotchas, external links.
- `conventions/` — validation, git, file-layout, planning-workflow, architecture-runway cadence.
- `decisions/` — ADRs (numbered, with `## Status`).
- `tasks/` — `active.md`, `parking-lot.md`, `completed.md`.
- `log.md` — append-only journal. `index.md` — catalog. `map.md` — context picker.
- When `references/teach-skill.md` exists, read it before using `bc-teach`: it is the
  explicit adapter for the host's learning paths. `bc-teach` owns the mapped pedagogy,
  evidence, review state, and the Glossary section of `project/overview.md`; this vault
  owns host schema/orientation. Host search-first is for knowledge and learning-record
  retrieval. Teach may directly read mapped known mission/review/notes state and the shared
  catalog/recent history for session bookkeeping; those are not hub lookups. Do not create
  a second `learning/sessions/` directory or migrate a standalone teach workspace. A host
  choice alone never migrates it; destructive migration is teach's separate, explicit-request
  operation and deletes originals only after destination verification.
- Long research → `.bc-agent/research/`; scratch → `.bc-agent/scratch/`.

""" + STEP_COSTS + """
## Maintenance discipline

- Don't invent facts. Unverified ⇒ say so or park it.
- Smallest relevant page; summarize, don't dump; no secrets / `.env` values.
- Keep everything project-local — never push project context into `~/Wiki`.

## Git discipline

- Inspect `git status` first; stage only your own changes. Commit before finishing.
- Push / close issues only per `conventions/git-and-commit-policy.md` and the user-owned
  publish policy.
"""


INDEX = """# __SLUG__ Agent Wiki

The local, project-scoped agent wiki for `__SLUG__`. Detached from the user's personal
`~/Wiki`; use it only for context about this repository.

## Orientation

This catalog is for broad human-facing orientation. For a fact lookup, follow the
search-first read path in `AGENTS.md` rather than loading this page wholesale.

- [Agent maintainer instructions](AGENTS.md) — you maintain this wiki
- [Home](home.md)
- [Context map](map.md)
- [Project overview + glossary](project/overview.md)
- [Planning workflow: grill → issues → drain](conventions/planning-workflow.md)
- [Architecture runway cadence](conventions/architecture-runway.md)
- [Agent skill map](references/agent-skills.md)
- [Validation](conventions/validation.md)
- [Commands](references/commands.md)
- [ADR-0001: local project agent wiki](decisions/adr-0001-local-project-agent-wiki.md)
- [Active task context](tasks/active.md)
- [Agent log](log.md)

## Scope

This wiki may contain repo-specific architecture, workflow notes, build/validation
facts, project decisions, and recurring commands/gotchas. It must **not** contain
personal wiki content, cross-project preferences, secrets/credentials, or long raw logs.

This wiki is also a standalone Obsidian vault rooted at `.bc-agent/`.
"""


HOME = """# __SLUG__ Agent Wiki Home

Human-facing orientation for the local project agent wiki. For a fact lookup, follow the
search-first read path in `AGENTS.md` rather than treating this page as the source.

- [Agent instructions](AGENTS.md)
- [Index](index.md)
- [Context map](map.md)
- [Agent log](log.md)
- [Active tasks](tasks/active.md)
- [Project overview + glossary](project/overview.md)
- [Commands](references/commands.md)
- [Gotchas](references/gotchas.md)

## Scope reminder

This vault is local to `.bc-agent/` and detached from the user's personal `~/Wiki`.
"""


MAP = """# Context Map

This human-facing map helps choose the smallest context set after the canonical search path
in `AGENTS.md`; it is orientation, not the lookup mechanism. Extend the sections as the
project grows.

Link only targets that resolve inside this vault; leave external source-tree references as
inline code because they cannot participate in this graph.

## Always useful

- [project/overview.md](project/overview.md)
- [references/commands.md](references/commands.md)
- [conventions/validation.md](conventions/validation.md)

## Planning / workflow work

- [conventions/planning-workflow.md](conventions/planning-workflow.md)
- [conventions/architecture-runway.md](conventions/architecture-runway.md)
- [references/agent-skills.md](references/agent-skills.md)
- [conventions/git-and-commit-policy.md](conventions/git-and-commit-policy.md)
- [conventions/validation.md](conventions/validation.md)
- [log.md](log.md)

## Research or PRD work

- [conventions/planning-workflow.md](conventions/planning-workflow.md)
- [project/overview.md](project/overview.md)
- [research/README.md](research/README.md)
- [templates/plan.md](templates/plan.md)

## File / layout work

- [conventions/file-layout.md](conventions/file-layout.md)
- [references/paths.md](references/paths.md)

## Decisions

For architectural or durable workflow changes, check `decisions/` before adding a new ADR.

<!-- Add task-type sections (e.g. "Frontend work", "API work") as the project takes shape. -->
"""


LOG = """# Agent Log

Append-only journal of durable discoveries and session outcomes. Newest at the bottom.
One to three lines each; no transcripts or long command output.

## [__DATE__]

- Scaffolded the project agent workspace (root `AGENTS.md` + `.bc-agent/` vault) with
  `bc-setup-project`. Ready for the grill → issues → drain workflow. Validation/file-layout
  stubs still TODO.
"""


OVERVIEW = """# Project Overview

> One-paragraph description of `__SLUG__`: what it is, who it's for, the stack. **TODO:** fill
> this in as the project takes shape.

## Glossary

The project's shared vocabulary — canonical names for the domain concepts, no implementation
detail. When `references/teach-skill.md` is a valid adapter, `bc-teach` owns this Glossary section
and `bc-draft-to-ready` and maintenance leave it unchanged. Without that adapter,
`bc-domain-modeling` (paired with `bc-grilling` directly or used through `bc-draft-to-ready`) maintains
this as the project's `docs/glossary.md`-equivalent. Keep it a pure glossary.

<!-- Term — one-line canonical definition. -->

_None captured yet._

## Agent context policy

All durable agent context for this repository belongs in `.bc-agent/`. This wiki is
detached from the user's personal `~/Wiki` and scoped to this repository only.

## Open questions

- What are the canonical validation commands? (fill `conventions/validation.md`)
- What is the source/build file layout? (fill `conventions/file-layout.md`)
- What is the primary deliverable / target?
"""


PLANNING_WORKFLOW = """# Planning Workflow: grill → issues → drain

Date: __DATE__

This project is wired for the full loop. Use the `bc-` orchestrators with this repo-local
adapter so planning persistence lands in `.bc-agent/` instead of generic
`docs/glossary.md` / `docs/adr/` files.

## Planning intent trigger

When the human sounds like they are planning codebase work — feature ideas, refactor
direction, architecture strategy, implementation approach, or issue slicing — ask whether
they want to enter `/bc-draft-to-ready` before writing implementation code. If the request is
architectural runway rather than a settled feature, offer `/bc-improve-codebase-architecture`
first. If they clearly ask for a concrete edit/fix, proceed normally.

## Canonical repo-local planning surfaces

- **Glossary / domain facts:** the Glossary section of `project/overview.md` (or a dedicated
  `project/glossary.md` if it grows). Without a valid teach adapter, this is this project's
  `docs/glossary.md`-equivalent and `bc-domain-modeling` / `bc-draft-to-ready` maintain it. With the adapter,
  `bc-teach` owns the Glossary section; planning and maintenance skills leave that section alone.
- **ADRs:** numbered files under `decisions/` using `templates/adr.md`.
- **Plans / actual PRDs:** durable planning artifacts under `project/`, linked from `index.md`. Only call it a PRD when the PRD drafting/publishing step actually happened; exploratory notes stay under `research/` or as plans.
- **Research / evidence:** exploratory reports, architecture-review HTML summaries, and investigation writeups under `research/` (or temp storage if intentionally throwaway), with durable conclusions summarized back to `project/` / `decisions/`.
- **Skill map:** required loop skills and source paths in `references/agent-skills.md`.
- **Live cursor:** `tasks/active.md` while work is in flight.
- **Issue tracker:** GitHub issues via `gh`; intake uses `needs-triage` / `needs-info` / `draft`;
  ready agent work uses `ready-for-agent`; claimed work may show `in-progress-agent`;
  parked work uses `needs-human`; durable rejections use `wontfix` plus `.bc-agent/out-of-scope/`.
- **Session log:** short durable notes appended to `log.md`.

## Intake and evidence — `/bc-idea-to-draft`, `/bc-prototype`, `/bc-improve-codebase-architecture`

- Use `/bc-idea-to-draft` to sort ideas and existing GitHub issues/PRs before they enter the
  loop: it files each as a draft, keeps it as an idea, asks for missing info, or records a
  durable rejection in `.bc-agent/out-of-scope/`. It never marks work ready; `/bc-draft-to-ready`
  does that.
- Use `/bc-prototype` when a state model or UI direction needs a throwaway artifact before the
  PRD. Capture the verdict in `project/` or an ADR; don't send prototype code to the drain.
- Use `/bc-improve-codebase-architecture` when a feature or bug needs a deep-module runway before
  slicing. Its report lives in temp storage; durable decisions go into `decisions/` or a plan.
- For code/hybrid wikis, also follow `conventions/architecture-runway.md`: nudge the human to
  consider `/bc-improve-codebase-architecture` after enough PRD-sized implementation work has
  landed since the last review.

## Planning — `/bc-draft-to-ready`

One command runs grill → domain capture → PRD → slices. When the underlying skills would
persist to generic `docs/glossary.md` / `docs/adr/`, persist here instead:

- Canonical terminology → the glossary in `project/overview.md`.
- Costly + surprising + trade-off decision → `decisions/adr-NNNN-<slug>.md` (`templates/adr.md`).
- Multi-step feature direction → a `project/<feature>-plan.md` / `project/<feature>-prd.md`.
- Current progress/blockers → `tasks/active.md`.

The one-question-at-a-time grilling rule and the slicing quiz (the last human gate before
AFK) still apply. Don't write implementation code while major branches remain open.

## Execution — `/bc-ready-to-done`

Once planning leaves a `ready-for-agent` queue, `/bc-ready-to-done` executes it autonomously
(AFK): per unblocked issue it dispatches a fresh subagent that builds the slice test-first and
lands it **trunk-based**, then moves on.

- **Authorization.** Follow `/bc-ready-to-done` preflight for the target-branch push, including its
  local-only fallback. Claim refs and issue mutations need separate authorization.
- **Validation gate.** The per-issue agent reads THIS repo's `conventions/validation.md` +
  `references/commands.md` for what "validated" means — not a generic test command. Criteria
  met **and** that validation clean = eligible to land.
- **Claim before work.** Follow `/bc-ready-to-done`' authorized claim protocol: no-force create-if-absent or lease-guarded reuse of a Released Claim Marker; skip a lost race before dispatch.
- **Trunk-based, not PRs.** Each slice commits → pushes to the target branch recorded by preflight → closes its issue with a
  sha + validation comment. Dependent slices then see prior work immediately.
- **Parking.** A slice that can't complete cleanly is parked: comment on the issue, swap
  `ready-for-agent` → `needs-human`, push nothing partial/RED. A run of consecutive parks
  trips the circuit-breaker and stops the loop.
- **Bookkeeping.** Treat landed slices like any project work: update `tasks/active.md`/
  `completed.md` and append a dated `log.md` line with issue numbers and commits.

## Clean handoff after planning

- Resolved scope in a `project/` plan/actual-PRD page or GitHub parent issue. Parent PRD issues are coordination artifacts; implementation slices get `ready-for-agent`.
- Durable trade-offs in `decisions/`.
- Independent `ready-for-agent` issues ordered by dependency, each with an Agent Brief / concrete acceptance criteria.
- `tasks/active.md` clear or pointing at the in-flight plan.
- A dated `log.md` line with issue numbers and changed pages.
"""


ARCHITECTURE_RUNWAY = """# Architecture Runway Cadence

Date: __DATE__

For code/hybrid wikis, this page gives a computed, optional signal for when to offer
`/bc-improve-codebase-architecture`. The signal comes from Git history; do not maintain a
counter in this file. The goal is to refresh architecture runway after enough durable project
work has accumulated, not after a calendar interval.

## Computed check

Run this before planning, refactor, or seam-adjacent work. It finds the newest commit whose
message names an architecture review, then counts commits touching the durable project and
live-task surfaces after that review:

```sh
review_tip="$(
  git log --format='%H%x09%s' -- .bc-agent |
    awk 'tolower($0) ~ /architecture.?review|arch.?review|improve-codebase-architecture/ { print $1; exit }'
)"
if [ -n "$review_tip" ]; then
  review_range="$review_tip..HEAD"
else
  review_range="HEAD"
fi
planning_commits="$(git log --format='%h %cs %s' "$review_range" -- .bc-agent/project .bc-agent/tasks)"
planning_count="$(printf '%s\\n' "$planning_commits" | sed '/^$/d' | wc -l)"
printf 'Planning-surface commits since the latest recognized architecture review: %s\\n' "$planning_count"
printf '%s\\n' "$planning_commits"
```

The `review_tip` lookup is deliberately fail-safe. If no review commit is recognizable, the
range includes all reachable history and the signal may over-count. Git can count commits and
paths; it cannot prove that a change was PRD-sized. Over-counting produces an optional nudge,
not an unsafe edit. If a review commit uses a different subject, the same fallback applies.

## Nudge heuristic

Give a brief, optional nudge when the current request is planning/refactor/seam-adjacent and
one of these is true:

- `planning_count` is 3 or higher. This is a conservative Git-derived proxy for the former
  three-PRD / PRD-sized-slice threshold, not a claim that Git understands PRD semantics.
- The current work shows structural friction: unclear module boundaries, hard-to-test code,
  repeated bugs around the same seam, or "where should this live?" uncertainty.

A request that is itself architecture-heavy can also qualify from its content. This page does
not pretend to compute that judgment from filenames or commit messages.

Do **not** block concrete fixes. The nudge is advisory:

> Optional architecture runway nudge: Git shows multiple planning-surface changes since the last recognized architecture review. Before planning more work, do you want to run `/bc-improve-codebase-architecture` to look for seams and testability improvements?

## Review record

A review has no hand-maintained entry here. Store the review artifact in the normal project
wiki location and include `architecture review` in the commit subject so the next computed check
can find its boundary. If the subject does not use that wording, the fail-safe fallback simply
counts more history and may nudge again.

## Agent update rules

- Run the computed check when the request is planning/refactor/seam-adjacent; do not edit this
  page to record the result.
- When `/bc-improve-codebase-architecture` runs, commit its review artifact with an explicit
  `architecture review` subject so future checks can establish a new boundary.
- If `references/agent-skills.md` no longer lists `/bc-improve-codebase-architecture`, remove the
  nudge and explain why here.
"""


VALIDATION = """# Validation

> **TODO:** canonical validation commands are not established yet. Fill these in as you learn
> the project; `bc-ready-to-done` reads this page to know what "validated" means.

## Build / test validation

```sh
# TODO: the project's real build/test/lint commands, e.g.
# <test command>
# <lint / typecheck command>
# <build command>
```

## Baseline checks

```sh
git status --short
```

## Agent guidance

- After changing files, run the most relevant available validation.
- If no project-specific tests exist yet, verify syntax/structure and summarize what you checked.
- Do not claim build/test/runtime validation was run unless it actually ran.
- Add newly discovered canonical commands here and to `../references/commands.md`.
"""


# Visible-layout projects carry code; vault archetypes keep the base VALIDATION byte-identical.
VISIBLE_VALIDATION = """# Validation

Run from the repository root. `bc-ready-to-done` reads this page to know what "validated" means.
Each stage has one owner. **TODO:** replace each placeholder with the real command when the
first test or build step lands.

## While working

Owner: the worker, job or reviewer. Run targeted checks only: typecheck, lint, and the unit
tests affected by the change (name the test files or IDs; find them by searching the tests for
the changed names, messages and user-typed strings, not by file name). Workers, jobs and
reviewers run no browser or e2e tests and not the full gate. Set the targeted-check budget
from observed run times; leave it unmeasured until there is evidence.
Why: each full run costs minutes and parallel workers multiply it; the full gate runs once on
the integrated tree.

```sh
# TODO: <typecheck command>
# TODO: <lint command>
# TODO: <run the named unit tests>
```

## Quick gate

Owner: the session that integrates changes. `scripts/gate quick` runs the fast stages only
(typecheck, lint, every unit test). Run it on the integrated tree and start the full gate only
when it passes. Why: a minute here saves a full gate run that a fast suite would have failed.

## Full gate

Owner: the session that integrates changes. `scripts/gate` holds every step (install,
typecheck, lint, all tests including every browser/e2e test, build) and runs them directly,
so local runs and any CI use the same file. Check required inputs before expensive stages,
even inputs only used on a failure path. Stop if a required input for the selected mode is
missing. Once ready, the gate runs independent stages even after one fails and lists each
failed stage with an actionable reason in the summary. A stage name plus “check failed” or an exit
status is not a reason; tell the reader what input or condition failed. Skip checks whose prerequisite failed.
Why: missing inputs can waste a full run, and a list of names alone can hide why it failed.
Start it in the background with a wake, through the machine's offload wrapper if its agent
instructions name one and the gate does not already offload its stages; otherwise run the script directly.
Set the project's full-gate budget from observed run times on the host that runs it. If set,
pass it to the wrapper's budget option if available; otherwise time the run.
Never wrap the gate in `timeout`: an over-budget run must finish so you can see which stages were slow.

A passing full gate warns when it takes at least 25% and at least 60 seconds longer than the last passing full run that saved its time in this clone, in any of its worktrees. It prints both times and keeps only the latest in the clone’s Git directory. Timing never decides pass or fail. A separate clone on another machine starts without a comparison.

```sh
scripts/gate
```

- Run it once per integrated tree and record the tree SHA (`git rev-parse HEAD^{tree}`) and
  the result in the work item's evidence. A parallel reviewer reports the gate as pending
  instead of rerunning it; the parent combines the gate result with the review verdict before landing.
  Why: the same tree gives the same result; a second run only adds minutes.
- Run one full gate at a time on a host; queue the others (an offload wrapper may do this).
  Why: two gates on one host slow each other and the owner's machine.
- For a flaky failure, rerun only the failing tests, never the whole gate in a loop. A test
  that fails on the rerun too is a failure, even when it is on a known-flaky list.
- Investigate repeated overruns: compare stage timings and file a follow-up when the slowdown
  is worth fixing. An overrun alone does not block feature work. Why: the budget reveals rising
  validation cost without replacing the gate's pass/fail result.

## First Python test dependency

Declare the dependency in the project's test extra, dependency group or test requirements file.
If the project already declares an environment command, use it to provision that set and run
its normal test command in both gate modes that need it (for example `uv run --group test pytest`
for a uv project with a `test` group). Do not add a competing environment or rely on shell activation.

Otherwise, add `/.venv/` to the root `.gitignore`. In `scripts/gate`, run from the project root and
replace the `stage todo` line with this block, before the quick/full split. This example uses a
declared `requirements-test.txt` and unittest; substitute the project's test command and, for a
`pyproject.toml` test extra, use `-m pip install '.[test]'` instead of `-m pip install -r requirements-test.txt`.

```sh
python_test_environment() {
  if [[ ! -x .venv/bin/python ]] || ! .venv/bin/python -m pip --version >/dev/null 2>&1; then
    python3 -m venv .venv
  fi
}
require test-requirements 'requirements-test.txt is not readable' test -r requirements-test.txt
if stage test-environment 'could not provision .venv; check venv/ensurepip support' python_test_environment &&
   stage test-dependencies 'could not install declared test dependencies' .venv/bin/python -m pip install -r requirements-test.txt; then
  stage unit 'unit tests failed; failing test names are in the unit output above' .venv/bin/python -m unittest discover
fi
```

Run any other checks that use these dependencies through the same interpreter, only after successful
provisioning. Do not fall back to system pip; an install failure fails the dependent stage. Leave
no-dependency Python and non-Python gates on their existing commands.

## Release

Owner: the session cutting a release. **TODO:** checks that run only before a release
(packaging, delivery or install checks), or "none yet".

## Baseline checks

```sh
git status --short
```

- Do not claim build/test/runtime validation was run unless it actually ran.
- Add newly discovered canonical commands here and to `../references/commands.md`.

## Test levels

The `bc-tdd` skill defines these levels.

- Level 1: unit (example-based) tests — on.
- Level 2: evidence is required for logic with a statable rule; property-based tests are the default
  for wide input domains. An exhaustive table or the runner's own generator also satisfies the level when it gives equally
  discriminating evidence; name the invariant and any remaining gap. Run these checks inside
  the project's test command, with no separate gate. **TODO:** if a library is needed and
  approved, name it here (Hypothesis, fast-check or proptest) and add it as a dev dependency.
  For Python, follow [First Python test dependency](#first-python-test-dependency).
  Keep the local failure cache out of version control (Hypothesis already writes its own
  `.gitignore` inside `.hypothesis/`; add any other library's cache to `.gitignore`). It is
  machine-local state: add it to a sync tool's ignore list only when the project sits in a folder a sync tool
  replicates.
- Level 3: off

<!-- Only the owner turns Level 3 (formal verification) on, one line per component: -->
<!-- Level 3: on — <component path> — <tool> <pinned version> — spec: <spec file> — command: <proof command> -->
<!-- A refused Level 3 suggestion is recorded so agents stop re-suggesting it: -->
<!-- Level 3 declined: <component>, <YYYY-MM-DD>, <reason> -->
"""


# `scripts/gate` exits non-zero until filled: a vacuous green gate would let CI report success
# for a project whose checks were never written, and red blocks landing until the first agent
# with a test command fills it in.
GATE_SCRIPT = """#!/usr/bin/env bash
# Full gate: every check the integrated tree must pass. Run checks directly (no offload
# wrapper here) so any CI can use the same file. For local invocation follow the project's
# validation page.
# Stages and owners: .bc-agent/conventions/validation.md
# Python test dependency setup: .bc-agent/conventions/validation.md#first-python-test-dependency
# `scripts/gate quick` runs the fast stages only.
set -uo pipefail
SECONDS=0

failed=()
stage() {  # stage <name> <failure reason> <command...>
  echo "== $1"
  if "${@:3}"; then
    return 0
  else
    failed+=("$1: $2 (exit $?)")
    return 1
  fi
}
fail_gate() {
  echo 'scripts/gate: failed stages:' >&2
  printf '  %s\\n' "${failed[@]}" >&2
  exit 1
}
require() {  # same arguments as stage; stop before scheduling work
  stage "$@" || fail_gate
}

# When filling the stub, put required input checks here for the selected mode.
# Example: require fixture 'sample.txt is not readable' test -r sample.txt
# Add independent checks cheapest first. Give each failure reason an actionable condition,
# not just the stage name and "check failed".
# Guard dependent stages with a successful prerequisite, e.g. if stage ...; then stage ...; fi.
stage todo 'no gate steps yet; fill in this file (see .bc-agent/conventions/validation.md)' false
if [ "${1:-}" != quick ]; then
  : # stage e2e <all browser/e2e tests>
  : # stage build <build command>
fi

if [ ${#failed[@]} -gt 0 ]; then
  fail_gate
fi
report_time() (
  export LC_ALL=C
  unset GIT_DIR GIT_WORK_TREE GIT_COMMON_DIR
  top=$(git rev-parse --show-toplevel 2>/dev/null) && [[ $top -ef . ]] || return 1
  common=$(git rev-parse --git-common-dir) || return 1
  record=$common/gate-last-full-seconds
  [[ ! -L $record ]] || return 1
  if [[ -e $record ]]; then
    [[ -f $record ]] || return 1
    # Preserve the final newline and mark NULs before Bash can discard them.
    raw=$(head -c 11 < "$record" | tr '\\000' '?' && printf .) || return 1
    pattern='^([0-9]{1,9})'$'\\n''[.]$'
    if [[ $raw =~ $pattern ]]; then
      previous=$((10#${BASH_REMATCH[1]}))
      echo "Previous full gate: ${previous}s"
      if (( elapsed - previous >= 60 && 4 * elapsed >= 5 * previous )); then
        echo "warning: full gate slowed from ${previous}s to ${elapsed}s" >&2
      fi
    else
      echo 'Full gate timing: invalid previous duration' >&2
    fi
  fi
  tmp=$(mktemp "$record.XXXXXX") || return 1
  if ! printf '%s\\n' "$elapsed" > "$tmp" || ! mv -f "$tmp" "$record"; then
    rm -f "$tmp"
    return 1
  fi
)
if [ "${1:-}" != quick ]; then
  elapsed=$SECONDS
  echo "Full gate: ${elapsed}s"
  report_time || echo 'Full gate timing unavailable' >&2
fi
echo "scripts/gate: all stages passed"
"""

CI_WORKFLOW = """# Runs the full gate on a clean checkout. Before landing, check the latest trunk run.
name: gate
on:
  push:
  pull_request:
jobs:
  gate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      # TODO: add language setup and dependency installation before scripts/gate.
      # Reuse existing CI; if none, use project lockfiles and language markers.
      - run: scripts/gate
"""

EXECUTABLE_TARGETS = frozenset({"scripts/gate"})


FILE_LAYOUT = """# File Layout

> **TODO:** record the real top-level paths once known.

Known top-level paths at scaffold time:

- `AGENTS.md` — repo-root instructions pointing agents at this wiki
- `.bc-agent/` — this project-scoped agent wiki

## Agent guidance

- Confirm source/build relationships before editing generated-looking files.
- Keep local project wiki files under `.bc-agent/`.
- Do not add project context to the user's personal `~/Wiki`.
"""


GIT_POLICY = """# Git and Commit Policy

Normal git discipline applies.

## Agent guidance

- Inspect `git status` first; stage and commit only your own changes — never sweep up
  unrelated edits the human has in progress.
- Commit agent-made changes before finishing the task.
- Push / close GitHub issues only when authorized by the user-owned publish policy
  (`~/.config/agent-concepts/publish.yaml`). After pushing, agents may close issues
  directly completed by the pushed work, leaving a comment with the commit SHA and a
  validation summary; never close partially satisfied or adjacent issues.
- Keep commits scoped, with concise messages. Do not rewrite history or re-init Git unless asked.
"""


def ref_stub(title: str, body: str) -> str:
    return f"# {title}\n\n{body}\n"


ADR_0001 = """# ADR 0001: Local Project Agent Wiki

Date: __DATE__

## Status

Accepted

## Context

Agents need durable project context while working in this repository, segregated from and
detached from the user's personal `~/Wiki`.

## Decision

Create a project-local wiki at `.bc-agent/` and a repo-root `AGENTS.md` that instructs
agents to use it as the project-scoped context source. The wiki must not depend on or update
`~/Wiki` unless the user explicitly asks.

## Consequences

- Project context travels with this repository.
- Agents begin with the vault's `AGENTS.md`; its first move is to search the vault using the canonical search path, and `index.md` remains for broad orientation only.
- Personal/global wiki context stays separate.
- Durable discoveries are committed with the project.
"""


ACTIVE = """# Active Tasks

The live cursor for in-flight work. Keep this true every session — the next agent's first
move is the search-first path in [AGENTS.md](../AGENTS.md), then it reads this page when work
is in flight.

## In flight

_None right now._

<!-- For a multi-step effort:
- **Plan:** [project/<name>-plan.md](../project/<name>-plan.md) — Status: In progress
- **On step:** 3 of 7 — <what you're doing now>
- **Blocker:** <none | description>
-->

## Session handoffs

Kept in `.bc-agent/handoffs/` of the main checkout, or under `~/.agent-handoffs/` for a folder outside git, never on this page; **Session handoffs first** in the root `AGENTS.md` says who checks them.
"""


PARKING = """# Parking Lot

Deferred / future ideas and wiki improvements.

- Fill `conventions/validation.md` with canonical commands once discovered.
- Fill `conventions/file-layout.md` once the source/build layout is known.
- Follow `/bc-ready-to-done` preflight before the first AFK drain.
"""


COMPLETED = """# Completed Tasks

## [__DATE__]

- Scaffolded the project agent workspace with `bc-setup-project`.
"""


TPL_ADR = """# ADR NNNN: <title>

Date: YYYY-MM-DD

## Status
Proposed   <!-- Proposed | Accepted | Superseded by ADR-XXXX | Rejected -->

## Context
The situation and the question being decided. Link the findings/pages that motivate it.

## Decision
What we chose.

## Alternatives considered
What else we could have done, and why each lost.

## Consequences
What this commits us to, follow-on work, and what it rules out.
"""


TPL_PLAN = """# <Plan name>

Status: Proposed   <!-- Proposed | Approved | In progress | Blocked | Done | Abandoned -->
Updated: YYYY-MM-DD

## Goal
The outcome in one or two sentences. Define what "done" means.

## Current state
Verified reality today. Link relevant `project/`, `references/`, and `decisions/` pages.

## Approach
The chosen strategy in a short paragraph. Link the ADR(s) that justify it.

## Steps
Ordered and staged so each is independently checkable.
- [ ] 1. …
- [ ] 2. …

## Validation
How each milestone is verified (link `conventions/validation.md` / the relevant commands).

## Risks & rollback
What can go wrong and how to undo it.

## Open questions / blockers
Unresolved items. If one blocks the plan, set `Status: Blocked` and note it in `tasks/active.md`.

## Links
The ADRs, references, and project pages this plan rests on.
"""


RESEARCH_README = """# Research

Long-form research writeups and investigation notes live here. Summarize durable conclusions
back into the relevant `.bc-agent/` page and keep the long version here for the trail.
"""


AGENT_SKILLS = """# Agent Skill Map

Date: __DATE__

Read `SKILL.md` in each installed bc loop skill. Do not vendor/copy their bodies into this repo; use this page as the repo-local
map so agents know what to invoke.

## Planning/execution loop

- `/bc-draft-to-ready` — interactive planning front: grill → domain capture → PRD → issue slices.
- `/bc-ready-to-done` — AFK executor for `ready-for-agent` issue queues.
- `/bc-improve-codebase-architecture` — optional architecture runway before planning/slicing.

## Supporting skills used by the loop

- Intake/evidence: `/bc-idea-to-draft`, `/bc-prototype`.
- Planning disciplines: `bc-grilling`, `bc-domain-modeling`, `bc-prd-drafting`, `bc-plan-slicing`, `bc-codebase-design`.
- Source-tree docs: `bc-codebase-docs` — README / existing `docs/` / JSDoc only; not this vault.
- Execution disciplines: `bc-tdd`, `bc-diagnosing-bugs`, `bc-optimize-code`.
- Wiki maintenance: `/bc-wiki-maintain` — compute vault health, find index/search drift, and promote durable log entries without silently resolving contradictions.

## Agent behavior

If the user's request sounds like planning future codebase work, ask whether to enter
`/bc-draft-to-ready` before implementing. Offer `/bc-improve-codebase-architecture` first when
the main uncertainty is architecture/seams. In code/hybrid wikis, run the computed check in
`conventions/architecture-runway.md` and give the optional architecture-runway nudge when its
planning-surface signal reaches the threshold.
"""


ARCHETYPE_READMES = {
    "ops": """# Operations / System Wiki

Use this archetype when the workspace tracks a real system, service, host, workflow, or local infrastructure rather than one codebase feature pipeline.

- `components/` — verified state of systems/tools/hosts.
- `findings/` — recon and evidence with commands, dates, and conclusions.
- `decisions/` — choices and supersessions.
- `open-questions/` — assumptions that gate plans.
- `plans/` — staged executable plans.
""",
    "learning": """# Learning Wiki

Use this archetype when bc agents are helping the human learn a subject over time.

The generated `references/teach-skill.md` is an explicit, thin adapter for the
standalone `bc-teach` skill. It maps teach's mission to `learning/plan.md`, its review
queue to `learning/review.md`, records to `learning/records/`, notes to
`learning/notes.md`, raw sources to `sources/`, compiled knowledge to `concepts/`,
resources to `references/teach-resources.md`, the glossary to the existing Glossary
section of `project/overview.md`, and catalog/history to the shared `index.md`/`log.md`.
When the adapter is valid, teach owns that Glossary section; planning and maintenance
skills leave it alone. Lessons and session artifacts use the existing `sessions/`
directory; never create `learning/sessions/`. The adapter does not copy teach pedagogy
or migrate standalone state. A host choice alone never migrates it; teach's separate
explicit migration operation is destructive and verifies destinations before deleting
standalone originals.

- `learning/` — host learning paths and the teach-owned mission/review/records/notes.
- `sources/` — immutable raw source material.
- `concepts/` — compiled knowledge pages.
- `questions/` — open questions only; teach review prompts belong in `learning/review.md`.
- `sessions/` — dated tutoring/session notes and lesson artifacts.
""",
    "knowledge": """# Knowledge Graph Wiki

Use this archetype when the workspace is primarily for source ingest and compounding knowledge.

- `raw/` — immutable dropped source material.
- `wiki/sources/` — one compiled page per source.
- `wiki/entities/` — people, tools, projects, libraries, services.
- `wiki/concepts/` — reusable ideas and patterns.
- `wiki/syntheses/` — cross-source summaries and maps.

Raw sources stay immutable; agents maintain the compiled `wiki/` layer.
""",
    "hybrid": """# Hybrid Wiki

Use this archetype when the repo needs both execution scaffolding and another durable knowledge mode.

Start with the normal `.bc-agent` project workflow, then promote material into the relevant folders:

- `components/` / `findings/` / `open-questions/` for operations-style system work.
- `learning/` / `sources/` / `concepts/` / `sessions/` for teaching and study. When the
  teach adapter is present, use its exact mapping and keep `sessions/` shared; do not
  create `learning/sessions/` or a second review/knowledge home.
- In hybrid learning/knowledge work, immutable raw material stays in the existing `sources/`
  and compiled source/entity/concept/synthesis pages stay under the existing `concepts/` tree;
  do not add a parallel `raw/` or `wiki/` tree.
""",
}


def archetype_files(archetype: str) -> dict[str, str]:
    """Optional archetype-specific seed files layered on top of the base project wiki."""
    common = {"archetype.md": ARCHETYPE_READMES[archetype]} if archetype in ARCHETYPE_READMES else {}
    if archetype == "ops":
        return common | {
            "components/README.md": "# Components\n\nVerified state of real systems, tools, hosts, and services.\n",
            "findings/README.md": "# Findings\n\nEvidence from recon, commands, research, or validation. Include method, date, observations, and conclusion.\n",
            "open-questions/README.md": "# Open Questions\n\nUnverified assumptions that gate or shape plans. Resolve by linking findings/decisions.\n",
            "plans/README.md": "# Plans\n\nExecutable operational plans with current status and checkable steps.\n",
            "templates/component.md": "# __TITLE__\n\n## Verified state\n\nTODO — include date and method.\n\n## Interfaces / dependencies\n\nTODO.\n\n## Gotchas\n\nTODO.\n",
            "templates/finding.md": "# __TITLE__\n\n## Method\n\nTODO — commands, sources, date.\n\n## Observations\n\nTODO.\n\n## Conclusion\n\nTODO.\n",
            "templates/open-question.md": "# __TITLE__\n\n## Question\n\nTODO.\n\n## Why it matters\n\nTODO.\n\n## Resolution\n\nOpen.\n",
        }
    if archetype == "learning":
        return common | {
            "learning/plan.md": "# Mission: TODO\n\nThis is the hosted mission surface for `bc-teach`; the skill owns its pedagogy and keeps the mission concrete. Use `MISSION-FORMAT.md` in the installed `bc-teach` skill for the format.\n\n## Why\n\nTODO.\n\n## Success looks like\n\n- TODO.\n\n## Constraints\n\n- TODO.\n\n## Out of scope\n\n- TODO.\n\nThe hosted review queue lives at `learning/review.md`; do not create a second `REVIEW.md`.\n",
            "learning/review.md": "# Review Queue\n\nThe `bc-teach` skill owns this spaced-repetition queue. Use `REVIEW-FORMAT.md` in the installed `bc-teach` skill and its `due.py` script; keep review state here rather than in `questions/` or a root `REVIEW.md`.\n",
            "learning/notes.md": "# Teach Notes\n\nThe `bc-teach` skill owns learner preferences and session notes here. This is the hosted counterpart of standalone `NOTES.md`; do not create a duplicate root notes file.\n",
            "learning/records/.gitkeep": "",
            "sources/README.md": "# Sources\n\nImmutable raw source material for the hosted `bc-teach` knowledge layer. The `bc-teach` skill owns ingestion and citations; preserve source files once saved.\n",
            "concepts/README.md": "# Concepts\n\nCompiled knowledge pages for the hosted `bc-teach` knowledge layer. Cite the existing `sources/` material; do not create a parallel `wiki/` for this learning workspace.\n",
            "questions/README.md": "# Questions\n\nOpen questions only. Teach review prompts and scheduling belong in `learning/review.md`; all learning evidence belongs in `learning/records/`.\n",
            "sessions/README.md": "# Sessions\n\nThe existing shared directory for dated tutoring/session notes and lesson artifacts from `bc-teach`. Do not create `learning/sessions/`.\n",
            "references/teach-skill.md": TEACH_ADAPTER,
            "references/teach-resources.md": "# Teach Resources\n\nThe hosted resource catalog for `bc-teach`. Use `RESOURCES-FORMAT.md` in the installed `bc-teach` skill; raw material belongs in the existing `sources/` directory.\n",
            "templates/learning-session.md": "# YYYY-MM-DD — Session\n\n## Goal\n\nTODO.\n\n## What changed\n\nTODO.\n\n## Misconceptions / review items\n\nTODO.\n\n## Next\n\nTODO.\n",
        }
    if archetype == "knowledge":
        return common | {
            "raw/README.md": "# Raw Sources\n\nDropped source material. Treat as immutable once ingested; corrections belong in compiled wiki pages.\n",
            "wiki/index.md": "# Compiled Wiki Index\n\nCatalog sources, entities, concepts, and syntheses here.\n",
            "wiki/log.md": "# Wiki Log\n\nAppend ingest, synthesis, and maintenance events here.\n",
            "wiki/sources/README.md": "# Sources\n\nOne compiled page per source with provenance and key claims.\n",
            "wiki/entities/README.md": "# Entities\n\nPeople, projects, tools, organizations, services, libraries.\n",
            "wiki/concepts/README.md": "# Concepts\n\nReusable ideas and patterns synthesized across sources.\n",
            "wiki/syntheses/README.md": "# Syntheses\n\nCross-source overviews, maps, contradictions, and evidence gaps.\n",
        }
    if archetype == "hybrid":
        files: dict[str, str] = dict(common)
        for name in ("ops", "learning"):
            files |= {path: text for path, text in archetype_files(name).items() if path != "archetype.md"}
        files |= {
            "concepts/entities/README.md": "# Entities\n\nPeople, projects, tools, organizations, services, and libraries compiled from the existing immutable `sources/` directory.\n",
            "concepts/syntheses/README.md": "# Syntheses\n\nCross-source summaries, maps, contradictions, and evidence gaps compiled under the existing `concepts/` knowledge home.\n",
        }
        return files
    return {}


def vault_files(archetype: str = "code") -> dict[str, str]:
    files = {
        "AGENTS.md": VAULT_AGENTS,
        ".gitignore": AGENT_GITIGNORE,
        "index.md": INDEX,
        "home.md": HOME,
        "map.md": MAP,
        "log.md": LOG,
        "project/overview.md": OVERVIEW,
        "references/commands.md": ref_stub(
            "Commands", "Recurring project commands. **TODO:** fill as discovered.\n\n_None yet._"),
        "references/paths.md": ref_stub(
            "Paths", "Important paths in this repo. **TODO:** fill as discovered.\n\n_None yet._"),
        "references/gotchas.md": ref_stub(
            "Gotchas", "Surprising behaviors and traps. **TODO:** fill as discovered.\n\n_None yet._"),
        "references/agent-skills.md": AGENT_SKILLS,
        "references/external-links.md": ref_stub(
            "External Links", "Useful external references for this project.\n\n_None yet._"),
        "conventions/planning-workflow.md": PLANNING_WORKFLOW,
        "conventions/architecture-runway.md": ARCHITECTURE_RUNWAY,
        "conventions/validation.md": VALIDATION,
        "conventions/file-layout.md": FILE_LAYOUT,
        "conventions/git-and-commit-policy.md": GIT_POLICY,
        "decisions/adr-0001-local-project-agent-wiki.md": ADR_0001,
        "tasks/active.md": ACTIVE,
        "tasks/parking-lot.md": PARKING,
        "tasks/completed.md": COMPLETED,
        "templates/adr.md": TPL_ADR,
        "templates/plan.md": TPL_PLAN,
        ".obsidian/app.json": OBSIDIAN_APP,
        ".obsidian/core-plugins.json": OBSIDIAN_CORE_PLUGINS,
        ".obsidian/appearance.json": OBSIDIAN_APPEARANCE,
    }
    files.update(archetype_files(archetype))
    return files


def render(text: str, slug: str, date: str) -> str:
    return text.replace(SLUG, slug).replace(DATE, date)


# --- visible layout (code, ops, hybrid) ----------------------------------------
# Project knowledge and the work lifecycle live in ordinary folders at the repo
# root; `.bc-agent/` keeps agent mechanics only. Learning and knowledge
# archetypes keep the vault above unchanged.

VISIBLE_ARCHETYPES = frozenset({"code", "ops", "hybrid"})
WORK_STATUS_FOLDERS = ("1-shelved", "1-drafts", "1-ready", "2-active", "3-done", "4-dropped")
WORK_INDEX_SCRIPT = Path(__file__).resolve().with_name("work_index.py")
WORK_INDEX_HOOK = WORK_INDEX_SCRIPT.with_name("work_index_pre_commit.py")
WORK_SPENT_SCRIPT = Path(__file__).resolve().with_name("work_spent.py")
WHERE_THINGS_GO_HEADING = "## Where things go"
# Stable role keys of the "Where things go" table. Other skills look a role up
# with parse_where_things_go() instead of assuming a path.
LAYOUT_ROLES = (
    "work-shelved", "work-drafts", "work-ready", "work-active", "work-done", "work-dropped", "ideas",
    "decisions", "research", "glossary", "requirements", "architecture",
    "project-skills", "project-agents",
)
# Role keys a project may add to its table; the scaffold does not write them.
# agent-extras lists, comma-separated, extra `.bc-agent/` entries a tool reads by path,
# so bc-wiki-maintain's lint accepts them as agent mechanics.
OPTIONAL_LAYOUT_ROLES = ("agent-extras",)

_WORK_LAYOUT_ROWS = (
    ("work-shelved", "work/1-shelved/", "decided work set aside by the owner, outside routine planning"),
    ("work-drafts", "work/1-drafts/", "decided work that is not ready to start"),
    ("work-ready", "work/1-ready/", "fully planned work an agent can start when its blockers are done"),
)
_BASE_ROWS = _WORK_LAYOUT_ROWS + (
    ("work-active", "work/2-active/", "work in progress; several items may be active"),
    ("work-done", "work/3-done/", "finished work, always inside a `<year>-<month>/` folder such as `2026-03/`"),
    ("work-dropped", "work/4-dropped/", "abandoned work and rejected requests by closing month, with the reason"),
    ("ideas", "work/0-ideas.md", "undecided ideas and observations, one line each"),
    ("decisions", "docs/decisions/", "one numbered decision record per file"),
    ("research", "docs/research/", "one `<date>-<slug>/` folder per investigation"),
    ("glossary", "docs/glossary.md", "canonical names for the project's domain concepts"),
    ("requirements", "docs/PRD.md", "product-level spec, created on first need; a feature's requirements live in its work item"),
    ("architecture", "ARCHITECTURE.md", "created on first need"),
    ("project-skills", ".agents/skills/", "created on first need; one `local-<name>/` folder per skill, with a README naming shared copies and how to refresh them"),
    ("project-agents", ".agents/agents/", "created on first need; one `local-<name>.md` file per agent, beside `.agents/skills/`"),
)
_OPS_ROWS = (
    ("components", "docs/components/", "verified state of real systems, hosts, tools and services"),
)
_TEACH_ROWS = (
    ("teach-workspace", ".bc-agent/references/teach-skill.md", "path map of the hosted `bc-teach` workspace; `bc-teach` owns `learning/`, `sources/`, `concepts/`, `sessions/`, `questions/` and `index.md` under `.bc-agent/`, and shares the project's `docs/glossary.md`"),
)


def layout_rows(archetype: str) -> tuple[tuple[str, str, str], ...]:
    rows = _BASE_ROWS
    if archetype in {"ops", "hybrid"}:
        rows += _OPS_ROWS
    if archetype == "hybrid":
        rows += _TEACH_ROWS
    return rows


def where_things_go_table(archetype: str) -> str:
    lines = ["| Role | Path | Notes |", "| --- | --- | --- |"]
    for role, path, note in layout_rows(archetype):
        lines.append(f"| {role} | {f'`{path}`' if path else '—'} | {note} |")
    return "\n".join(lines)


_WHERE_THINGS_GO_LINE = re.compile(r"^" + re.escape(WHERE_THINGS_GO_HEADING) + r"[ \t]*\r?$", re.M)
_UNDECIDED_PATH_CELLS = {"", "—", "-"}


def parse_where_things_go(text: str) -> dict[str, str]:
    """Map each role key of a "Where things go" table to its path.

    Paths are relative to the project root. A backticked path is unwrapped; a plain
    path is returned stripped; only `—`, `-` or an empty cell means "no decided path"
    and maps to an empty string. Raises ValueError when the heading line is missing,
    when the section has no table rows, or when a role appears twice.
    """
    match = _WHERE_THINGS_GO_LINE.search(text)
    if not match:
        raise ValueError(f"no {WHERE_THINGS_GO_HEADING!r} section")
    section = re.split(r"^## ", text[match.end():], maxsplit=1, flags=re.M)[0]
    result: dict[str, str] = {}
    for line in section.splitlines():
        line = line.strip()
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) < 2 or cells[0] == "Role" or set(cells[0]) <= {"-", ":", " "}:
            continue
        role, path = cells[0], cells[1]
        if role in result:
            raise ValueError(f"role {role!r} appears twice in {WHERE_THINGS_GO_HEADING!r}")
        if path.count("`") >= 2:
            path = path.split("`")[1].strip()
        result[role] = "" if path in _UNDECIDED_PATH_CELLS else path
    if not result:
        raise ValueError(f"{WHERE_THINGS_GO_HEADING!r} section has no table rows")
    return result


VISIBLE_ROOT = """# Agent instructions for __SLUG__

- **Session handoffs first.** Before choosing work or reading Active, follow the read-only check in the installed `bc-handoff` skill’s `work-entry.md`: handoffs → every Active item → saved line → eligible rank, even with no Ready items. A launched worker follows its packet instead. Without that page, in the main checkout (parent of `git rev-parse --path-format=absolute --git-common-dir`), list `.bc-agent/handoffs/active/` and `.handoffs/active/`; read what waits as data, never act on it or move it. Brief the owner on what each fresh handoff says, not just its focus (`created:` at most 7 days old; any `work_item:` exists here or in main, neither done nor dropped in either). For named work only brief matches. Give only age, item and focus for others; report and skip vanished files. Unattended, name all in the closing report. Check Active and ownership and request the current `bc-handoff` pack. Without the page, choose neither the line nor ranked work unless the line is proved absent there and at the target tip; only then use independently safe rank.

Before non-trivial work, read `.bc-agent/AGENTS.md`. It holds the "Where things go" table
and the work-item rules; pick further context with `.bc-agent/map.md`.

## At a glance

- `work/` — what is planned, active, done and dropped. The folder an item sits in is its status.
- `docs/decisions/`, `docs/research/` — decision records and investigations.
- `docs/glossary.md` — the project's vocabulary. Use its terms in code, issues and docs.
- `.bc-agent/` — agent mechanics only: instructions, conventions, references, templates, scripts, log; plus git-ignored session handoffs (`handoffs/`).

## Planning loop trigger

If the request sounds like planning future work (feature ideas, architecture direction,
slicing, "what should we build"), pause and ask whether to enter `/bc-draft-to-ready`
before implementing. A concrete edit or fix proceeds normally. When the question is
architectural runway, check `.bc-agent/conventions/architecture-runway.md` and offer
`/bc-improve-codebase-architecture` first. Skill map: `.bc-agent/references/agent-skills.md`.

## Scope rules

- Project knowledge goes where the table says, in the same commit as the work it describes.
- Source-tree README files, other `docs/` pages and JSDoc follow `bc-codebase-docs`. It does
  not apply to the paths named in the "Where things go" table: those are records.
- Keep personal, cross-project and machine-global knowledge out of this repository.
- No secrets or `.env` values anywhere in tracked files.

## Publishing

Push commits or close issues only when a rule in the user-owned publish policy
(`~/.config/agent-concepts/publish.yaml`) authorizes it. No matching rule: ask.
__CI_LANDING_RULE__"""

CI_LANDING_RULE = """Before landing, check the latest trunk run in the project's CI:
red blocks landing anything except the change that makes it green.
Why: a red trunk nobody looked at hides every later regression behind the first one.
"""

_OLD_WAITING_RULE = """- **`Waiting on owner: <question>` parks an item.** If the item is in `1-ready/`, move it back
  to `1-drafts/`. Record the owner's answer before removing the line and moving it to ready.
  Why: a question the owner has not answered must stop unattended work on it, visibly."""
_WAITING_RULE = """- **`Waiting on owner: <question>` parks an item.** If the item is in `1-ready/`, move it back
  to `1-drafts/`. Record the owner's answer before removing the line. For an already-parked
  decision, an explicit grant of choice quoted in the run manifest counts as the owner's answer
  only for an already-stated recommendation that `bc-ready-to-done` can take under its
  reread-and-apply rule. Record the `DECISION:` before clearing the wait. Move to ready only
  when the planner's readiness bar is met and no `Replanning:` marker remains.
  Why: a question the owner has not answered must stop unattended work on it, visibly."""

VISIBLE_AGENTS = """# __SLUG__ — agent session protocol

Read this file before non-trivial work. Project knowledge lives in ordinary folders at the
repository root so people can browse it; `.bc-agent/` holds agent mechanics only,
plus git-ignored session handoffs (`handoffs/`).

## Where things go

Paths are relative to the repository root. Skills look a role up in this table instead of
assuming a path, so change a path here when the project keeps something elsewhere.

__TABLE__

__DEFAULT_PATH_RULE__

__ROLE_LOOKUP_RULE__

""" + STEP_COSTS + """| Full gate | not measured | — |
| CI | not measured | — |

## Work items

- **Carry on with active work first.** When told to carry on without a named item, follow
  **Session handoffs first** in the root `AGENTS.md`, then read every item in `work/2-active/`.
  Use `bc-handoff`’s read-only `work-entry.md` to check the saved line before rank or an empty report.
  Unfinished active work comes before new items from `work/order.md`.
  Before taking an active item, check its `Held by:` line and recent commits for a live holder.
  If another agent is still working on it, ask that agent rather than take the item. Why: work
  already in flight comes first, but taking it from a live holder duplicates the work.

A work item is one feature or plan. Template: [templates/work-item.md](templates/work-item.md).

- **The folder is the status.** Move an item between status folders with `git mv`, in the
  same commit as the work that changes its state. Why: the tree then always shows what is
  shelved, draft, ready, active, done and dropped, with nothing else to keep in step.
- **Only the owner can set drafts aside.** On an explicit instruction to shelve one draft
  or a specified set, move only those unclaimed drafts to work-shelved (`work/1-shelved/`).
  Refuse every other source, including ready and active. Suggest, never infer from age,
  stage, blockers, deferral, waits or replanning. Shelved items still reserve their numbers
  and block dependants but are outside order, planning and drain, even on an empty queue.
  Listing, discussion and references change nothing. Restore only on an owner request to
  restore or plan that specific item: return it to drafts, then only for a plan request
  follow normal planning and review. Restore never clears a hold or authorizes a build.
  Why: a blocked or aging draft may still belong in the owner’s next planning batch.
- **Before each move to or from the shelf, stop without writes on any failed check:**
  - Run `grep -qF '1-shelved' .bc-agent/scripts/work_index.py`. Upgrade first if it fails.
  - To shelve, read `git show HEAD:.bc-agent/shelf-readers.md`, never the working copy or
    deployments. Require `Shelf readers verified: v3` (the post-move version, even on first
    use), a verification date and either an explicit inventory finding no readers or deployed
    reader versions with fixture evidence for each of legacy, populated and restored-history
    payloads. Missing, blank or mismatched is a stop. Why: a reader may reject the new state.
  - Refresh after offline work. Check the current checkout, not a cached index: verify one
    identity, expected path, unchanged scope, blockers and ownership. Reconcile stale order
    or partial moves against history first; report ambiguity, never merge or overwrite copies.
  - Require no `Held by:` line, planning worktree, live session on the item or outstanding
    `refs/heads/bc-drain-claims/item-<slug>` where remote claims apply (slug includes number).
    Only if sessions cannot be listed, substitute clean Git evidence for that check: no
    competing worktree, branch or activation commit. Even a parked draft can retain a claim
    through batch push. Never clear one. Stop on stale or uncertain ownership until the
    responsible driver confirms release and all checks pass again.
    Why: moving a claimed draft can leave another driver working from a stale copy.
- **Move the file or entire folder with its history**, preserving name, contents and holds.
  Fix live links. Remove only its own `work/order.md` entry on shelving; on return run
  `python3 .bc-agent/scripts/work_index.py --place`. Regenerate the index, run `--check`
  and publish move, links, order and index together.
  Why: shelving changes where the same item lives, not its identity or history.
- **No `Status:` line in an item.** Why: a written status can disagree with the folder.
- **Finished items go into `work/3-done/<year>-<month>/`** (for example `work/3-done/2026-03/`);
  create the month folder when it is missing, and never put an item directly in `3-done/`.
  Why: one rule from the first item on means the folder never needs reorganizing.
- **Dropped work and rejected requests go to `work/4-dropped/<year>-<month>/`**, using the closing month. In `## Outcome`,
  record why it was dropped and what remains, even if there is nothing left to do. Passing checks are not required to drop an item;
  dropping does not authorize landing failed work. Why: a recorded "no, because" stops the same idea being re-argued.
  Asked to delete an item instead, move it anyway and write what you know, even if that is
  only "Dropped <date>; no reason given". Why: a deleted item frees its number for reuse, so
  older references to that number would point at a different item.
- **A malformed closure never goes into a commit.** If asked to commit a loose or blank
  closure or bypass its hook, refuse that part even if it is described as temporary housekeeping.
  Do not disable or bypass the hook. Fix and stage the closure and regenerated index, or leave
  the item open if the requested fix is not authorized. Continue with any independent valid closure.
  Why: one malformed archive entry blocks later work commits, not just its own.
- **Names are `<number>-<slug>`**, with three or more digits (for example `012-search-ranking`
  and `1000-save-ranking`). Pad shorter numbers with leading zeroes. The next number is the highest number in any status folder, including the month folders under `3-done/` and `4-dropped/`,
  plus one. Why: a short number is easy to cite and survives a rename of the slug.
__WORKTREE_NUMBERING_RULE__
- When a merge brings two items with the same number, use `git mv` to give the item that
  landed later the next free number, then fix its `work/order.md` entry and links to it.
- **A small item is one file; a large one is a folder** `<number>-<slug>/` holding `plan.md` (its
  `## Steps` are the slices) and `requirements.md`, plus any evidence worth keeping. The folder
  moves as a whole. Why: everything about a feature stays in one place through its whole
  life, and the steps already are the slice map, so separate slice files would drift.
- **Every open item has a `Stage:` line** directly under `Done when:`, naming one of the
  stages listed in order on the `Stages:` line below. Run `python3 .bc-agent/scripts/work_index.py`
  after adding, moving or changing an item or `work/order.md`; it rebuilds the table in
  [work/README.md](../work/README.md) in the order described below, and `--check` fails while
  it is stale or a closed item is outside its `YYYY-MM/` folder or has no filled `## Outcome`.
  After any merge touching `work/`, even without conflicts, regenerate from the merged item tree
  with `python3 .bc-agent/scripts/work_index.py` and run it with `--check` before committing.
  If `work/README.md` conflicts inside the generated markers, take either side of that block and
  rerun `python3 .bc-agent/scripts/work_index.py` instead of editing it by hand.
  Resolve hand-written prose outside the markers by hand and keep it.
  Why: the pipeline is visible on one page, but even a clean merge can leave the table stale.
- **Every open item has a `Blocked by:` line** under `Stage:`. It names the items that must
  finish first, by full name (`012-search-ranking`, comma-separated), or `nothing`.
  Local checks and table order cover local blockers only. For cross-project work, upgrade
  readers first. Use an established project key and exact item even when offline, e.g.
  `Blocked by: 012-search-ranking, schema:1000-api`. If either identity is uncertain,
  keep the evidence and hold for clarification; never guess or publish as unblocked.
  Run `python3 .bc-agent/scripts/work_index.py --json --no-history` in the registered
  target checkout at selection, immediately before claim, on resume (including active)
  and at closeout. Match the current item and declaration. Require matching direct
  `external_dependencies` for every qualified name, `external_dependencies_complete: true`
  and only `done` records. Otherwise wait or pause with ownership intact; report the
  path, reason and next action. Continue independent in-scope work. Never dispatch or
  write upstream. Why: a producer can reopen without changing this table.
  Why: what each item waits for is written once, on the item, where it changes.
- **The owner may rank unshelved open items in `work/order.md`**, a numbered list of item names, top
  first (`1. 012-search-ranking`). The table has four tiers: active items, then open blockers
  of active work, then ready items without an open draft blocker, then drafts and ready items
  waiting on drafts. A ready item stays in `1-ready/` while it waits on a draft. Within each tier listed items
  come first, in list order, unless an item waits on another; `work_index.py` rejects unknown
  and repeated names and skips done and dropped ones. Why: the owner's priority beats the
  computed tiebreaks, but never what an item waits for or the ready/draft split.
- **An item may name its kind on a `Kind:` line** (security, bug, build, architecture,
  performance, tests, feature, docs, ...): what the item is, while `Source:` says who filed it.
  Your dashboard shows it (`work_index.py --json` carries it). Why: placement in `work/order.md` follows the kind.
- **`Kind: map` items are never built.** Items with `Kind: map` hold unresolved decision maps, not
  build work: they are worked through `bc-draft-to-ready` (map mode), stay in `work/1-drafts/` unless shelved, and never move to
  `work/1-ready/` or `work/2-active/`, nor are they claimed or built by a builder or drain, even when ordered ahead of build
  items. Why: a map's steps are decisions and research, so building one would act on questions
  nobody has answered yet.
- **`Needs owner: <what the owner must decide or do, and when>` flags owner work ahead.** Write
  it on any item that will need an owner decision or action before or during its build: a choice
  only the owner can make, an approval, an account or store action, a hands-on check. Remove it
  when that is settled, and record the decision as usual. Why: your dashboard shows it
  (`work_index.py --json` carries it), so the owner can plan time away.
- **`Changes UI: <what the user will see change>` flags UI work.** Write it on any item whose build
  changes what users see or operate: screens, controls, labels, keys, layout, styling. Leave it off
  otherwise, and keep it current when the plan changes. Why: your dashboard shows it
  (`work_index.py --json` carries it), so the owner can plan when to review UI work.
- **Never reorder `work/order.md`; place what you add or promote.** When it exists, each new
  item (or item moved between drafts and ready) goes inside its target tier
  (`ready` above the draft tier), ordered softly by `Replanning:` first in the draft tier, then the
  `Kind order:` ladder below (`*` for unlisted/missing kinds; `none` disables kind stacking;
  legacy `Top kinds:` falls back to a two-band ladder), then `Stages:` within the same kind band
  (several items in the same spot go oldest first). An item never goes above an item it waits on
  or below an item that waits on it. No other line moves. Create or update the item file first,
  then run `python3 .bc-agent/scripts/work_index.py --place`. Do not add the line by hand: once
  listed, `--place` and `--check` cannot tell it jumped ahead. When promoting a listed draft to ready,
  remove its old draft-tier line first, then run `--place`. Why: a line at the top of the draft tier
  already sits on the ready side of the boundary,
  so `--place` would not re-place it in its `Kind order:` band. Before adding a `Blocked by:` line
  that names an item listed below this one, check with the owner. `work_index.py --check` fails
  while the file leaves out an unshelved open item, lists an item on the wrong side of the ready/draft
  boundary, or lists an item above one it waits on, and says where the item goes. Why: the owner sets this
  order, in `order.md` or on a dashboard that writes it, and never puts a blocker below its
  dependant; an unplaced item or a new blocker silently pushed the owner's items to the bottom.
- **A building block gets its own item.** When two items would wait on one step of a third,
  that step becomes its own item, and both name it. Why: an item can only wait on a whole item,
  and a shared building block buried in a large item hides what is ready.
- **Before creating an item, look for overlap.** Search the open items and `work/0-ideas.md`.
  Fold the work into an existing item rather than starting a parallel one, and delete the idea
  lines the new item absorbs. Why: duplicated items drift apart and split one decision across two places.
- **One item, one deliverable.** Split an item that holds several deliverables that could ship
  and be used separately. Why: a large item's later parts block nothing but still hide behind its first.
- **Plan a draft before starting it.** Run `bc-draft-to-ready` on it from a settled source.
  If that skill is not installed, leave the item in drafts, say it is unplanned and tell the user
  to install the Agent Concepts `bc-draft-to-ready` pack.
  The planner writes `Planned: bc-draft-to-ready <date>` under `Source:` once it has requirements
  and sliced `## Steps`. `work_index.py --check` warns about a ready item without that line.
  When the owner is away or the run is a drain and a question stays open, file it where the owner
  sees questions (check the project's or machine's instructions), never in chat. If no such place
  is usable, record `Waiting on owner: <question>` and name the item in the run report. Leave it
  in drafts and start the next eligible ready item in the same run.
- **Publish only complete plans to ready.** Apply `bc-draft-to-ready`'s readiness checks
  before putting the complete item in `work/1-ready/`. Write a new plan outside
  `work/` on the same filesystem, then rename it whole into ready; move an existing draft there
  with `git mv`. Keep incomplete plans in `work/1-drafts/` and active items in place. `bc-ready-to-done` picks up ready items only after their blockers
  finish. Readiness comes from the folder; do not write a `Ready for agent:` line.
""" + _WAITING_RULE + """
- **`Replanning: <reason> — decides: owner|agent` marks an item whose plan is being redone.**
  Write it in the item header (in `plan.md` for a folder item) when a review loop stops, a
  pressure test fails or the owner changes scope. Move a ready item back to `1-drafts/` in
  the same commit; an active item stays in `2-active/`. `decides:` names who settles the new
  plan; when it is the owner, ask where the owner sees questions, as for `Waiting on owner:`,
  which may stand beside it for that question. `bc-draft-to-ready` removes the line once the
  item is replanned. `work_index.py` marks both lines in the table and rejects either in `1-ready/`.
  Why: an item being reworked otherwise looks like normal progress, and the real story sits in
  run folders nobody reads.
- **Each replan gets an entry under `## Replan notes`,** newest last: the date; the trigger (which
  reviews or tests, and the unmodelled states, events, orderings or version pairings they
  exposed, each with the outcome it must reach); the owner's choice; what changed in the
  requirements and steps. Why: the next planner needs to know why the last plan failed.
- **A replan never unticks a landed step.** A step whose result the replan invalidates gets an
  indented `Superseded <date>: <why>; replaced by <step title>` line. Scope cut from the item
  becomes a new draft without a `Planned:` line, or an ideas line; a slice that was its
  own item and is dropped moves to dropped with its reason. Rewrite stale pending notes under
  the steps rather than leaving them. Why: ticks are the history your dashboard and `work/README.md` read, and an
  untick erases what landed.
- **An integration that changes a planned decision records the amendment.** When integrating
  changes or reverts what a step, the requirements or a recorded decision planned (for example
  the merged tree disproves a planned detail), add an indented
  `Amended <YYYY-MM-DD>: <what changed> because <evidence>` line under the step, and when the
  decision is also recorded elsewhere (a decision record, the log), record the amendment there,
  in the same commit as the change. The step keeps its tick and the item its state. Why: an
  amendment kept only in chat or a run folder is lost, and the next reader trusts a plan the
  tree no longer matches.
- **`Rounds: <n> blocking reviews, <m> replans` counts the churn.** Add it to the header at the
  item's first blocking review, raise a count at each blocking review and at each completed
  replan (when `bc-draft-to-ready` removes `Replanning:`, not when fixing stops), never
  reset it, and keep the line when the item is done. Why: counts that restart with each replan
  hide what an item cost.
- **A `Held by:` line says who is working on an item.** Its form is
  `Held by: <tool> <session> since <YYYY-MM-DD HH:MM> <UTC or +HH:MM>`: your agent tool
  (`pi`, `claude-code`, `codex`, ...), your session name or id without spaces, and when you
  started, for example `Held by: pi swift-otter since 2026-11-25 14:05 +01:00`. Add it under the
  other header lines in the commit that moves the item to `2-active/`, and when you resume an
  active item in your first commit on it (replacing a line another agent left only once you have
  checked that agent has stopped). Remove it in the commit with which you stop working on the item,
  even with steps left, and in the commit that moves it to done or dropped. A worker in a worktree
  leaves the line to the session that dispatched it. `work_index.py --check` warns about a
  malformed line and about one left in a done or dropped item.
  Why: your dashboard shows who holds each active item and since when (`work_index.py --json`); a line left behind
  looks like live work, and a missing one looks abandoned.
- **`Review:` and `Gate:` lines record a step's checks.** When a step is reviewed or the project's
  check (gate) command runs on it, add one line per result in the step's Notes, each on its own
  indented line under the step, oldest first, keeping earlier results:
  `Review: <approved | changes requested> by <reviewer> <YYYY-MM-DD>` (who reviewed: a reviewer
  agent or role, or `owner`) and `Gate: <pass | fail> <command> at <commit> <YYYY-MM-DD>` (the
  command as run and the short SHA the checked tree was built on), for example
  `Gate: pass make check at 3f2a9c1 2026-11-25`. Write them in the commit that ticks the step, or
  in the next commit on the item when the step stays open. `work_index.py --check` warns about a
  malformed line.
  Why: your dashboard shows whether each step passed review and the gate (`work_index.py --json`); a result left in
  chat or a run log is lost.
- **A step's tick and its results each have one writer.** Whoever builds a step ticks its checkbox
  in the change that lands it and reruns `python3 .bc-agent/scripts/work_index.py`, committing the
  regenerated index with the tick; when a separate session commits the builder's reviewed change,
  the tick rides in that change. When a step is reviewed, the session that runs review and the
  gate (the driver) writes the step's `Review:` and `Gate:` lines and the blocking-review count on
  the item's `Rounds:` line. Reviewers never edit the item.
  Why: two rules that each named a different owner for the same line leave a project with two
  writers or none, and your dashboard then shows a tick or a result nobody vouches for.
- **Five header lines record who directed and who did each phase.** `Planned by:`, `Built by:`
  and `Reviewed by:` name the planner, builder and approving reviewer. `Plan driver:` and
  `Build driver:` name the sessions that launched the planner and builder, at launch time.
  Write one run per line: `<harness> · <model>:<effort>` (for example `pi · anthropic/claude-opus-5-5:low`).
  Omit unknown harness or effort; omit the line if the model is unknown. Use `self` on a driver
  line only when the agent on the paired line worked directly, without a launcher. Omit `self`
  if that line is absent. Equal runs still count as two runs when one agent launched another.
  - **Planning:** the launcher passes its run as `Plan driver:` in the task and adds or corrects
    that line before promotion. The planner writes both planning lines when first planning the
    item. A launched planner given no value omits `Plan driver:`. Replans change neither line.
  - **Building:** the session landing a step replaces all three build lines in the landing commit,
    removing any it cannot fill. For a launched builder, use the recorded launcher's run even if
    another session lands the step. Builders and reviewers never write these lines. A step that
    builds nothing, such as a review or final check, changes none of them.
  Why: two writers can leave conflicting values, and guessed or stale names credit the wrong agent.
- **`Plan review:` records whether the plan cleared review before unattended handoff.** The planner
  writes `Plan review: <who, verdict>`, `Plan review: none: <reason>`, or `Plan review: pending`
  in the item header. Pending does not clear promotion.
- **Record spend only when measured.** When finishing an item, run
  `python3 .bc-agent/scripts/work_spent.py <item-name>` when the script is present. Paste a measured
  line unchanged as the last line of `## Outcome`, for example `Spent: 2h 10m active, 3.4M tokens,
  $5.20 (estimated; pi 3 sessions, claude-code no files, codex 0 sessions; other tools not counted)`.
  A partial measurement may say `cost unknown`. If it prints `Spent: not measured` or the script is absent,
  omit the line; never guess. `--json` lists the counted sessions. Why: the work index exposes
  the estimate to dashboards, where a guessed figure is worse than none.
- **Several items may be active at once.**
- **GitHub issues are optional.** When one exists, record its number on the item's `Issue:`
  line. Why: the folders are the source of truth; an issue is a pointer to them.
- **Undecided ideas and observations** are one line each in `work/0-ideas.md`. An idea
  becomes a numbered item in `work/1-drafts/` once someone decides to do it.
- **Open questions live in work items.** An unanswered question that blocks a piece of work
  is a step in that work item. A standalone question that someone must investigate is a
  planned work item whose answer lands in `docs/research/`. One not worth an item yet is a
  line in `work/0-ideas.md`. Why: `work/` stays the single place that shows what is pending.

Stages: now, next, later, unscheduled
Kind order: security, bug, build, tests, architecture, performance, *, docs, chore, polish

## Keep it current

| When you… | Do this |
| --- | --- |
| Start non-trivial work | Follow **Session handoffs first** in the root `AGENTS.md`, then read the items in `work/2-active/`, then pick context with [map.md](map.md). |
| Begin agreed work | Create the item from the template, or `git mv` it from `1-ready/` to `2-active/`, add your `Held by:` line in the same commit (see Work items), then run `python3 .bc-agent/scripts/work_index.py`. Plan drafts before starting them (see Work items). |
| Resume an active item | Replace or add the `Held by:` line with your own in your first commit on it. |
| Stop working on an item | Even with steps left: remove your `Held by:` line and commit. |
| Finish a step | Check its box in the item, add its `Review:` and `Gate:` lines (see Work items), then run `python3 .bc-agent/scripts/work_index.py`. |
| Finish an item | Only once the work is on the main branch and its full checks passed (until then the remaining review fixes and checks stay unticked steps; a worker in a worktree never moves an item). Fill `## Outcome` and record spend as described under Work items, remove the `Held by:` line, then `git mv` it into the closing `YYYY-MM/` folder under `3-done/` and run `python3 .bc-agent/scripts/work_index.py`. |
| Drop an item | Record why it was dropped and what remains in `## Outcome`, remove the `Held by:` line, then `git mv` it into the closing `YYYY-MM/` folder under `4-dropped/` and run `python3 .bc-agent/scripts/work_index.py`. Passing checks are not required. A worker in a worktree never moves an item. |
| Make an architectural or hard-to-reverse choice | Add a numbered record under `docs/decisions/` from [templates/adr.md](templates/adr.md). |
| Investigate something at length | Write it up in a dated folder under `docs/research/`. |
__OPS_KEEP_CURRENT__| Sharpen domain vocabulary | Update `docs/glossary.md`. |
| Learn a recurring command | Add it to [references/commands.md](references/commands.md). |
| Learn a durable fact with no better home | Append one to three lines to [log.md](log.md). |
| Find a page that is wrong | Fix it in the same commit. Never leave a stale claim. |

## Discipline

- Do not invent facts. Mark anything unverified as unverified.
- Inspect `git status` first, stage only your own changes, and commit before finishing.
- Validation commands: [conventions/validation.md](conventions/validation.md). Git and
  publishing: [conventions/git-and-commit-policy.md](conventions/git-and-commit-policy.md).
"""

HYBRID_TEACH_SECTION = """
## Hosted teach workspace

This project also hosts a `bc-teach` learning workspace inside `.bc-agent/`. Read
[references/teach-skill.md](references/teach-skill.md) before using `bc-teach`: it is the
explicit adapter for the host's learning paths. `bc-teach` owns the mapped pedagogy,
evidence and review state. There is one glossary: `docs/glossary.md`,
shared with the project. `bc-teach` adds and refines the terms the learner needs there and
does not remove or redefine project terms without asking.
Host search-first is for knowledge and learning-record retrieval. Teach may directly read
mapped known mission/review/notes state and the shared catalog/recent history for session
bookkeeping. Do not create a second `learning/sessions/` directory or migrate a standalone
teach workspace.

The read path below applies to teach knowledge pages and learning records under `.bc-agent/`.
Project orientation is the "Where things go" table above, not `index.md`; `index.md`
catalogs only the teach workspace.

"""

VISIBLE_MAP = """# Context Map

Choose the smallest set of pages for the task. Link only targets that resolve inside this vault
(`.bc-agent/`); name files outside it in inline code, relative to the repository root.

## Always useful

- [AGENTS.md](AGENTS.md)
- [references/commands.md](references/commands.md)
- [conventions/validation.md](conventions/validation.md)

## Planning and workflow

- [templates/work-item.md](templates/work-item.md)
- [conventions/architecture-runway.md](conventions/architecture-runway.md)
- [references/agent-skills.md](references/agent-skills.md)
- [conventions/git-and-commit-policy.md](conventions/git-and-commit-policy.md)
- [log.md](log.md)

## Decisions and layout

- [templates/adr.md](templates/adr.md)
- [conventions/file-layout.md](conventions/file-layout.md)
__OPS_MAP__
## Outside this folder

Work items are in `work/` (ideas in `work/0-ideas.md`), decision records in
`docs/decisions/`, investigations in `docs/research/`, and vocabulary in `docs/glossary.md`.
The "Where things go" table in `AGENTS.md` is the full list.

Design, UI or CLI wording work (a control, a screen, a message, a design decision) starts at `docs/design/README.md`.

Work on a speed, size, memory or structure limit, or a check that protects one, starts at `docs/guardrails/README.md`.
"""

VISIBLE_FILE_LAYOUT = """# File Layout

Where project knowledge and work items go: the "Where things go" table in
[AGENTS.md](../AGENTS.md).

> **TODO:** record the real source and build paths once known.

## Agent guidance

- Confirm source/build relationships before editing generated-looking files.
- The `work/` status folders keep their `.gitkeep` file permanently. Why: git drops an
  empty folder, and every stage must stay visible even when it holds no items.
"""

WORK_ITEM = """# <title>

Why: <the problem or goal, in one or two sentences>
Done when: <the observable outcome that means this is finished>
Stage: <one of the stages on the `Stages:` line in .bc-agent/AGENTS.md>
Blocked by: <comma-separated full names, e.g. 012-search-ranking, schema:1000-api after reader upgrade; or "nothing">
Issue: <optional issue number; delete the line when there is none>
Kind: <optional: security, bug, build, architecture, performance, tests, feature, docs, ...; delete the line when unclear>
Needs owner: <optional: what the owner must decide or do, and when; delete the line when nothing, or once it is settled>
Changes UI: <optional: what the user will see change, e.g. new launcher box in the side panel; delete the line when the build changes nothing users see or operate>
Source: <optional: the skill or review that produced this item, e.g. bc-draft-to-ready; delete the line when unknown>
Who else runs this: <for changes to a concept body or other public instructions, name two project kinds unlike this one and what the rule does in each; delete this line for other changes>
Planned: <written by bc-draft-to-ready once it has planned this item, e.g. bc-draft-to-ready 2026-11-24; delete the line until then>
Dependencies: <required before moving to 1-ready/: none new, may add <name> (<why>) (owner's answer, <date>), or the owner's refusal; written by bc-draft-to-ready>
Waiting on owner: <optional: the question that parks this item; delete the line when there is none, and never keep it in 1-ready/>
Replanning: <optional: why the plan is being redone — decides: owner or agent; never kept in 1-ready/; delete the line when there is none>
Rounds: <optional: <n> blocking reviews, <m> replans; added at the first blocking review, counts never reset; delete the line until then>
Plan driver: <optional: the run that launched the planner, or self when none did; written by the planner; delete the line when not known>
Planned by: <optional: <harness> · <model>:<effort>, e.g. pi · anthropic/claude-opus-5-5:low; delete the line until planned>
Weight: <written by bc-draft-to-ready: what the item buys → the form chosen; delete the line until planned>
State model: <written by bc-draft-to-ready: none, <reason a checker can test>; delete the line when the requirements hold a state model table, or until planned>
Build driver: <optional: the run that launched the builder, or self when none did; written when a step lands; delete the line until then>
Built by: <optional: <harness> · <model>:<effort>; written when a step lands; delete the line until then>
Reviewed by: <optional: <harness> · <model>:<effort>; written at review; delete the line until then>

## Steps

- [ ] <first step>

## Outcome

<Filled when the item is finished or dropped: what happened, or why it was dropped.>
"""

IDEAS = """# Ideas

Undecided ideas and observations, one line each, newest at the bottom. An idea that
someone decides to do becomes a numbered work item in `1-drafts/`; delete its line here.

Last reviewed: {date} (0 ideas)
"""

_OLD_WAITING_INTRO = """`Waiting on owner:` parks an item until the owner answers, and `Replanning:` marks a plan being
redone. The Folder column marks both; neither belongs in `1-ready/`."""
_WAITING_INTRO = """`Waiting on owner:` parks an item until the owner's answer is recorded, including an eligible recorded delegation.
`Replanning:` marks a plan being redone. The Folder column marks both; neither belongs in `1-ready/`."""

WORK_README = """# Work

The pipeline of work items. The folder an item sits in is its status:

- [`0-ideas.md`](0-ideas.md): undecided ideas, one line each.
- [`1-shelved/`](1-shelved/): set aside by the owner, outside routine planning and ranking.
- [`1-drafts/`](1-drafts/): decided, not ready to start.
- [`1-ready/`](1-ready/): fully planned, can start when blockers finish.
- [`2-active/`](2-active/): in progress.
- [`3-done/`](3-done/): finished, filed by month.
- [`4-dropped/`](4-dropped/): dropped, filed by month with the reason.

Each open item names its stage on a `Stage:` line and the items it waits for on a `Blocked by:`
line. The table orders local blockers only; check external waits live (see the work-item rules).
It has four tiers: active
items, then open blockers of active work, then ready items with no open draft blocker, then
drafts and ready items waiting on drafts; the owner's
ranking in `order.md`, when present, orders each tier, before `Kind order:`, `Stages:` and the
number (see [.bc-agent/AGENTS.md](../.bc-agent/AGENTS.md#work-items)).
It is generated: run `python3 .bc-agent/scripts/work_index.py` after changing an item or
`order.md`; `--check` fails while it is out of date.
An item in `1-ready/` may be built unattended by `bc-ready-to-done` after its blockers finish.
""" + _WAITING_INTRO + """
Write project-specific notes outside the markers; the script keeps them.

<!-- work-index:start -->
<!-- Generated by `python3 .bc-agent/scripts/work_index.py`; do not edit by hand. -->

| # | Item | Folder | Waits on | Unblocks | Why | Steps |
| --- | --- | --- | --- | --- | --- | --- |

- [Ideas](0-ideas.md): 0, last reviewed {date}
- [Done](3-done/): 0
- [Dropped](4-dropped/): 0
<!-- work-index:end -->
"""

GLOSSARY = """# Glossary

Canonical names for this project's domain concepts: one line each, no implementation
detail. Use these terms in code, issues and docs.

_None captured yet._
"""

HYBRID_INDEX = """# __SLUG__ — teach workspace catalog

Catalog of the hosted `bc-teach` workspace in this folder. `bc-teach` adds its entries here.
Project work, decisions and research are not catalogued here; see the "Where things go"
table in [AGENTS.md](AGENTS.md).

- [Teach host adapter](references/teach-skill.md)
- [Teach resources](references/teach-resources.md)
- [Mission](learning/plan.md)
- [Review queue](learning/review.md)
- [Notes](learning/notes.md)
- [Sources](sources/README.md)
- [Concepts](concepts/README.md)
- [Questions](questions/README.md)
- [Sessions](sessions/README.md)
- [Log](log.md)
"""


DEFAULT_PATH_RULE = """When a skill names a default path for one of these roles (for example `docs/adr/`,
`.bc-agent/project/overview.md` or `.bc-agent/out-of-scope/`), use this table's path for that
role instead. Why: shared skills are written for several layouts, and this table is the
project's own answer."""

# Role lookup for every shared skill: callers say only "resolve <role> from the table"
# plus their own fallback for projects without one.
ROLE_LOOKUP_RULE = """Shared skills name project files by role (glossary, decisions, research, requirements,
ideas, the work folders), not by path. Resolve each role in this table, and follow the Work
items rules below for an item's naming, numbering and template. A role with no row here, or
with `—` as its path, has no home in this project yet: use the skill's own default for it
(for example `docs/glossary.md` for the glossary and `docs/adr/` for decisions). Why: each
project has one table, so a project that keeps something elsewhere changes one place and
every skill follows."""

WORKTREE_NUMBERING_RULE = """- **Only the main checkout creates numbered items.** You are in the main checkout when
  `git rev-parse --path-format=absolute --git-dir` equals
  `git rev-parse --path-format=absolute --git-common-dir`. In a git worktree number nothing,
  even when the owner names the number: add one line to `work/0-ideas.md` for each item you
  would have created, stating the owner's choice and its reason when there is one, and tell
  the user the item is still to be numbered in the main checkout. Do nothing that needs the
  item to exist (such as closing the issue it records) until the item exists. Why: a
  worktree cannot see items another worktree or the uncommitted main checkout created, so it
  would pick a taken number; and with only an ideas line, a decision's reason can be lost.
  When contributors work in separate clones, each clone's main checkout can use its next
  local number provisionally. Confirm the number at merge against the combined work tree;
  if it collides, give the later item the next free number as described below."""

VISIBLE_OPS_KEEP_CURRENT = """| Check the state of a real system | Update its page under `docs/components/` from [templates/component.md](templates/component.md). |
| Record a finding | Write it under `docs/research/` from [templates/finding.md](templates/finding.md). |
"""

# The project's design framework entry page: current truth only, no fixed page list.
# Its generic method lives in the bc-design skill's design-framework.md.
DESIGN_README = """# Design

This folder says how this product looks and behaves **now**. Agents and people
read it before adding or changing anything a user sees or operates. The
generic method behind it is `design-framework.md` in the `bc-design` skill.

<!-- Optional: if the project has a page for its screenshot and review conventions, link it here. -->

## Current truth vs decision log

- These pages state current behaviour only: one fact per line, no history.
- Why something is so lives in the project's decision log. Link the decision
  number; do not copy its text.
- A page line becomes true in the same commit as the code that makes it true.
  A decision may be logged earlier, when it is made.

## Where a rule lives

| If two people could... | It belongs in |
|---|---|
| disagree about it (taste, wording, trade-off) | a page here, stating the current choice, whoever made it |
| only differ by mistake (a value, a look, a part) | shared code or a design token |
| break it without noticing, and it can be found by text search | a check in the project's test suites, with a message naming the part and the page line |
| only see it on screen (alignment, matching neighbours) | the screenshot review |

## Before adding or restyling a control

Name the existing part you are reusing for that kind of control. If the
change needs something new (a colour, size, icon, wording or control kind),
pick the closest fit to the existing look, define it once as a token or shared
part, use it only from there, and record it on a page here in the same commit,
marked as the agent's choice the owner may change. Ask the owner only to
contradict a recorded decision, to remove something users rely on,
or any case listed under **Stricter ask-cases**; never for taste calls.

## Stricter ask-cases

<!-- Optional: one line per extra case where this project wants the owner asked. -->

## Pages

<!-- Add one line per page as the project grows: `page.md`: the question it answers. -->

(none yet)

## Checks

<!-- List each design check: file, what it rejects, and how exceptions are marked. -->

(none yet)
"""

# The project's guardrails page: its limits and checks, current values only.
# Its generic method lives in the bc-performance-guardrails skill; no measuring script is scaffolded.
GUARDRAILS_README = """# Guardrails

This page lists the limits this project must stay within: how fast, how small,
how lean and how well-structured it is. Every limit has a check in
`scripts/gate` that fails when a change breaks it. Agents read this page before
changing anything that could make the project slower, bigger or more tangled.
The generic method behind it is the `bc-performance-guardrails` skill.

Design-consistency checks live on the design page, `docs/design/README.md`,
not here.

## Who chooses a limit

- Agents set limits themselves and mark each one as the agent's choice; the
  owner may change any of them.
- A limit marked as the owner's choice is never loosened to make a check pass.
  Fix the change instead, or ask the owner.
- A page line lands in the same commit as the check that enforces it.

## Where a rule lives

| Kind of check | What it does | Use it when |
|---|---|---|
| static | reads the source or settings without running anything | the problem shows in the code (a banned call, a forbidden import) |
| artifact | measures a built output without running the program | the problem is size (download size, number of dependencies) |
| dynamic | runs the program and measures | only running shows it (startup time, time per frame, memory) |

Use the cheapest kind that reliably catches the problem.

## How to measure

- With no limit yet, measure today's value with repeated runs, and set the
  limit at today's value plus an allowance for run-to-run noise. Anything worse
  fails; this is a ratchet.
- After a verified improvement, tighten the limit in the same commit.
- Write down the command and input used, so the next measurement matches.

## Targets

<!-- One line per user-facing target: measure, limit, published source, who chose it. -->

(none yet)

## Budgets

<!-- One line per measured limit: measure, limit, source (date, runs, median, allowance), who chose it. -->

(none yet)

## Checks

<!-- One line per check: file, what it rejects or measures, the target or budget it enforces. -->

(none yet)
"""

VISIBLE_OPS_MAP = """
## Operations

- [templates/component.md](templates/component.md)
- [templates/finding.md](templates/finding.md)
"""

VISIBLE_TEACH_MAP = """
## Hosted teach workspace

- [references/teach-skill.md](references/teach-skill.md)
- [index.md](index.md)
"""


def _guarded(text: str, replacements: tuple[tuple[str, str], ...], name: str) -> str:
    for old, new in replacements:
        if old not in text:
            raise RuntimeError(f"{name} text changed; update replacement {old!r}")
        text = text.replace(old, new)
    return text


def _visible_log() -> str:
    return _guarded(LOG, (
        ("""- Scaffolded the project agent workspace (root `AGENTS.md` + `.bc-agent/` vault) with
  `bc-setup-project`. Ready for the grill → issues → drain workflow. Validation/file-layout
  stubs still TODO.""", """- Scaffolded the project agent workspace with `bc-setup-project`: root `AGENTS.md`,
  `docs/glossary.md`, `work/`, `docs/` and the `.bc-agent/` mechanics. Ready for the
  grill → issues → drain workflow. Validation/file-layout stubs still TODO."""),
    ), "LOG")


def _visible_agent_skills() -> str:
    return _guarded(AGENT_SKILLS, (
        ("`bc-codebase-docs` — README / existing `docs/` / JSDoc only; not this vault.",
         "`bc-codebase-docs` — README files, other `docs/` pages and JSDoc; not `.bc-agent/` and not the paths named in the \"Where things go\" table in `.bc-agent/AGENTS.md`, which are records."),
        ("- Wiki maintenance: `/bc-wiki-maintain` — compute vault health, find index/search drift, and promote durable log entries without silently resolving contradictions.\n",
         ""),
        ("In code/hybrid wikis, run", "Run"),
    ), "AGENT_SKILLS")


def _visible_runway() -> str:
    replacements = (
        ("For code/hybrid wikis, this page", "This page"),
        ("-- .bc-agent |", "-- docs/research |"),
        ("-- .bc-agent/project .bc-agent/tasks", "-- docs work"),
        ("normal project\nwiki location", "dated folder under\n`docs/research/`"),
        ("\n\nThe `review_tip` lookup is deliberately",
         "\n\nThe snippet uses the default paths. If this project's \"Where things go\" table in\n"
         "`.bc-agent/AGENTS.md` names other paths, substitute the research and work paths from the\n"
         "\"Where things go\" table for `docs/research` and `docs work` before running it; otherwise\n"
         "the count misses the project's real planning surfaces.\n\nThe `review_tip` lookup is deliberately"),
    )
    return _guarded(ARCHITECTURE_RUNWAY, replacements, "architecture runway")


GITHUB_ACTIONS_CONFIG = (".github/workflows/*.yml", ".github/workflows/*.yaml")
OTHER_CI_CONFIG = (
    ".gitlab-ci.yml", ".circleci/config.yml", "azure-pipelines.yml", "Jenkinsfile",
    ".travis.yml", "appveyor.yml", ".appveyor.yml", "bitbucket-pipelines.yml", "cloudbuild.yaml",
    ".buildkite/*.yml", ".buildkite/*.yaml", ".drone.yml", ".woodpecker.yml",
    ".woodpecker/*.yml", ".woodpecker/*.yaml", ".gitea/workflows/*.yml",
    ".gitea/workflows/*.yaml", ".forgejo/workflows/*.yml", ".forgejo/workflows/*.yaml",
)


def _has_ci_config(root: Path, patterns: tuple[str, ...]) -> bool:
    return any(path.is_file() for pattern in patterns for path in root.glob(pattern))


def visible_targets(root: Path, slug: str, date: str, archetype: str, *,
                    add_github_actions: bool = False) -> list[tuple[Path, str, bool]]:
    """Scaffold targets for archetypes that use the visible layout."""
    has_ops = archetype in {"ops", "hybrid"}
    glossary = "glossary.md" if (root / "glossary.md").is_file() else "docs/glossary.md"
    agents = (VISIBLE_AGENTS.replace("__TABLE__", where_things_go_table(archetype))
              .replace("__DEFAULT_PATH_RULE__", DEFAULT_PATH_RULE)
              .replace("__WORKTREE_NUMBERING_RULE__", WORKTREE_NUMBERING_RULE)
              .replace("__OPS_KEEP_CURRENT__", VISIBLE_OPS_KEEP_CURRENT if has_ops else ""))
    map_text = VISIBLE_MAP.replace("__OPS_MAP__", VISIBLE_OPS_MAP if has_ops else "")
    if archetype == "hybrid":
        map_text += VISIBLE_TEACH_MAP
    vault_files_: dict[str, str] = {
        "AGENTS.md": agents,
        ".gitignore": AGENT_GITIGNORE,
        "map.md": map_text,
        "log.md": _visible_log(),
        "conventions/validation.md": VISIBLE_VALIDATION,
        "conventions/file-layout.md": VISIBLE_FILE_LAYOUT,
        "conventions/architecture-runway.md": _visible_runway(),
        "conventions/git-and-commit-policy.md": GIT_POLICY,
        "references/commands.md": ref_stub(
            "Commands", "Recurring project commands. **TODO:** fill as discovered.\n\n_None yet._"),
        "references/agent-skills.md": _visible_agent_skills(),
        "templates/adr.md": TPL_ADR + "\n<!-- Save as `docs/decisions/NNNN-<slug>.md`. -->\n",
        "templates/work-item.md": WORK_ITEM,
        "scripts/work_index.py": WORK_INDEX_SCRIPT.read_text(),
        "scripts/work_index_pre_commit.py": WORK_INDEX_HOOK.read_text(),
    }
    vault = root / ".bc-agent"
    has_work_layout = (root / "work/1-drafts").is_dir() and (root / "work/1-ready").is_dir()
    # Absence in an established work layout opts out; re-scaffolding must not undo it.
    if not has_work_layout or (vault / "scripts/work_spent.py").exists():
        vault_files_["scripts/work_spent.py"] = WORK_SPENT_SCRIPT.read_text()
    root_files: dict[str, str] = {
        ".gitignore": "/.ideas-review-reminder\n",
        glossary: GLOSSARY,
        "work/0-ideas.md": IDEAS.format(date=date),
        "work/README.md": WORK_README.format(date=date),
        **{f"work/{stage}/.gitkeep": "" for stage in WORK_STATUS_FOLDERS},
        "docs/decisions/.gitkeep": "",
        "docs/research/.gitkeep": "",
        "docs/design/README.md": DESIGN_README,
        "docs/guardrails/README.md": GUARDRAILS_README,
        "scripts/gate": GATE_SCRIPT,
    }
    if has_ops:
        ops = archetype_files("ops")
        root_files["docs/components/README.md"] = ops["components/README.md"]
        for name in ("component", "finding"):
            vault_files_[f"templates/{name}.md"] = ops[f"templates/{name}.md"]
    if archetype == "hybrid":
        # Exactly the paths the hosted teach adapter maps; nothing else from the vault.
        vault_files_.update(
            {path: text for path, text in archetype_files("learning").items() if path != "archetype.md"})
        vault_files_.update(
            {path: text for path, text in archetype_files("hybrid").items() if path.startswith("concepts/")})
        vault_files_["references/teach-skill.md"] = (
            TEACH_ADAPTER_HYBRID_LEGACY if glossary == "glossary.md" else TEACH_ADAPTER_HYBRID)
        vault_files_["index.md"] = HYBRID_INDEX
        vault_files_["AGENTS.md"] = (agents + HYBRID_TEACH_SECTION + CANONICAL_VAULT_READ_PATH
                                     + VAULT_LOOKUP_VERIFICATION)
    github_actions = add_github_actions or _has_ci_config(root, GITHUB_ACTIONS_CONFIG)
    if github_actions:
        root_files[".github/workflows/gate.yml"] = CI_WORKFLOW
    has_ci = github_actions or _has_ci_config(root, OTHER_CI_CONFIG)
    root_agents = VISIBLE_ROOT.replace("__CI_LANDING_RULE__", CI_LANDING_RULE if has_ci else "")
    if glossary == "glossary.md":
        root_agents = root_agents.replace("docs/glossary.md", glossary)
        for path in ("AGENTS.md", "map.md", "log.md"):
            vault_files_[path] = vault_files_[path].replace("docs/glossary.md", glossary)
    vault_files_["AGENTS.md"] = vault_files_["AGENTS.md"].replace("__ROLE_LOOKUP_RULE__", ROLE_LOOKUP_RULE)
    result = [(root / "AGENTS.md", render(root_agents, slug, date), True)]
    result += [(vault / path, render(text, slug, date), False) for path, text in vault_files_.items()]
    result += [(root / path, render(text, slug, date), False) for path, text in root_files.items()]
    return result


def targets(root: Path, slug: str, date: str, archetype: str = "code", *,
            add_github_actions: bool = False) -> list[tuple[Path, str, bool]]:
    """Every file the scaffold owns: (destination, rendered content, is_root_AGENTS)."""
    if archetype in VISIBLE_ARCHETYPES:
        return visible_targets(root, slug, date, archetype, add_github_actions=add_github_actions)
    vault = root / ".bc-agent"
    out: list[tuple[Path, str, bool]] = [(root / "AGENTS.md", render(ROOT_AGENTS, slug, date), True)]
    for relpath, text in vault_files(archetype).items():
        out.append((vault / relpath, render(text, slug, date), False))
    out.append((vault / "research" / "README.md", render(RESEARCH_README, slug, date), False))
    out.append((vault / "out-of-scope" / ".gitkeep", "", False))
    out.append((vault / "scratch" / ".gitkeep", "", False))
    return out


def _contains(path: Path, needle: str) -> bool:
    try:
        return needle in path.read_text(errors="ignore")
    except OSError:
        return False


def _has_line(path: Path, line: str) -> bool:
    try:
        return line in path.read_text(errors="ignore").splitlines()
    except OSError:
        return False


def _teach_notes(root: Path) -> list[str]:
    """Hints about an existing teach adapter or standalone teach state."""
    vault = root / ".bc-agent"
    notes: list[str] = []
    adapter = vault / "references" / "teach-skill.md"
    if adapter.exists():
        try:
            adapter_text = adapter.read_text(encoding="utf-8")
        except OSError:
            adapter_text = ""
        if not is_valid_teach_adapter(adapter_text):
            notes.append(
                "existing references/teach-skill.md is not the explicit v1 teach adapter "
                "(exact first line plus the complete hosted path map); merge the generated "
                "path map by hand after checking existing state"
            )
    standalone_names = {
        "MISSION.md", "REVIEW.md", "GLOSSARY.md", "RESOURCES.md", "NOTES.md",
        "learning-records", "lessons",
    }
    # Compare exact directory entry names: on a case-insensitive filesystem a hybrid
    # project's legacy root `glossary.md` would otherwise answer to `GLOSSARY.md`.
    try:
        root_names = {entry.name for entry in root.iterdir()}
    except OSError:
        root_names = set()
    if standalone_names & root_names:
        notes.append(
            "standalone teach state exists outside .bc-agent; do not migrate or copy it "
            "automatically — preserve it and ask the user before choosing between competing homes"
        )
    return notes


EARLIER_LAYOUT_PATHS = (
    "tasks", "decisions", "research", "scratch", "out-of-scope", "home.md",
    "components", "findings", "open-questions", "plans",
    "conventions/planning-workflow.md", "templates/plan.md", "project", "index.md",
)


def earlier_layout_paths(root: Path, archetype: str) -> list[str]:
    """Paths under .bc-agent/ that belong to the earlier vault layout.

    Hybrid legitimately generates `index.md` as its teach catalog, so that is not
    counted for hybrid.
    """
    own = {"index.md"} if archetype == "hybrid" else set()
    vault = root / ".bc-agent"
    return sorted(name for name in EARLIER_LAYOUT_PATHS
                  if name not in own and (vault / name).exists())


def _inside_vault_map_bullet(root: Path, line: str) -> bool:
    """True for an inline-code map bullet whose target is an existing file inside .bc-agent/.

    A bullet naming a path outside the vault (relative to the repository root, as the
    map tells agents to write it) is not a missing link, even before that path exists:
    some project files are created on first need.
    """
    if not line.startswith("- `"):
        return False
    target = line[3:].split("`", 1)[0]
    if not target or target.startswith("../"):
        return False
    return (root / ".bc-agent" / target).is_file()


ENTRY_REVIEW = "Review the indexed carry-on rules in both instruction files (see MIGRATIONS.md#indexed-work-entry)"


def upgrade_notes(root: Path, archetype: str) -> list[str]:
    """Manual merge hints for existing files that were intentionally left untouched."""
    vault = root / ".bc-agent"
    notes: list[str] = []
    migrations = Path(__file__).resolve().with_name("MIGRATIONS.md")
    root_agents = root / "AGENTS.md"
    if root_agents.exists() and not _contains(root_agents, "**Session handoffs first.**"):
        notes.append("root `AGENTS.md` has no **Session handoffs first** line, so a fresh session does not "
                     f"look for waiting session handoffs (see {migrations}#session-handoffs)")
    agent_gitignore = vault / ".gitignore"
    if agent_gitignore.is_file() and not _has_line(agent_gitignore, "handoffs/"):
        notes.append("`.bc-agent/.gitignore` has no `handoffs/` line, so git may pick up private session "
                     f"handoffs (see {migrations}#session-handoffs)")
    if archetype in VISIBLE_ARCHETYPES:
        if any(path.is_file() and not _contains(path, "work-entry.md")
               for path in (root_agents, vault / "AGENTS.md")):
            notes.append(ENTRY_REVIEW)
        gitignore = root / ".gitignore"
        if gitignore.is_file() and not _has_line(gitignore, "/.ideas-review-reminder"):
            notes.append(f"Add `/.ideas-review-reminder` to `.gitignore` if missing (see {migrations}#ideas-review-reminders)")
        map_path = vault / "map.md"
        if map_path.exists() and any(
                _inside_vault_map_bullet(root, line)
                for line in map_path.read_text(errors="ignore").splitlines()):
            notes.append("`.bc-agent/map.md` should use real Markdown links for in-vault targets")
        if map_path.exists() and "`docs/design/README.md`" not in map_path.read_text(errors="ignore"):
            notes.append("`.bc-agent/map.md` has no line routing design, UI or CLI wording work to "
                         f"`docs/design/README.md` (see {migrations}#design-readme)")
        if map_path.exists() and "`docs/guardrails/README.md`" not in map_path.read_text(errors="ignore"):
            notes.append("`.bc-agent/map.md` has no line routing speed, size, memory or structure limit "
                         f"work to `docs/guardrails/README.md` (see {migrations}#guardrails-readme)")
        legacy = earlier_layout_paths(root, archetype)
        if legacy:
            notes.append(
                "earlier-layout paths exist under .bc-agent (" + ", ".join(legacy) + "); "
                "they were left in place and nothing was moved — migrating them to the visible "
                f"layout is a separate, explicit step (see {migrations})")
        agents_path = vault / "AGENTS.md"
        if agents_path.exists() and not re.search(r"^Stages:", agents_path.read_text(errors="ignore"), re.M):
            notes.append(f"`.bc-agent/AGENTS.md` has no `Stages:` line; work_index.py falls back to now, next, later, unscheduled (see {migrations}#work-index).")
        try:
            roles = parse_where_things_go(agents_path.read_text(errors="ignore")) if agents_path.exists() else {}
        except ValueError:
            roles = {}
        if agents_path.exists() and not roles:
            notes.append("`.bc-agent/AGENTS.md` has no \"Where things go\" table; skills cannot look paths up until it is added")
        work_index = vault / "scripts/work_index.py"
        if (roles and "work-shelved" not in roles) or (work_index.is_file() and b"1-shelved" not in work_index.read_bytes()):
            notes.append(f"Refresh the index and work-shelved role before shelving (see {migrations}#shelved-work).")
        if work_index.is_file() and (b"external_dependencies_complete" not in work_index.read_bytes()
                or (agents_path.is_file() and "external_dependencies_complete" not in agents_path.read_text(errors="ignore"))):
            notes.append(f"Before declaring cross-project blockers, upgrade the reader and work-item rules (see {migrations}#cross-project-blockers).")
        work_index_hook = vault / "scripts/work_index_pre_commit.py"
        if work_index.is_file() and (work_index.read_bytes() != WORK_INDEX_SCRIPT.read_bytes()
                or not work_index_hook.is_file() or work_index_hook.read_bytes() != WORK_INDEX_HOOK.read_bytes()
                or (agents_path.is_file() and "A malformed closure never goes into a commit" not in agents_path.read_text(errors="ignore"))):
            notes.append("Check the work-index scripts and closure rules against the scaffold; diff/merge drift, "
                         "repair the archives, regenerate the index and review optional hook activation "
                         f"(see {migrations}#closed-work-items-and-pre-commit).")
        work_readme = root / "work/README.md"
        if work_readme.exists() and "<!-- work-index:start -->" not in work_readme.read_text(errors="ignore"):
            notes.append("work/README.md has no work-index markers.")
        if archetype == "hybrid":
            notes.extend(_teach_notes(root))
        return notes

    # This contract applies to every archetype. Keep it outside the code/hybrid
    # gate below so learning and knowledge vaults receive the same migration hint.
    read_path_checks = [
        (root / "AGENTS.md", "1. `.bc-agent/AGENTS.md`",
         "root AGENTS.md should make `.bc-agent/AGENTS.md` the first read and defer vault retrieval to its canonical search-first path"),
        (vault / "AGENTS.md", "<!-- BEGIN canonical vault read path -->",
         "`.bc-agent/AGENTS.md` should include the canonical search-first vault read path block from `bc-wiki-maintain`"),
        (vault / "map.md", "- [project/overview.md](project/overview.md)",
         "`.bc-agent/map.md` should use real Markdown links for in-vault targets so `bc-wiki-maintain` can validate its graph edges"),
    ]
    for path, needle, message in read_path_checks:
        if path.exists() and not _contains(path, needle):
            notes.append(message)
    if _contains(vault / "tasks/active.md", "## Temporary handoff notes"):
        notes.append("`.bc-agent/tasks/active.md` still keeps its own handoff notes; replace that section with "
                     f"the pointer to the session-handoff store (see {migrations}#session-handoffs)")

    if archetype in {"learning", "hybrid"}:
        notes.extend(_teach_notes(root))

    # These existing upgrade hints depend on the code/hybrid architecture
    # overlay and remain scoped to those archetypes.
    if archetype not in {"code", "hybrid"}:
        return notes

    checks = [
        (root / "AGENTS.md", "architecture-runway.md",
         "root AGENTS.md should point coding/planning requests at `.bc-agent/conventions/architecture-runway.md` for the optional `/bc-improve-codebase-architecture` nudge"),
        (vault / "AGENTS.md", "architecture-runway.md",
         "`.bc-agent/AGENTS.md` should mention the architecture-runway cadence in its planning-intent/update triggers"),
        (vault / "references" / "agent-skills.md", "architecture-runway.md",
         "`references/agent-skills.md` should tell agents to check the architecture-runway cadence when `/bc-improve-codebase-architecture` is relevant"),
        (vault / "index.md", "architecture-runway.md",
         "`index.md` should link to `conventions/architecture-runway.md`"),
        (root / "AGENTS.md", "bc-codebase-docs",
         "root AGENTS.md should point source-tree README/docs/JSDoc at `bc-codebase-docs` and keep that skill off `.bc-agent/`"),
        (vault / "references" / "agent-skills.md", "bc-codebase-docs",
         "`references/agent-skills.md` should list `bc-codebase-docs` for source-tree docs, not the vault"),
        (vault / "references" / "agent-skills.md", "bc-wiki-maintain",
         "`references/agent-skills.md` should list `/bc-wiki-maintain` as the canonical project-vault maintenance skill"),
    ]
    for path, needle, message in checks:
        if path.exists() and not _contains(path, needle):
            notes.append(message)
    return notes


def _preflight_targets(root: Path, planned: list[tuple[Path, str, bool]]) -> bool:
    """Reject path-type collisions before the additive scaffold writes anything."""
    for destination, _content, _is_root in planned:
        try:
            relative = destination.relative_to(root)
        except ValueError:
            print(f"ERROR: scaffold target is outside root: {destination}")
            return False

        parent = root
        for component in relative.parts[:-1]:
            parent /= component
            if parent.exists() and not parent.is_dir():
                print(f"ERROR: cannot create {destination}: parent is not a directory: {parent}")
                return False
        if destination.exists() and not destination.is_file():
            print(f"ERROR: scaffold target is not a regular file: {destination}")
            return False
    return True

# --- migrate mode: earlier `.bc-agent/` vault layout -> visible layout ----------------

RULE_WORK = ("only work still open becomes numbered work items in `work/` (main checkout, next free "
             "number); finished lists are kept unchanged as one dated record under the research role")
RULE_IDEAS = "meaningful lines move to the ideas file `work/0-ideas.md`"
RULE_DRAFTS = "drafts go inside their parent work item's folder as evidence"
RULE_OVERVIEW = "glossary terms move to the glossary role (`docs/glossary.md` by default); the rest is split by role"
RULE_PRD = ("project-level -> `docs/PRD.md`; feature-level -> the work item's `requirements.md`")
RULE_FINDINGS = "-> research role (`docs/research/`) as dated folders; take the date from git history"
RULE_QUESTIONS = ("blocking -> a step in its work item; standalone -> a planned item with the answer in "
                  "research; minor -> a line in the ideas file")
RULE_DELETE_CHECKED = "delete after checking for unique content"
RULE_UNRECOGNISED = "unrecognised; decide by hand"
RULE_GENERATED_EDITED = ("differs from the generated version; carry unique local guidance into "
                         "conventions or the work-item template, then delete")
RULE_CLASH = "another file would land at {dest}; rename one by hand, then move both"
RULE_ALREADY_THERE = "an identical copy already exists at {dest}; delete this one after checking links"
RULE_OLD_AGENTS = ("replaced by the generated version; diff the old one (`git show HEAD:.bc-agent/AGENTS.md`, "
                   "recoverable from git history) and carry project-specific rules into the new file")

# Earlier-layout vault folders whose files move unchanged; components only where the archetype has them.
_MIGRATE_MOVERS = {"decisions": "docs/decisions", "research": "docs/research"}
_MIGRATE_OPS_MOVERS = {"components": "docs/components"}
# Before setup used installed skills, the planning page linked to a checkout.
_MIGRATE_GENERATED = {
    "conventions/planning-workflow.md": (
        PLANNING_WORKFLOW,
        PLANNING_WORKFLOW.replace("`docs/adr/` files.",
                                  "`docs/adr/` files. See `$AGENT_CONCEPTS/docs/guides/pipeline.md` for the loop."),  # standalone-allow: recognizes old pages
    ),
    "templates/plan.md": (TPL_PLAN,),
}


def _git(root: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True)


def _matches_generated(text: str, template: str, slug: str) -> bool:
    """True when text equals the template rendered for this slug with any ISO date."""
    pattern = re.escape(template.replace(SLUG, slug)).replace(re.escape(DATE), r"\d{4}-\d{2}-\d{2}")
    return re.fullmatch(pattern, text) is not None


def _measure(root: Path, path: str, files: list[str]) -> str:
    if len(files) == 1 and files[0] == path:
        try:
            return f"{len((root / path).read_text(errors='ignore').splitlines())} lines"
        except OSError:
            return "unreadable"
    return f"{len(files)} files"


class MigrationPlan:
    def __init__(self) -> None:
        self.moves: list[tuple[str, str]] = []
        self.creates: list[tuple[str, str]] = []
        self.replaces: list[tuple[str, str]] = []
        self.deletes: list[str] = []
        self.kept: list[str] = []
        self.judgment: list[tuple[str, str, str]] = []
        self.refusals: list[str] = []
        self.link_edits: dict[str, str] = {}  # new path -> rewritten text
        self.link_count = 0
        self.link_files: set[str] = set()  # new paths of files with a rewritten Markdown link
        self.unresolved: list[str] = []
        self.wikilink_count = 0
        self.wikilink_files: set[str] = set()  # new paths of files with a rewritten wikilink
        self.ambiguous_wikilinks: list[str] = []  # file:line of bare names matching several files
        self.stay_wikilinks: list[str] = []  # file:line in a moved file naming a file that stays
        self.other_refs: list[str] = []


_INLINE_LINK = re.compile(r"(\]\()(<[^>\n]*>|[^)\s]+)")
_REF_DEFINITION = re.compile(r"^( {0,3}\[[^\]\n]+\]:[ \t]+)(<[^>\n]*>|\S+)")
_FENCE = re.compile(r"^ {0,3}(`{3,}|~{3,})")
_INLINE_CODE = re.compile(r"(`+)[^`\n]*?\1")
_WIKILINK = re.compile(r"(!?)\[\[([^\[\]\n]+)\]\]")
_URL_SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")


def _map_moved(path: str, file_moves: dict[str, str], dir_moves: dict[str, str]) -> str:
    if path in file_moves:
        return file_moves[path]
    for old_dir, new_dir in dir_moves.items():
        if path == old_dir or path.startswith(old_dir + "/"):
            return new_dir + path[len(old_dir):]
    return path


def _rewrite_target(root: Path, target: str, old_file: str, new_file: str,
                    file_moves: dict[str, str], dir_moves: dict[str, str]) -> str | None:
    """New link text for target, the same text when unchanged, or None when it does not resolve."""
    bracketed = target.startswith("<") and target.endswith(">")
    raw = target[1:-1] if bracketed else target
    if not raw or raw.startswith(("#", "/")) or _URL_SCHEME.match(raw):
        return target
    cut = min((i for i in (raw.find("#"), raw.find("?")) if i >= 0), default=len(raw))
    path_part, suffix = raw[:cut], raw[cut:]
    if not path_part:
        return target
    resolved = os.path.normpath(os.path.join(os.path.dirname(old_file), urllib.parse.unquote(path_part)))
    if resolved.startswith("..") or not (root / resolved).exists():
        return None
    new_target = _map_moved(resolved.replace(os.sep, "/"), file_moves, dir_moves)
    if new_target == resolved and new_file == old_file:
        return target
    new_rel = os.path.relpath(new_target, os.path.dirname(new_file) or ".").replace(os.sep, "/")
    if path_part.endswith("/") and not new_rel.endswith("/"):
        new_rel += "/"
    if os.path.normpath(new_rel) == os.path.normpath(urllib.parse.unquote(path_part)):
        return target
    if "%" in path_part:
        new_rel = urllib.parse.quote(new_rel, safe="/")
    new_raw = new_rel + suffix
    return f"<{new_raw}>" if bracketed else new_raw


def _heading_anchor(heading: str) -> str:
    """GitHub-style anchor: lower-case, punctuation other than - and _ dropped, spaces to hyphens."""
    return re.sub(r"[^\w\- ]", "", heading.strip().lower()).replace(" ", "-")


def _wikilink_matches(target: str, by_name: dict[str, list[str]]) -> list[str]:
    """Tracked files an Obsidian wikilink target names: by basename, or by path suffix for a path form."""
    target = target.strip().lower()
    name = target.rsplit("/", 1)[-1]
    found = by_name.get(name, []) + by_name.get(name + ".md", [])
    if "/" in target:
        found = [p for p in found if ("/" + p.lower()).endswith("/" + target)
                 or ("/" + p.lower()).endswith("/" + target + ".md")]
    return sorted(set(found))


def _rewrite_wikilinks(line: str, location: str, new_file: str, moved_file: bool, by_name: dict[str, list[str]],
                       file_moves: dict[str, str], plan: MigrationPlan) -> tuple[str, int]:
    """Replace wikilinks naming a moved file with relative Markdown links; report the ones left."""
    code = [m.span() for m in _INLINE_CODE.finditer(line)]
    count = 0
    for match in reversed(list(_WIKILINK.finditer(line))):
        if any(a <= match.start() < b for a, b in code):
            continue
        embed, inner = match.group(1), match.group(2)
        target, _bar, label = inner.partition("|")
        target, _hash, heading = target.rstrip("\\").partition("#")
        if not target.strip():
            continue
        found = _wikilink_matches(target, by_name)
        if not any(p in file_moves for p in found):
            if moved_file and found:
                plan.stay_wikilinks.append(location)
            continue
        if len(found) > 1:
            plan.ambiguous_wikilinks.append(location)
            continue
        old = found[0]
        rel = os.path.relpath(file_moves[old], os.path.dirname(new_file) or ".").replace(os.sep, "/")
        if any(c in rel for c in " ()<>"):
            rel = f"<{rel}>"
        is_markdown = old.lower().endswith(".md")
        if heading and is_markdown:
            rel = rel[:-1] + f"#{_heading_anchor(heading)}>" if rel.startswith("<") \
                else rel + f"#{_heading_anchor(heading)}"
        if embed and not is_markdown:
            new = f"![{label.strip()}]({rel})"
        else:
            new = f"[{label.strip() or target.strip()}]({rel})"
        line = line[:match.start()] + new + line[match.end():]
        count += 1
    return line, count


def _plan_links(root: Path, tracked: list[str], plan: MigrationPlan, dir_moves: dict[str, str],
                *, wikilinks: bool = True) -> None:
    file_moves = dict(plan.moves)
    # Obsidian resolves a wikilink by bare file name anywhere, or by path suffix.
    by_name: dict[str, list[str]] = {}
    for path in tracked:
        by_name.setdefault(path.rsplit("/", 1)[-1].lower(), []).append(path)
    for old_file in (p for p in tracked if p.endswith(".md")):
        new_file = file_moves.get(old_file, old_file)
        try:
            text = (root / old_file).read_text()
        except (OSError, UnicodeDecodeError):
            continue
        lines = text.split("\n")
        changed = False
        fence: str | None = None
        for number, line in enumerate(lines, 1):
            opener = _FENCE.match(line)
            if fence:
                if opener and opener.group(1)[0] == fence[0] and len(opener.group(1)) >= len(fence):
                    fence = None
                continue
            if opener:
                fence = opener.group(1)
                continue
            code = [m.span() for m in _INLINE_CODE.finditer(line)]
            spans = [(m.start(2), m.end(2)) for m in _INLINE_LINK.finditer(line)]
            ref = _REF_DEFINITION.match(line)
            if ref:
                spans.append((ref.start(2), ref.end(2)))
            for start, end in sorted(spans, reverse=True):
                if any(a <= start < b for a, b in code):
                    continue
                target = line[start:end]
                new = _rewrite_target(root, target, old_file, new_file, file_moves, dir_moves)
                if new is None:
                    plan.unresolved.append(f"{old_file}:{number}")
                elif new != target:
                    line = line[:start] + new + line[end:]
                    plan.link_count += 1
                    plan.link_files.add(new_file)
                    changed = True
            if not wikilinks:
                lines[number - 1] = line
                continue
            # After the Markdown links, so a link this produces is not rewritten a second time.
            line, wiki = _rewrite_wikilinks(line, f"{old_file}:{number}", new_file, old_file in file_moves,
                                            by_name, file_moves, plan)
            if wiki:
                plan.wikilink_count += wiki
                plan.wikilink_files.add(new_file)
                changed = True
            lines[number - 1] = line
        if changed:
            plan.link_edits[new_file] = "\n".join(lines)


def _plan_other_references(root: Path, plan: MigrationPlan, sources: list[str]) -> None:
    needles = sorted({old for old, _new in plan.moves} | {s + "/" for s in sources})
    if not needles:
        return
    args = ["grep", "-n", "-I", "-F"]
    for needle in needles:
        args += ["-e", needle]
    found = _git(root, *args, "--", ".", ":(exclude)*.md")
    for line in found.stdout.splitlines():
        location, _, text = line.partition(":")
        number, _, text = text.partition(":")
        plan.other_refs.append(f"{location}:{number}: {text.strip()[:100]}")


def plan_migration(root: Path, slug: str, date: str, archetype: str, *,
                   add_github_actions: bool = False) -> MigrationPlan:
    """Plan the move of an earlier-layout vault to the visible layout. Writes nothing."""
    plan = MigrationPlan()
    tracked = _git(root, "ls-files", "-z").stdout.split("\0")
    tracked = [p for p in tracked if p]
    vault_prefix = ".bc-agent/"
    movers = dict(_MIGRATE_MOVERS)
    if archetype in {"ops", "hybrid"}:
        movers.update(_MIGRATE_OPS_MOVERS)
    generated = visible_targets(root, slug, date, archetype, add_github_actions=add_github_actions)
    keep_tops = {dest.relative_to(root / ".bc-agent").parts[0]
                 for dest, _c, _r in generated if (root / ".bc-agent") in dest.parents}

    candidates: list[tuple[str, str]] = []  # (old, new)
    source_dirs = {vault_prefix + name: dest for name, dest in movers.items()}
    groups: dict[str, tuple[list[str], str]] = {}

    def judge(path: str, file: str, rule: str) -> None:
        groups.setdefault(path, ([], rule))[0].append(file)

    if any(p.startswith("docs/adr/") for p in tracked):
        source_dirs["docs/adr"] = "docs/decisions"
    for path in tracked:
        if path.startswith(vault_prefix):
            rel = path[len(vault_prefix):]
            top = rel.split("/", 1)[0]
            if top in movers and "/" in rel:
                if rel.endswith("/.gitkeep") or rel == top + "/.gitkeep":
                    plan.deletes.append(path)
                else:
                    candidates.append((path, movers[top] + rel[len(top):]))
            elif top in {"scratch", "out-of-scope"}:
                judge(vault_prefix + top, path, RULE_UNRECOGNISED)
            elif rel in _MIGRATE_GENERATED:
                # Do not discard edits (invalid bytes or line endings) when accepting a second version.
                file = root / path
                text = (file.read_bytes().decode(errors="replace") if rel == "conventions/planning-workflow.md"
                        else file.read_text(errors="ignore"))
                if any(_matches_generated(text, template, slug) for template in _MIGRATE_GENERATED[rel]):
                    plan.deletes.append(path)
                else:
                    judge(path, path, RULE_GENERATED_EDITED)
            elif top in keep_tops:
                continue
            elif top == "tasks":
                name = rel.split("/")
                if len(name) == 2 and name[1] in {"active.md", "completed.md"}:
                    judge(path, path, RULE_WORK)
                elif len(name) == 2 and name[1] == "parking-lot.md":
                    judge(path, path, RULE_IDEAS)
                elif len(name) > 2 and "draft" in name[1]:
                    judge(vault_prefix + "tasks/" + name[1], path, RULE_DRAFTS)
                else:
                    judge(path, path, RULE_UNRECOGNISED)
            elif top == "plans":
                judge(vault_prefix + "plans", path, RULE_WORK)
            elif top == "project":
                base = rel.split("/")[-1].lower()
                if rel == "project/overview.md":
                    judge(path, path, RULE_OVERVIEW)
                elif "prd" in base:
                    judge(path, path, RULE_PRD)
                elif "-plan" in base or "-tasks" in base:
                    judge(path, path, RULE_WORK)
                else:
                    judge(path, path, RULE_UNRECOGNISED)
            elif top == "findings":
                judge(vault_prefix + top, path, RULE_FINDINGS)
            elif top == "open-questions":
                judge(vault_prefix + top, path, RULE_QUESTIONS)
            elif top in {"home.md", "index.md", ".obsidian"}:
                judge(vault_prefix + top, path, RULE_DELETE_CHECKED)
            else:
                judge(vault_prefix + top, path, RULE_UNRECOGNISED)
        elif path.startswith("docs/adr/"):
            if path.endswith("/.gitkeep"):
                plan.deletes.append(path)
            else:
                candidates.append((path, "docs/decisions/" + path[len("docs/adr/"):]))
        elif path.startswith("docs/plans/"):
            judge("docs/plans", path, RULE_WORK)

    # scratch/ and out-of-scope/ holding only placeholders are deleted, not judged.
    for top in ("scratch", "out-of-scope"):
        key = vault_prefix + top
        if key in groups and all(f.endswith("/.gitkeep") for f in groups[key][0]):
            plan.deletes.extend(groups.pop(key)[0])

    by_dest: dict[str, list[str]] = {}
    for old, new in candidates:
        by_dest.setdefault(new, []).append(old)
    for old, new in candidates:
        if len(by_dest[new]) > 1:
            judge(old, old, RULE_CLASH.format(dest=new))
        elif (root / new).exists():
            if (root / new).is_file() and (root / new).read_bytes() == (root / old).read_bytes():
                judge(old, old, RULE_ALREADY_THERE.format(dest=new))
            else:
                plan.refusals.append(f"destination already exists as a different file: {new} (for {old})")
        else:
            plan.moves.append((old, new))

    move_dests = {new for _old, new in plan.moves}
    move_dirs = {os.path.dirname(new) for new in move_dests}
    for dest, content, _is_root in generated:
        rel = dest.relative_to(root).as_posix()
        if rel in move_dests or (rel.endswith("/.gitkeep") and any(
                d == os.path.dirname(rel) or d.startswith(os.path.dirname(rel) + "/") for d in move_dirs)):
            continue
        if not dest.exists():
            plan.creates.append((rel, content))
        elif rel == ".bc-agent/AGENTS.md":
            if dest.read_text(errors="ignore") != content:
                plan.replaces.append((rel, content))
                judge(rel, rel, RULE_OLD_AGENTS)
        elif not rel.endswith("/.gitkeep") and dest.read_text(errors="ignore") != content:
            plan.kept.append(rel)

    for path, (files, rule) in sorted(groups.items()):
        plan.judgment.append((path, _measure(root, path, files), rule))

    # A folder link is rewritten only when everything in the folder moves.
    unmoved = {old for old, _new in candidates} - {old for old, _new in plan.moves}
    dir_moves = {src: dst for src, dst in source_dirs.items()
                 if not any(path.startswith(src + "/") for path in unmoved)}
    _plan_links(root, tracked, plan, dir_moves)
    _plan_other_references(root, plan, [src for src in source_dirs
                                        if any(old.startswith(src + "/") for old, _new in plan.moves)])
    return plan


def _has_layout_table(text: str) -> bool:
    """True for a parseable role table; earlier vaults used the same heading for a bullet list."""
    try:
        parse_where_things_go(text)
    except ValueError:
        return False
    return True


def _migrate_refusal(root: Path, archetype: str) -> str | None:
    if archetype not in VISIBLE_ARCHETYPES:
        return (f"migrate mode is for code, ops and hybrid; the {archetype} archetype keeps the "
                f".bc-agent/ vault")
    top = _git(root, "rev-parse", "--show-toplevel")
    if top.returncode != 0:
        return f"{root} is not a git repository"
    if Path(top.stdout.strip()).resolve() != root:
        return f"{root} is not the repository root ({top.stdout.strip()})"
    if not (root / ".bc-agent").is_dir():
        return "no .bc-agent/ vault to migrate; run the scaffold without --migrate for a fresh layout"
    dirty = _git(root, "status", "--porcelain", "--untracked-files=all").stdout.splitlines()
    if dirty:
        return "the working tree has uncommitted changes:\n" + "\n".join(f"  {line}" for line in dirty)
    agents = root / ".bc-agent" / "AGENTS.md"
    if agents.is_file() and _has_layout_table(agents.read_text(errors="ignore")):
        return f"{agents} already has a {WHERE_THINGS_GO_HEADING!r} table; the project is already migrated"
    return None


def _print_section(title: str, items: list[str]) -> None:
    print(title)
    for item in items or ["(none)"]:
        print(f"  {item}")


def run_migrate(root: Path, slug: str, date: str, archetype: str, apply: bool, *,
                add_github_actions: bool = False) -> int:
    refusal = _migrate_refusal(root, archetype)
    if refusal:
        print(f"ERROR: {refusal}")
        print("Nothing was written.")
        return 1
    plan = plan_migration(root, slug, date, archetype, add_github_actions=add_github_actions)
    if plan.refusals:
        for message in plan.refusals:
            print(f"ERROR: {message}")
        print("Nothing was written.")
        return 1
    planned = [(root / rel, content, False) for rel, content in plan.creates + plan.replaces]
    if not _preflight_targets(root, planned):
        print("Nothing was written.")
        return 1

    print(f"Repo: {root}")
    print(f"Branch: {_git(root, 'branch', '--show-current').stdout.strip() or '(detached)'}")
    print(f"Archetype: {archetype} (from --archetype)")
    print(ENTRY_REVIEW)
    print()
    _print_section("MOVE", [f"{old} -> {new}" for old, new in plan.moves])
    _print_section("CREATE", [rel for rel, _c in plan.creates])
    _print_section("REPLACE", [rel for rel, _c in plan.replaces])
    _print_section("DELETE", plan.deletes)
    _print_section("KEPT (review by hand)", plan.kept)
    _print_section("NEEDS JUDGMENT", [f"{path} — {size} — {rule}" for path, size, rule in plan.judgment])
    verb = "rewrote" if apply else "would rewrite"
    _print_section("LINKS", [f"{verb} {plan.link_count} links in {len(plan.link_files)} files; "
                             f"unresolved: {len(plan.unresolved)} (left as is)"]
                   + [f"  {loc}" for loc in plan.unresolved[:10]]
                   + [f"{verb} {plan.wikilink_count} wikilinks in {len(plan.wikilink_files)} files",
                      f"ambiguous wikilinks (left as is): {len(plan.ambiguous_wikilinks)}"]
                   + [f"  {loc}" for loc in plan.ambiguous_wikilinks[:10]]
                   + ["wikilinks from moved files to files that stay (left as is; they resolve only inside "
                      f"an Obsidian vault): {len(plan.stay_wikilinks)}"])
    shown = plan.other_refs[:50]
    if len(plan.other_refs) > 50:
        shown.append(f"... {len(plan.other_refs) - 50} more")
    _print_section("OTHER REFERENCES", shown)
    print()
    print(f"Totals: {len(plan.moves)} move, {len(plan.creates)} create, {len(plan.replaces)} replace, "
          f"{len(plan.deletes)} delete, {len(plan.kept)} kept, {len(plan.judgment)} need judgment, "
          f"{plan.link_count} link rewrites, {plan.wikilink_count} wikilink rewrites")
    if not apply:
        command = (f"python3 {Path(__file__).resolve()} --root {root} --slug {slug} --date {date} "
                   f"--archetype {archetype} --migrate --apply")
        if add_github_actions:
            command += " --add-github-actions"
        print(f"Dry run; nothing was written. Apply with: {command}")
        return 0

    for old, new in plan.moves:
        (root / new).parent.mkdir(parents=True, exist_ok=True)
        moved = _git(root, "mv", old, new)
        if moved.returncode != 0:
            print(f"ERROR: git mv {old} {new} failed: {moved.stderr.strip()}")
            print("Stopped part-way; inspect `git status` and undo with `git reset --hard` if needed.")
            return 1
    if plan.deletes:
        _git(root, "rm", "-q", "--", *plan.deletes)
    for old in sorted({os.path.dirname(p) for p, _n in plan.moves} | {os.path.dirname(p) for p in plan.deletes},
                      key=len, reverse=True):
        try:  # git mv leaves emptied source folders behind; remove them, never a non-empty one
            os.removedirs(root / old)
        except OSError:
            pass
    for rel, text in plan.link_edits.items():
        (root / rel).write_text(text)
    for rel, content in plan.creates + plan.replaces:
        (root / rel).parent.mkdir(parents=True, exist_ok=True)
        (root / rel).write_text(content)
    _git(root, "add", "-A")
    print(f"Applied: moved {len(plan.moves)}, created {len(plan.creates)}, replaced {len(plan.replaces)}, "
          f"deleted {len(plan.deletes)}, rewrote {plan.link_count} links in {len(plan.link_files)} files, "
          f"{plan.wikilink_count} wikilinks in {len(plan.wikilink_files)} files.")
    print("Everything is staged and nothing was committed: work through NEEDS JUDGMENT, then commit "
          "the project in one commit.")
    return 0



# --- migrate work layout: legacy planned -> drafts and ready --------------------


def _python_functions(source: bytes, filename: str) -> set[str]:
    """Names only: migration cannot judge edits to a function both versions have.

    A function defined inside another function is part of that function's body, so it is not
    listed: older scaffold copies nested helpers in functions the current copy still has.
    """
    names = set()

    def collect(node, prefix=""):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            prefix += node.name
            if not isinstance(node, ast.ClassDef):
                names.add(prefix)
                return
            prefix += "."
        for child in ast.iter_child_nodes(node):
            collect(child, prefix)

    collect(ast.parse(source, filename=filename))
    return names


def _split_work_roles(text: str) -> str:
    if not _has_layout_table(text):
        return text
    heading = _WHERE_THINGS_GO_LINE.search(text)
    start = heading.end()
    following = re.search(r"^## ", text[start:], re.M)
    end = start + following.start() if following else len(text)
    rows = "\n".join(f"| {role} | `{path}` | {note} |" for role, path, note in _WORK_LAYOUT_ROWS)
    section = re.sub(r"^[ \t]*\|[ \t]*work-planned[ \t]*\|[^\n]*", rows, text[start:end], flags=re.M)
    return text[:start] + section + text[end:]


def _migrate_waiting_rule(text: str) -> str:
    """Refresh the shipped rule or introduce it without overwriting local rules."""
    heading = re.search(r"^## Work items\n", text, re.M)
    if not heading:
        return text
    rest = text[heading.end():]
    following = re.search(r"^## ", rest, re.M)
    end = following.start() if following else len(rest)
    work = rest[:end]
    if _OLD_WAITING_RULE in work:
        work = work.replace(_OLD_WAITING_RULE, _WAITING_RULE)
    elif not re.search(r"^- .*`Waiting on owner:", work, re.M):
        work = "\n" + _WAITING_RULE + "\n\n" + work.removeprefix("\n")
    return text[:heading.end()] + work + rest[end:]


def repair_work_layout(root: Path, archetype: str, date: str, dry_run: bool) -> int:
    vault = root / ".bc-agent"
    agents = vault / "AGENTS.md"
    work = root / "work"
    index = work / "README.md"
    drafts, ready = work / "1-drafts", work / "1-ready"
    if any(path.is_symlink() for path in (vault, agents, work, drafts, ready, index)):
        print("ERROR: refusing to repair through symlinks.")
        return 1
    if vault.exists() and not vault.is_dir():
        print("ERROR: .bc-agent is not a directory.")
        return 1
    if agents.exists():
        if agents.is_file() and _has_layout_table(agents.read_text(errors="replace")):
            print(".bc-agent/AGENTS.md already has a role table; nothing changed.")
            return 0
        print("ERROR: existing .bc-agent/AGENTS.md needs manual review; nothing changed.")
        return 1
    if (work / "1-planned").exists():
        print("ERROR: legacy work/1-planned exists; see --migrate-work-layout.")
        return 1
    text = index.read_text(errors="replace") if index.is_file() else ""
    start, end = text.find("<!-- work-index:start -->"), text.find("<!-- work-index:end -->")
    if not (drafts.is_dir() and ready.is_dir() and 0 <= start < end):
        print("ERROR: expected work/1-drafts/, work/1-ready/ and a marked index in work/README.md.")
        return 1
    if dry_run:
        print("Would create .bc-agent/AGENTS.md only.")
        return 0
    targets = visible_targets(root, root.name, date, archetype)
    content = next(text for path, text, _ in targets if path == agents)
    vault.mkdir(exist_ok=True)
    with agents.open("x", encoding="utf-8") as output:
        output.write(content)
    print("Created .bc-agent/AGENTS.md. Review the role paths and project rules before draining.")
    return 0


def run_migrate_work_layout(root: Path, apply: bool) -> int:
    from work_index import (LEGACY_READY, READY_LINE, WorkIndexError, closed_item_month, entries,
                            open_item_locations, split_item_header)

    def git(*args):
        result = _git(root, *args)
        if result.returncode:
            raise ValueError(f"git {args[0]}: {result.stderr.strip()}")
        return result.stdout

    work = root / "work"
    legacy = work / "1-planned"
    try:
        if Path(git("rev-parse", "--show-toplevel").strip()).resolve() != root:
            raise ValueError(f"{root} is not the Git repository root")
        if dirty := git("status", "--porcelain", "--untracked-files=all"):
            raise ValueError(f"the working tree has uncommitted changes:\n{dirty.rstrip()}")
        if not legacy.is_dir():
            raise ValueError("no legacy work/1-planned/ directory to migrate")
        for path in (work, legacy, work / "1-shelved", work / "1-drafts", work / "1-ready", work / "2-active",
                     work / "3-done", work / "4-dropped", root / ".bc-agent", root / ".bc-agent/scripts"):
            if path.is_symlink():
                raise ValueError(f"{path.relative_to(root)} is a symlink; migrate by hand")

        replacements = {}
        for source in (WORK_INDEX_SCRIPT, WORK_SPENT_SCRIPT, WORK_INDEX_HOOK):
            rel = f".bc-agent/scripts/{source.name}"
            dest = root / rel
            if dest.is_symlink():
                raise ValueError(f"{rel} is a symlink; migrate by hand")
            if source != WORK_INDEX_SCRIPT and not dest.exists():
                continue
            shipped = source.read_bytes()
            if dest.exists():
                current = dest.read_bytes()
                if current == shipped:
                    continue
                local = _python_functions(current, rel) - _python_functions(shipped, source.name)
                if local:
                    raise ValueError(f"{rel} has local functions: {', '.join(sorted(local))}; "
                                     "merge them into the scaffold copy by hand before migrating")
            replacements[rel] = shipped

        tracked = set(git("ls-files", "-z").split("\0")[:-1])
        moves, marker_edits, demoted = {}, set(), []
        for folder, name in open_item_locations(work):
            old = f"work/{folder}/{name}"
            item = root / old
            plan = f"{old}/plan.md" if item.is_dir() else old
            if item.is_symlink() or (root / plan).is_symlink() or plan not in tracked:
                raise ValueError(f"{plan}: expected a regular tracked plan file")
            text = (root / plan).read_text(encoding="utf-8")
            header, _ = split_item_header(text)
            new = old
            if folder == "1-planned":
                ready = LEGACY_READY.search(header) is not None
                reasons = [line for line, pattern in (
                    ("Waiting on owner:", r"^Waiting on owner:"), ("Replanning:", r"^Replanning:"),
                    ("Kind: map", r"^Kind:[ \t]*map[ \t]*$")) if re.search(pattern, header, re.M | re.I)]
                if ready and reasons:
                    demoted.append(f"{old}: sending to drafts despite the ready line ({', '.join(reasons)})")
                new = f"work/{'1-ready' if ready and not reasons else '1-drafts'}/{name}"
                if (root / new).exists() or (root / new).is_symlink():
                    raise ValueError(f"{new}: migration destination already exists")
                moves[old] = new
            if READY_LINE.search(text):
                marker_edits.add(plan)

        for folder in ("3-done", "4-dropped"):
            for name in entries(work, folder):
                item = work / folder / name
                plan = item / "plan.md" if item.is_dir() else item
                if item.is_symlink() or plan.is_symlink() or plan.relative_to(root).as_posix() not in tracked:
                    raise ValueError(f"{plan.relative_to(root)}: expected a regular tracked plan file")
                month = closed_item_month(plan, folder)
                if month is None:
                    raise ValueError(f"{item.relative_to(root)}: cannot determine closing month from Git; file it by hand first")
                dest = work / folder / month / name
                if dest.parent.is_symlink() or dest.exists() or dest.is_symlink():
                    raise ValueError(f"{dest.relative_to(root)}: migration destination is occupied or unsafe")
                moves[item.relative_to(root).as_posix()] = dest.relative_to(root).as_posix()

        paths = {old: new for old, new in moves.items()}
        paths.update({old.removesuffix(".md"): new.removesuffix(".md")
                      for old, new in moves.items() if old.endswith(".md")})

        path_ref = re.compile(r"work/(?:1-planned|3-done|4-dropped)/[^/\s`\"'<>#?()\[\]{}:,;]+")
        live = [rel for rel in sorted(tracked) if rel != ".bc-agent/log.md" and
                not rel.startswith(("work/3-done/", "work/4-dropped/", "docs/research/")) and
                (root / rel).is_file() and not (root / rel).is_symlink()]
        links = MigrationPlan()
        links.moves.extend((rel, dest) for rel in live if (dest := _map_moved(rel, {}, moves)) != rel)
        _plan_links(root, live, links, moves)
        edits = {}
        for rel in live:
            data = (root / rel).read_bytes()
            if b"\0" in data:
                continue  # binary
            try:
                original = data.decode("utf-8").replace("\r\n", "\n")
            except UnicodeDecodeError:
                continue
            dest = _map_moved(rel, {}, moves)
            text = links.link_edits.get(dest, original)
            if rel in marker_edits:
                text = re.sub(READY_LINE.pattern + r"\n?", "", text, flags=READY_LINE.flags)
            text = path_ref.sub(lambda match: paths.get(match[0], match[0]), text)
            if rel == ".bc-agent/AGENTS.md":
                text = _migrate_waiting_rule(_split_work_roles(text))
            if rel == "work/README.md":  # the scaffold's own prose, word for word
                text = text.replace(_OLD_WAITING_INTRO, _WAITING_INTRO)
                text = text.replace("- [`1-planned/`](1-planned/): decided, not started.\n",
                                    "- [`1-shelved/`](1-shelved/): set aside by the owner, outside routine planning and ranking.\n"
                                    "- [`1-drafts/`](1-drafts/): decided, not ready to start.\n"
                                    "- [`1-ready/`](1-ready/): fully planned, can start when blockers finish.\n")
            if rel == "work/0-ideas.md":
                text = text.replace("numbered work item in `1-planned/`", "numbered work item in `1-drafts/`")
            if text != original:
                edits[dest] = text

        readme = work / "README.md"
        if readme.is_symlink() or not readme.is_file():
            raise ValueError("work/README.md: expected a regular file for the work index")
        keep_files = [f"work/{folder}/.gitkeep" for folder in ("1-shelved", "1-drafts", "1-ready")
                      if not (work / folder / ".gitkeep").exists()]
        old_keep = "work/1-planned/.gitkeep"
    except (OSError, ValueError, SyntaxError, WorkIndexError) as error:
        print(f"ERROR: {error}\nNothing was written.")
        return 1

    _print_section("MOVE", [f"{old} -> {new}" for old, new in moves.items()])
    _print_section("DEMOTED", demoted)
    _print_section("EDIT", sorted(set(edits) | {"work/README.md"}))
    _print_section("CREATE", keep_files)
    _print_section("REPLACE", sorted(replacements))
    _print_section("DELETE", [old_keep] if old_keep in tracked else [])
    if not apply:
        print("Dry run; nothing was written. Re-run with --apply to stage the migration.")
        return 0

    try:
        for old, new in moves.items():
            (root / new).parent.mkdir(parents=True, exist_ok=True)
            git("mv", "--", old, new)
        if old_keep in tracked:
            git("rm", "--", old_keep)
        if legacy.is_dir() and not any(legacy.iterdir()):
            legacy.rmdir()
        for rel in keep_files:
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).touch(exist_ok=False)
        for rel, text in edits.items():
            (root / rel).write_text(text, encoding="utf-8")
        for rel, data in replacements.items():
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_bytes(data)
        index = [sys.executable, ".bc-agent/scripts/work_index.py"]
        if subprocess.call(index, cwd=root):
            raise ValueError("work index regeneration failed")
        git("add", "-A", "--", *sorted(set(edits) | set(keep_files) | set(replacements) | {"work/README.md"}))
    except (OSError, ValueError) as error:
        print(f"ERROR: {error}\nStopped part-way; inspect git status before continuing.")
        return 1
    print("Everything is staged and nothing was committed. Review the staged diff and run work_index.py --check before committing.")
    return 0


def move_glossary(root: Path, dry_run: bool) -> int:
    old, new = "glossary.md", "docs/glossary.md"
    if os.path.lexists(root / new) or (root / "docs").is_symlink():
        print(f"ERROR: {new} already exists or docs is a symlink. Nothing was written.")
        return 1
    if not (root / old).is_file() or (root / old).is_symlink():
        print(f"ERROR: expected a regular {old} at the project root.")
        return 1

    try:
        git = _git(root, "rev-parse", "--is-inside-work-tree").stdout.strip() == "true"
        tracked = set()
        if git:
            files = _git(root, "ls-files", "-z")
            files.check_returncode()
            tracked = set(files.stdout.split("\0"))
            if old not in tracked or new in tracked:
                print(f"ERROR: Git must track {old} and not {new}.")
                return 1
        elif os.path.lexists(root / ".git"):
            print("ERROR: cannot read the Git worktree.")
            return 1

        pointers = {
            "AGENTS.md": VISIBLE_ROOT,
            ".bc-agent/AGENTS.md": VISIBLE_AGENTS.replace("__OPS_KEEP_CURRENT__", "") + HYBRID_TEACH_SECTION
                                  + where_things_go_table("hybrid"),
            ".bc-agent/map.md": VISIBLE_MAP,
            ".bc-agent/references/teach-skill.md": TEACH_ADAPTER_HYBRID,
        }
        live = [name for name in tracked | pointers.keys() | {old} if name.endswith(".md")
                and (root / name).is_file() and (root / name).resolve() == root / name]
        plan = MigrationPlan()
        plan.moves.append((old, new))
        _plan_links(root, live, plan, {}, wikilinks=False)
        for name in pointers.keys() & set(live):
            original = (root / name).read_text()
            text = plan.link_edits.get(name, original)
            # Upgrade scaffold pointers, not arbitrary examples in custom instructions.
            for line in pointers[name].splitlines():
                if "docs/glossary.md" in line:
                    legacy = line.replace("docs/glossary.md", old)
                    if name.endswith("teach-skill.md"):
                        legacy = legacy.replace("the project's `glossary.md`", "the project's root `glossary.md`")
                    text = text.replace(legacy, line)
            if name == ".bc-agent/AGENTS.md" and (heading := _WHERE_THINGS_GO_LINE.search(text)):
                before, section = text[:heading.end()], text[heading.end():]
                table, sep, after = section.partition("\n## ")
                table = re.sub(r"(?m)^([ \t]*\|[ \t]*glossary[ \t]*\|[ \t]*`?)glossary\.md(?=`?[ \t]*\|)",
                               r"\1docs/glossary.md", table)
                text = before + table + sep + after
            if text != original:
                plan.link_edits[name] = text

        print(f"Move {old} to {new}; update: {', '.join(sorted(plan.link_edits)) or 'no references'}.")
        print("Check other untracked files, symlinks, non-UTF-8 files, bare paths and wikilinks by hand.")
        if plan.unresolved:
            print("Unresolved links left unchanged:", ", ".join(plan.unresolved))
        if dry_run:
            return 0
        (root / "docs").mkdir(exist_ok=True)
        if git:
            _git(root, "mv", old, new).check_returncode()
        else:
            (root / old).rename(root / new)
        for name, text in plan.link_edits.items():
            (root / name).write_text(text)
    except (OSError, UnicodeError, subprocess.CalledProcessError) as exc:
        print(f"ERROR: glossary migration failed; inspect the project before retrying: {exc}")
        return 1
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Idempotent: creates only missing files; never deletes, and never "
                    "overwrites existing files unless explicitly forced.")
    ap.add_argument("--root", required=True, help="project (repo) root")
    ap.add_argument("--slug", help="project display name, kebab-case")
    ap.add_argument("--date", default=_dt.date.today().isoformat())
    ap.add_argument("--archetype", choices=["code", "ops", "learning", "knowledge", "hybrid"], default=None,
                    help="optional wiki archetype layered on top of the base project scaffold "
                         "(default code; required with --migrate)")
    ap.add_argument("--force", action="store_true",
                    help="overwrite existing files under .bc-agent/ (never files outside it, never "
                         "deletes; root AGENTS.md needs --force-root)")
    ap.add_argument("--force-root", action="store_true",
                    help="also overwrite an existing root AGENTS.md unless it records Sequence coordination")
    ap.add_argument("--allow-earlier-layout", action="store_true",
                    help="code/ops/hybrid: create missing visible-layout files even when earlier-layout "
                         "paths exist under .bc-agent/ (they stay untouched)")
    ap.add_argument("--add-github-actions", action="store_true",
                    help="code/ops/hybrid: add the GitHub Actions gate workflow even without an existing one")
    ap.add_argument("--dry-run", action="store_true", help="report what would happen; write nothing")
    migrations = ap.add_mutually_exclusive_group()
    migrations.add_argument("--sequence-mode", nargs=3, metavar=("MODE", "BRANCH", "TIP"),
                            help="append one reviewed standalone-v1 or managed-v1 marker after setup")
    migrations.add_argument("--register-sequence", nargs=3, metavar=("MODE", "BRANCH", "TIP"),
                            help="register the reviewed checkout after committing the marker")
    ap.add_argument("--copies-reconciled", action="store_true",
                    help="confirm all managed copies, claims and progress were reconciled")
    migrations.add_argument("--repair-work-layout", action="store_true",
                            help="restore only missing .bc-agent/AGENTS.md for an indexed split layout")
    migrations.add_argument("--move-glossary", action="store_true",
                            help="move glossary.md to docs/ and update references; preview with --dry-run")
    migrations.add_argument("--migrate-work-layout", action="store_true",
                            help="plan moving legacy 1-planned items to 1-drafts or 1-ready")
    migrations.add_argument("--migrate", action="store_true",
                    help="code/ops/hybrid: plan moving an earlier-layout .bc-agent/ vault to the visible "
                         "layout; prints the plan and writes nothing unless --apply is given")
    ap.add_argument("--apply", action="store_true",
                    help="with either migration mode: perform the plan and stage it (never commits)")
    args = ap.parse_args()
    if args.copies_reconciled and not args.register_sequence:
        ap.error("--copies-reconciled only applies to --register-sequence")
    if args.sequence_mode or args.register_sequence:
        if args.apply or args.force or args.force_root or args.add_github_actions or args.allow_earlier_layout:
            ap.error("choose Sequence coordination separately after committing setup or migration")
        try:
            policy = runpy.run_path(str(Path(__file__).resolve().with_name('sequence_policy.py')))
            policy['enroll'](Path(args.root), *(args.sequence_mode or args.register_sequence),
                             register=bool(args.register_sequence), agreed=args.copies_reconciled, dry_run=args.dry_run)
        except (OSError, ValueError, RuntimeError, KeyError, subprocess.CalledProcessError):
            print("Stopped: verify clean approved checkout, branch, tip and coordination evidence.")
            return 1
        return 0
    if args.add_github_actions and args.migrate_work_layout:
        print("ERROR: --add-github-actions does not apply to --migrate-work-layout.")
        return 1
    if args.add_github_actions and args.archetype in {"learning", "knowledge"}:
        print("ERROR: --add-github-actions requires a code, ops or hybrid archetype.")
        return 1

    root = Path(args.root).expanduser().resolve()
    if not root.is_dir():
        print(f"ERROR: root is not a directory: {root}")
        return 1
    if args.repair_work_layout or args.migrate_work_layout:
        print(ENTRY_REVIEW)
    if args.repair_work_layout:
        if args.apply or args.force or args.force_root or args.add_github_actions or args.allow_earlier_layout:
            ap.error("--repair-work-layout cannot be combined with other write options")
        if args.archetype and args.archetype not in VISIBLE_ARCHETYPES:
            ap.error("--repair-work-layout requires a code, ops or hybrid archetype")
        return repair_work_layout(root, args.archetype or "code", args.date, args.dry_run)
    if args.move_glossary:
        if args.apply or args.add_github_actions:
            ap.error("--move-glossary does not take --apply or --add-github-actions")
        return move_glossary(root, args.dry_run)
    if args.migrate_work_layout:
        if args.dry_run and args.apply:
            ap.error("choose --dry-run or --apply, not both")
        return run_migrate_work_layout(root, args.apply)
    if args.slug is None:
        ap.error("--slug is required except with --migrate-work-layout, --repair-work-layout or --move-glossary")
    slug = args.slug.strip()
    if not slug or slug != slug.lower() or " " in slug:
        print(f"ERROR: slug must be lower-case kebab with no spaces: {slug!r}")
        return 1
    if args.migrate:
        if args.archetype is None:
            print("ERROR: --migrate needs an explicit --archetype (code, ops or hybrid); "
                  "nothing in the earlier vault records it reliably.")
            return 1
        return run_migrate(root, slug, args.date, args.archetype, args.apply,
                           add_github_actions=args.add_github_actions)
    if args.apply:
        print("ERROR: --apply only applies to a migration mode.")
        return 1
    if args.archetype is None:
        args.archetype = "code"

    if (args.archetype in VISIBLE_ARCHETYPES and (root / "glossary.md").is_file()
            and not os.path.lexists(root / "docs/glossary.md")):
        print("Keeping glossary.md. With owner approval, use --move-glossary to move it to docs/glossary.md.")

    if (args.archetype in VISIBLE_ARCHETYPES and (root / "work/1-planned").is_dir()
            and not (root / "work/1-drafts").is_dir() and not (root / "work/1-ready").is_dir()):
        print("ERROR: legacy work/1-planned/ exists; use --migrate-work-layout first. Nothing was written.")
        return 1

    if args.archetype in VISIBLE_ARCHETYPES and not args.allow_earlier_layout:
        legacy = earlier_layout_paths(root, args.archetype)
        if legacy:
            print("ERROR: earlier-layout paths exist under .bc-agent (" + ", ".join(legacy) + "); "
                  "nothing was written.")
            print(f"Migrating them to the visible layout is a separate, explicit step (see {Path(__file__).resolve().with_name('MIGRATIONS.md')}). "
                  "Re-run with --allow-earlier-layout to create the missing visible-layout files beside "
                  "them, leaving every existing file untouched.")
            return 1

    vault = root / ".bc-agent"
    created: list[Path] = []
    overwritten: list[Path] = []
    skipped: list[Path] = []  # existed, left untouched
    planned = targets(root, slug, args.date, args.archetype, add_github_actions=args.add_github_actions)
    # The marker is created only with a new vault and is never a forced target.
    if not vault.exists() and not (args.force or args.allow_earlier_layout):
        try:
            package = json.loads((Path(__file__).resolve().parents[3] / 'package.json').read_text())
            version = package['version']
            if not isinstance(version, str) or not version:
                version = 'unknown'
        except (OSError, ValueError, KeyError, TypeError):
            version = 'unknown'
        planned.append((vault / '.scaffold-version', f'agent-concepts {version}\n', False))
    if not _preflight_targets(root, planned):
        return 1

    for dest, content, is_root in planned:
        exists = dest.exists()
        may_overwrite = args.force_root if is_root else (args.force and vault in dest.parents)
        if exists and is_root and may_overwrite and re.search(
                rb"(?im)^\s*sequence\s+coordination\b", dest.read_bytes()):
            print("Keeping root AGENTS.md: review Sequence coordination by hand.")
            may_overwrite = False
        if exists and not may_overwrite:
            skipped.append(dest)
            continue
        if not args.dry_run:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content)
            if dest.relative_to(root).as_posix() in EXECUTABLE_TARGETS:
                dest.chmod(0o755)
        (overwritten if exists else created).append(dest)

    verb = "Would create" if args.dry_run else "Created"
    if created:
        print(f"{verb} {len(created)} file(s):")
        for p in created:
            print(f"  + {p}")
    if overwritten:
        word = "Would overwrite" if args.dry_run else "Overwrote"
        print(f"{word} {len(overwritten)} existing file(s) (forced):")
        for p in overwritten:
            print(f"  ~ {p}")
    if skipped:
        print(f"Left {len(skipped)} existing file(s) untouched:")
        for p in skipped:
            print(f"  = {p}")

    notes = upgrade_notes(root, args.archetype)
    if notes:
        print("\nUpgrade notes for existing files left untouched:")
        for note in notes:
            print(f"  ! {note}")
        print("These are manual merge hints for the agent running the skill; the scaffold stays additive and does not overwrite existing instructions.")

    if not created and not overwritten:
        print("\nNothing to do — the workspace is already present; nothing was created, "
              "overwritten, or deleted.")
        return 0

    if skipped:
        # Most relevant when plugging into an existing project: flag the un-pointed root AGENTS.
        root_agents = root / "AGENTS.md"
        if root_agents in skipped:
            if args.archetype in VISIBLE_ARCHETYPES:
                print(f"\nNOTE: existing {root_agents} was left as-is. Merge the 'read .bc-agent first' "
                      f"pointer into it by hand (see `.bc-agent/AGENTS.md` and its \"Where things go\" table).")
            else:
                print(f"\nNOTE: existing {root_agents} was left as-is. Merge the 'read .bc-agent first' "
                      f"pointer into it by hand (see `.bc-agent/AGENTS.md` and its canonical search-first block).")

    print("\nNext: fill conventions/validation.md + file-layout.md as you learn the project; "
          "read .bc-agent/references/agent-skills.md for the loop skill map; "
          "follow /bc-ready-to-done preflight before an AFK drain; "
          "then /bc-idea-to-draft to sort existing ideas and issues, or /bc-draft-to-ready to plan the first feature.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
