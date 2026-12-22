# 0007: Session handoffs live in `.bc-agent/handoffs/` and stay on one machine

Date: 2026-12-22
Status: accepted

## Context

`bc-handoff` stored session handoffs in `<main checkout>/.handoffs/`, ignored by a `.git/info/exclude` line the skill wrote on first use (this repository also listed it in its tracked `.gitignore`). Nothing outside the skill pointed there, so a fresh session told only "continue" never looked, and two stale handoffs waited unnoticed in this repository's store (draft 324, 2026-12-22). The owner wanted the store standardised and tidied into the project's agent folder (owner grill, 2026-12-22).

`.bc-agent/` is tracked in every scaffolded project and is public wherever the repository is. Session handoffs carry one session's state, may name private details, and change on every write and pickup.

## Decision

- Session handoffs live in `.bc-agent/handoffs/active/` and `.bc-agent/handoffs/consumed/` of the **main checkout**, found through `git rev-parse --git-common-dir`, so worktrees share one store and a removed worktree loses nothing.
- They are **never committed**. A scaffolded project ignores them through a tracked `.bc-agent/.gitignore` holding `handoffs/`, written by `bc-setup-project`. A git repository without it (never scaffolded, or scaffolded before this change) gets the same path, ignored through a `.git/info/exclude` line that `bc-handoff` adds before writing. Folders outside git keep the `~/.agent-handoffs/<key>/` store.
- The path is fixed and owned by `bc-handoff`; it is not a row in the "Where things go" table.
- `bc-handoff` moves an old `<main checkout>/.handoffs/` store into the new path when it finds one.

## Consequences

- One path to check in every git repository, so the "check session handoffs first" line in a project's `.bc-agent/AGENTS.md` and the pipeline skills is one command.
- A session handoff does not reach another machine through git. Moving machines means copying the file, as before.
- `.bc-agent/` gains its first ignored path. A fresh clone of a scaffolded project ignores it at once; a project scaffolded earlier relies on `bc-handoff`'s exclude line until its scaffold is upgraded.
- Lint skips ignored files, so personal-term checks never see session handoffs.

## Alternatives considered

- **Tracked in `.bc-agent/handoffs/`:** travels between machines through git, but puts private session state into public history, makes every write and pickup a commit that collides with parallel sessions, and gives each worktree its own copy.
- **Keep `<main checkout>/.handoffs/`:** no migration, but a second agent folder beside `.bc-agent/` with nothing pointing at it.
- **A movable "Where things go" row:** lets a project relocate the store, but the start-of-session check would have to read the table first and unscaffolded repositories have none.
- **`.git/info/exclude` only:** nothing tracked changes, but every clone depends on the skill having run once, and a harness writing without the skill leaves the folder unignored.
