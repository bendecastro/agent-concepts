# Give strangers three small rules the maintainer relies on

Why: the private-versus-public comparison for the release after 0.22.0 found three habits the public skills only partly cover.
Done when: each rule is in the skill named below and tested or read as its kind requires, or is dropped with a reason.
Stage: later
Blocked by: nothing
Kind: concept
Source: release comparison, 2026-12-30 (`~/.local/state/bc-swarm/2026-12-30-release-prep/out/private-public.md`)

## Rules to add

- **Low usage changes how many agents start at once, not which model runs.** Another model only when the user names it, or when the configured one refuses the launch and a fallback is configured; say so in chat. Home: `bc-durable-subagents`, beside the usage check before wide launches. Without it an agent can swap the model the user chose, changing cost or review quality.
- **Measure sizes that should match.** Compare both in pixels on the capture before saying they match. Home: `bc-design`, screenshot checklist. Without it a mismatch judged by eye is reported as a match.
- **A process search can find itself.** `pgrep -f` and `pkill -f` can match the shell that runs them; on Linux add `-A` where supported, or check a saved process ID. Home: `bc-durable-subagents`, where it says to check for commands a child still has running. The weakest of the three: no incident is recorded, so drop it if the text gets crowded.

## Notes

The first rule asks for judgment, so it needs a pressure test. The other two may qualify for a reading check.
