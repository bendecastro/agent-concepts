# Push only your own commits beside another session

Why: when another agent session works in the same checkout, an agent's commit and push can take that session's unfinished work with them: `git commit -am` swept its uncommitted files, and a push published its unchecked commit to the public remote.
Done when: the kernel's "Before writing to a repository" bullet covers pushing too: while another live session works in the repository, the agent stages by explicit path (never `-a`), lists the commits a push would publish before deciding, and pushes another session's commits only after that session says they are ready; a pressure test shows the change holds.
Stage: next
Blocked by: nothing
Kind: feature
Source: self-improve
Who else runs this: a Go service where a Claude Code session and a Codex session share one checkout (the first pushes a fix while the second has a half-done refactor committed locally); a docs-only repository with two Pi sessions, one filing notes and one publishing a site from `main`.

## Steps

- [ ] needs planning

## Evidence

Report: `2026-12-22-agent-concepts-drain-release-session.md` in the owner's private agent-reflect report folder, proposal 2 (owner picked it 2026-12-22).

- **Incident 1 (2026-12-22 05:30 UTC, commit `c8c97d7f`).** The drain driver (Pi, `anthropic/claude-opus-5-5`) committed a one-line fix to `docs/guides/harnesses.md` with `git commit -am`. That swept in another live session's uncommitted filing of draft 324 (`work/0-ideas.md`, `work/README.md`, `work/order.md`); the draft file itself was not yet committed, so the batch gate on `c8c97d7f` failed at 05:31 with `ERROR: broken markdown link in work/README.md: 1-drafts/324-handoff-pickup-before-pipeline-work.md` (exit 1). The commit message also misdescribes what the commit contains. The driver knew the other session was live; it switched to explicit-path commits afterwards.
- **Incident 2 (2026-12-22 about 06:40 UTC).** The driver pushed `master` for its own commits `38d171df` and `eeaa7cc8`. The push also published the other session's `629ee603` (committed 06:38), whose `work/1-drafts/325-roll-out-session-handoff-scaffold-upgrade.md:12` named the owner's private projects and machines. The driver had seen `scripts/lint.py` report those terms as ERROR minutes earlier (then in an uncommitted file), and ran `git log origin/master..HEAD` in the same shell command as the push, so the list printed only after the push. The other session scrubbed the line in `2f98d9f5`; the names stay in the public history.
- Frequency: twice in one session (the drain and release session from 2026-12-21 14:00 to 2026-12-22 06:50); no earlier incident is known: `not known` for other sessions.
- Existing coverage: `concepts/agent-kernel/body/AGENT-KERNEL.md:47` ("Before writing to a repository … editing, committing, merging, or dispatching workers or worktrees") asks the agent to check for other live sessions and settle overlaps, but names neither pushing nor how to stage. This repository's `AGENTS.md` says to push once per batch after its final gate, which says nothing about commits that are not the pusher's. Proposal 1 of the same report (a pre-commit hook refusing staged personal terms, being built 2026-12-22) would have stopped the commit in incident 2 but not the sweep in incident 1 or a push of another session's other unfinished work.
- What this would and would not prevent: explicit-path staging prevents the sweep; listing the push range before deciding and asking the other session prevents publishing its unready commits. It does not help when the other session is not visible (no session listing) or when the commits are already pushed.
- Rough cost (estimate): one kernel clause edit within the 112-line cap (likely replacing words, not adding a line), the five package copies via `scripts/kernel_package.py`, the six manual copies, and a paired pressure test (with and without) on the pressure-test model with a scripted second session; about half a day including the test.
- Overlaps: draft `324-handoff-pickup-before-pipeline-work` (another kernel-adjacent change about session pickup; different clause).
