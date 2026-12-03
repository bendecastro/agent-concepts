# List the repository's worktrees and worker branches before saying the work is done

Why: a long swarm session reported cleanup as done while 13 worker worktrees and their branches were still in the repository; it had removed only the integration worktree. The nightly worktree sweep skips anything changed in the last two days, so fresh leftovers stay until the owner asks. The weekly reflection of 2026-12-02 saw leftovers in 2 of 20 sampled sessions.
Done when: `bc-durable-subagents` has a closing step: before the report that says the work is done, list the repository's worktrees and worker branches (`git worktree list`, `git branch --list 'pi-subagents/*'`), dispose each by the existing proof rule (remove, keep with a reason, or name it for the owner), and say which were kept; the change passes the concept's pressure test and is deployed.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve, report `~/Sync/Archives/bc-agent-reflect/2026-12-03-manicule-mirror-session.md` (proposal 3), the owner's pick 2026-12-03
