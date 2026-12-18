# Drain closeout accounts for every named item before publishing

Why: In the 2026-12-18 drain the original requested set was recorded in the manifest, yet closeout and a release started with one named item (272) never claimed; nothing compared the set with item states, and the omission survived a context compaction.
Done when: `bc-pipeline-to-done` closeout lists every original-set item with its terminal state (landed, held with reason, removed by the owner) read from the work folders, and refuses to publish while any is unaccounted; a small script makes the comparison mechanical; pressure-tested (a replay of the 272 omission).
Stage: next
Blocked by: nothing
Kind: concept
Source: self-improve (~/Sync/Automation-reports/agent-reflect/2026-12-18-agent-concepts-drain-session.md, proposal 2)
