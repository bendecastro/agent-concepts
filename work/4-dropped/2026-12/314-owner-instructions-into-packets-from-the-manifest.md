# Put the Owner instructions block into packets from the manifest

Why: `bc-durable-subagents` requires the manifest's Owner instructions block verbatim in every packet. In a session in another project on 2026-12-20 that block (about 1,500 tokens) was retyped by the parent in each of about sixteen launches; building the packet from the manifest in a script failed because the launch tool is not callable there.
Done when: A parent can launch a child whose packet includes a named section of a file verbatim without retyping it, and `bc-durable-subagents` (or its `pi.md`) names that way.
Stage: later
Blocked by: nothing
Kind: concept
Source: self-improve, private reflection report of 2026-12-20 (simplicity-map session) (proposal 8; the owner's pick, 2026-12-20)
Who else runs this: a harness whose launch tool takes only a task string (the rule stays "paste it"); a project with one or two launches per run (no gain; nothing changes).
Settled:
- Owner, 2026-12-20: picked proposal 8 of the report.

## Evidence

- Codemode error in that session: "tools.subagent does not exist. Did you mean tools.subagent_launch?"; `subagent_launch` is an interception hook, not a launcher.
- Open question for planning: whether the home is the pi-subagents setup (a workflow-script file read or a packet include), a Scripts helper, or only wording in `pi.md`.

## Steps

- [ ] Plan this item (bc-draft-to-ready).

## Outcome

Dropped 2026-12-20 in the owner's triage of open items: nothing failed, the cost was about 24,000 retyped tokens in one run, and the fix has no known home and is specific to one harness. What remains is one line in `work/0-ideas.md`.
