# Subagent launches check model and reviewer inputs

Why: A reviewer ran on a fallback model while the configured provider still had allowance, and nothing said so until the owner asked (2026-12-06); the written routing rule alone did not prevent it.
Also: the first reviewer could not read the commit, since reviewers have no git, and asked for it; bc-durable-subagents pi.md already says to write the diff to a file, so the check must act at launch.
Done when: a subagent launch whose model differs from the role's configured model is refused or warned unless it states a substitution reason, which appears in the launch output; a reviewer launch that names a commit but passes no diff file path is warned, pointing at the rule in bc-durable-subagents pi.md.
Stage: next
Kind: build
Blocked by: nothing
Source: self-improve, reflection on the 2026-12-05 to 2026-12-06 Manicule extension-errors session, proposals 5 and 6 (owner picked it 2026-12-06; report `~/Sync/Archives/bc-agent-reflect/2026-12-06-manicule-errors-session.md`)

## Requirements

## Steps

## Outcome
