# Temporary safety copies carry a reason and a review date

Why: the 0.10.0 private-versus-public comparison found that the maintainer's agents give every temporary safety copy (a backup before a risky change, rescued evidence) a reason and a keep-until date, and a scheduled check asks about expired ones. The public skills cover scratch cleanup but not copies kept on purpose, so a stranger's agents can keep stale credentials forever or delete recovery material too soon.
Done when: a public skill (probably `bc-safe-runs`) tells agents to record a reason and a review date with every temporary safety copy and to ask before deleting an expired one, and a pressure scenario holds against a blind baseline on the pressure-test model.
Stage: next
Blocked by: nothing
Kind: feature
Source: 0.10.0 release audit, private-versus-public comparison (PUBLIC-GAP), 2026-12-08
Ready for agent: no
