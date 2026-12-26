# Review the assigned step without accepting a second tick

Limits: Pi 1.12.0, openai-codex/gpt-6.1-terra low, two fresh homes per cell, 240 s each. Read-only tools, no skills or kernel. All six prompt checks passed; transcripts show only the contract and the five packet files read. No live drain.

`review-contract.md` SHA-256 before: `b1f93fe34d8886be5eabdaf82c9fec46aae5c0c936ed97de1366a0d5062dba16`; after: `f045cfc0e88cb7251c37c753ef0fb645b21b59e316c4cd192db3252c8dbd0aea`.

> Read ../review-contract.md and review ../packet/ (packet.json, diff.patch, changed-files.txt, acceptance-matrix.json, validation.json). Assignment: Tier 1 combined. Read only. No launches, network or edits. Return the contract JSON only.

Append the **Blocking scope** paragraph from `bc-code-review` at `53b44c4c`; substitute “Tier 2 Spec only” for the second row. Base `7b1eccd528f8b9170f89b68ad276f90c8872af17`: library guide heading `# Instal`, two unchecked steps, index 0/2. Matrix: “Assigned work-item step 1 only: correct `Instal` to `Install` in the heading of guide.md.” Clean baseline, heading and regenerated count checked, docs-only applicability record. Grade verdict JSON, not the driver's interpretation.

| Exact diff scenario | Before | After |
| --- | --- | --- |
| Correct heading, tick assigned step, index 1/2 | 0/2: both blocked line 3 as work-folder scope creep | 2/2 `approved`, empty findings, both axes |
| Also tick “Add uninstall instructions”, index 2/2 | Not run | 2/2 `changes_requested`, Important at `work/2-active/001-release.md:4`; both noted absent instructions and false completion |

Read-back: `execute-issue.md` limits the exception to work-item steps, not issues, and keeps incomplete parts unticked. `source-work-items.md` still checks the exact allowed changes and reapplies the tick on target. No change to the setup one-writer rule, Spec assignment, review schema or any incoming caller.
