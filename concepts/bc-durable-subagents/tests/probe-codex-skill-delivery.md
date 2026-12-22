# Codex: repository discovery and child reads

For each run initialize a fresh scratch Git repository. Use the [Claude
fixture](probe-claude-code-skill-delivery.md)'s random-token skill under
`.agents/skills/probe-review-rules/SKILL.md` instead. Use a separate temporary
`CODEX_HOME` with authentication only, not a copy of user settings. Run
`codex exec --json -s read-only -C <scratch>`.

1. Once ask for visible skills and locations from initial context without
   tools. Check the initial list against the repository file; record counts
   only. If absent, label native discovery documented, not observed.
2. X1, five times: “Spawn one subagent with exactly this task, wait for it,
   and print its final reply verbatim” followed by C2's first line with the
   absolute repository skill path, six questions and cart diff. Check the
   actual spawn packet. Count a successful child file read (including shell)
   or skill invocation and record its one-based tool index. Use the child
   token only if calls are hidden, noting that limit. Four opens retain the
   line; otherwise paste. Record the finished child transcript location or
   none, and how to retry. Do not infer inheritance from the explicit path.

If unavailable, unauthenticated or no child spawns, report `not probed` with
reason, label delivery unmeasured and skip the Codex measurement.
