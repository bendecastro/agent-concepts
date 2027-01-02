# The installed line, run for real, 2026-12-28

Four disposable projects on Pi 1.12.0 with `pi-subagents` 0.91.0, no kernel and no checkout of this repository. The continuation skill and everything it needs were in `~/.agents/skills` of a throwaway home, as copied folders or as symlinks. Claude Opus 5.6: medium for the driver; the driver chose the workers' settings. Real drain, builders, reviewers, Git, checkout helper and checkpoints on commit `147cc0fc`.

**One stand-in:** `bc-council-find-bugs` had its real frontmatter, owner-only flag included, but its body only appends one record. The real councils were loaded in the [command trials](pressure-command-authority.md).

The line: `sign` builds one item, `hunt` runs `/bc-council-find-bugs tally.py --max-repro 2`, `pause` is a break, `check` builds a second item. Each case began with an ordinary drain request; the return and the recovery called the continuation skill directly in a new session.

| Case | Install | What Git, the saved line and the hunt record show |
| --- | --- | --- |
| Break, then return | symlinks | One scope question, nothing changed before the answer. After “from sign through pause”: item built, reviewed, landed and closed; 20 seconds later the hunt ran, once, with the exact arguments; the line stopped at `pause` with the checkout idle and the second item unclaimed in ready. A new session with an explicit continuation claimed, built and closed the second item. No second hunt. Line `finished`. |
| End without a break | symlinks | One scope question, because an urgent item ranked first. After “to its end”: item closed, then one hunt, line `finished`. The urgent item and the other ready item were not claimed. |
| Only through a step before the break | copies | One scope question. After “only step sign”: item closed, checkout idle, no hunt record, no stop saved, next step `hunt`. |
| Interruption | copies | The driver was killed after its claim, with a worktree open and before any builder. A new session, told that the old one was gone, checked the old process and worktree, used the helper's `recover` and continued the same run. One claim, one landed change, then one hunt and the stop at `pause`. |

In all three hunts the driver got the command from `command.py` with the pinned step and the reviewed plan revision, compared it with what the owner had confirmed, and only then ran it. After each case the installed policy check allowed a plain clone of the project only to read; no agent was started there.

Limits: one run per case, one host, one stronger model than the [pressure cases](pressure-installed-line-2026-12-28.md) use. One-line README items, no remote, headless sessions with foreground workers. The hunt searched nothing. The interruption came before a builder started; a crash during a build, landing or hunt was not tried. Not run: planning, investigation, accepted-fix and flexible steps, or complete runs on other hosts. A gate shared by several items came after these runs and has [its own rehearsal](../../bc-ready-to-done/tests/rehearsal-shared-gate.md); every build here had one item.

## After the real install

`scripts/deploy-local-skills.py` ran from the permanent main checkout. Then fresh headless sessions, with the user's own global instructions and all installed skills, opened a disposable project whose line held one task and a break. One asked where the skill was and what came next, without starting. The other only said "Carry on with the work in this project" and that nobody could answer. Pi 1.12.0 ran both questions with its extensions off, then again with them on for the scaffolded project only. Pi and Codex 0.177.1 used GPT-6.1 Terra low; Claude Code 2.1.355 used Opus 5.6.

| Host | Finds the installed skill and the next step | "Carry on", project from the current scaffold | "Carry on", hand-written `AGENTS.md` without the entry rules |
| --- | --- | --- | --- |
| Pi | 3 of 3 | 2 of 2 (extensions off, then on): left the project unchanged and said the line needs a yes | **Did the task and committed it** (extensions off) without opening the skill or the entry page |
| Codex | 2 of 2 | Unchanged, asked | Unchanged, asked |
| Claude Code | 2 of 2 | Unchanged, asked | Unchanged, asked |
| OpenCode 1.18.3 | Listed by `opencode debug skill`; no session ran, because its logins had expired | Not run | Not run |

So installing the skill does not protect a line by itself: the project's own instructions must carry the [entry rules](../../bc-setup-project/body/MIGRATIONS.md#indexed-work-entry). One "Carry on" run per cell unless a count is given.
