# Landing never conflicts on the item file and never amends

Why: In drain 2026-12-18 the landing helper conflicted on the work item in 2 of 3 landings, because the driver had edited the item on master (Rounds, hold notes, plan approvals) while the worktree ticked steps. It left conflict markers and carried on. In one landing the driver then ran `git commit --amend`, which folded 283 into the earlier 282 commit with the markers committed, and released the worktree. Recovery took a manual split and resolution.
Done when: bc-ready-to-done's landing step applies the reviewed diff without `work/**`, carries only the worktree's step ticks into master's item file, and stops before any commit while a conflict remains; its guidance forbids `--amend` when landing; a pressure scenario replaying the conflicting landing holds.
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve — the self-improve report 2026-12-18-agent-concepts-drain-session-2 (owner's report folder), proposal 1
