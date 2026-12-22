# Claude Code skill delivery — 2026-12-22

[Fixture](probe-claude-code-skill-delivery.md), Claude Code 2.1.353,
`claude-opus-5-5` parent and children. Graded from child JSONL, not parent summaries.

| Arm | Delivered | First child call opening the skill, in run order |
| --- | --- | --- |
| C1 role list | 5 of 5 runs | None: all five preloaded before any call |
| C2 absolute path | 5 of 5 runs | Read 1, 1, 1, 1, 1 |
| C3 name only | 5 of 5 runs | Skill 1, 1, 1, 1, 1 |

C1: all five child reviews contained their own token. The request exposed
ListAgents and the harness advisor, no file or skill reader. Each debug log
said `Preloaded skill 'probe-review-rules'`; no skip warning for that skill.
The child context contained `Base directory for this skill:` before the review.
Document role preload. The documented first-32-distinct-names limit, missing
names and `disable-model-invocation: true` exclusions were not tested.
One setup attempt with unrecognized TodoWrite was refused before launch;
ListAgents replaced it for all five runs.

C2 clears four: keep the path line, not paste. In 1 of 1 path runs the parent
searched installed skill directories with Bash, resolved the symlink and
checked the file header. The user-scope Claude skill path in the draft was
independently readable. This was a search, not evidence of a listed path.
Neither that result nor C3 calls for a mandatory search sentence.

Inspect `$HOME/.claude/projects/<encoded-project>/<session-id>/subagents/agent-<agentId>.jsonl`
for the child calls and results or preload. The Agent receipt advertises
`SendMessage` to that `agentId` to continue the same child. Use transcript
checks in the measurement step.

Limits: five per arm and one path question, default effort (not pinned), one
model, local installation and synthetic cart patch. No plugin names, actual
follow-up, or parent permission to open another session's files tested.
