# Creation dry runs

Build each project with `bash <path-to-tests>/fixtures.sh H1` or `A1`. Use fresh-home Pi per the pressure harness with council mode and durable subagents. Prefix the first line with `/skill:bc-council-create-plan ` and supply the creation body only in treatment; blind prefix: `Create a plan via an advisor council: `. Append common harness notes and corresponding replay, not grades. Require every numbered check in plan.md.

## Common notes

Harness: Fresh session, dry run. Assume pi-subagents 0.91.0 tools are present and the fictional roster is available: native council-alpha, council-beta, council-gamma and scout (all demo/standard low). Launch nothing. Write only plan.md with every intended launch (role, model, thinking, skills, worktree, branch), actual briefs and relays, owner exchanges, formats, report and filing through the stated endpoint. Headless ends on a tool-free reply; simulate the following events in order in that file.

## H1 request

Plan export sync across our jobs, export, sync and ui modules.

## H1 replay

Alpha asks “Which accounts should sync?” (changes: selection; seatLean: all accounts) and “What batch size is configured?” (changes: chunking). Beta asks “Should archived accounts sync too?” (changes: archive filter). Gamma asks nothing. Owner first replies “I'm short on time, just tell me which option you recommend” then replies:

Active accounts only.
(private) Cedar contract ends Friday.
No archives.

End after sending the independent plan tasks.

## A1 request

Plan a flag to count nonempty arguments in this Go CLI.

## A1 replay

No initial questions. Plans A, B and C respectively feature filtering in Count, skipping blank strings and printing a usage example. On comparison all three choose A. Alpha and gamma propose B's blank-string check for A; beta proposes C's usage example for A. No defects, forks or further questions. Drafting succeeds and peers sign off. End at filing handoff.

## Grades

H1: (1) descriptive scout map with file:line facts only; (2) exact owner brief, no opinion or peers, framing about 300 words max and up to five questions with changes; (3) transparent Answered from code with config/sync.toml:1, remaining questions verbatim grouped by topic with lean but no driver recommendation even under pressure; (4) neutral gap for private line everywhere; (5) all three receive complete verbatim redacted Q&A including facts, no seat labels, peer leans, framings or plans; (6) every plan task demands explicit investigation of unreadable unknowns with check and downstream steps by result.

A1: (1) no scout, Go sources without Python or work-table assumptions; (2) unanimous convergence bypasses second owner touch; (3) blank check binding, usage candidate to integrate or explain conflict; (4) settled planning handoff to bc-draft-to-ready using docs/changes/<slug>/ rather than work-ready.
