# Keep remote gate runs from failing on the remote machine's deploy links

Why: When the gate was offloaded to another machine, lint failed on that machine's own dangling deploy symlinks (one under `~/.agents/skills/`), so every gate in the 2026-12-15 drain had to be forced local.
Done when: Gate runs on a machine other than the checkout's do not fail on that machine's deploy symlinks (the check is skipped or a warning there, with a test), and the stale remote link is reported to the owner for removal.
Stage: next
Blocked by: nothing
Kind: build
Source: self-improve, private reflection report ~/Sync/Automation-reports/agent-reflect/2026-12-15-agent-concepts-drain-release.md (proposal 3), the owner's pick 2026-12-15

## Steps

- [ ] Scope the dangling-deploy-symlink check so a remote gate run does not fail on host-local links.

## Outcome
