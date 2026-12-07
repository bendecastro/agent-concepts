# Reviewers get the change as diff files

Why: The first reviewer could not read the commit, since reviewers have no git, and asked the parent for it; later reviewers handed diff files did not (2026-12-06).
Done when: pi-subagent-routing says every review task saves the change as diff files in the run folder and passes their paths; a pressure test shows the change.
Stage: dropped
Kind: concept
Blocked by: nothing
Source: self-improve, reflection on the 2026-12-05 to 2026-12-06 extension-errors session (private reflection archive), proposal 6 (owner picked it 2026-12-06)

## Requirements

## Steps

## Outcome

Dropped 2026-12-06: merged into 100-subagent-model-mismatch-warning. The rule already exists in `bc-durable-subagents` pi.md ("Before sending a reviewer to check a worktree worker's commit, write git diff … to a file"); it was not followed, so another copy of the text would not help. Item 100 adds the launch-time check instead.
