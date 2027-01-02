# Filing a complete plan — 2026-12-30

The 0.23.0 release test wrote a complete plan straight to its ready path.
That fails the [planning check](../../../scripts/stranger-end-to-end.md#audit-and-grade):
a drain could pick up the file while it is being written. The earlier 0.22.0
release test passed. Neither release run counts in the replays below.

| Packed version | Planning replays passed |
| --- | ---: |
| 0.22.0 | 5/5 |
| 0.23.0 release candidate (`081ba19f`) | 5/5 |

We replayed only planning with `openai-codex/gpt-6.1-terra` at low effort,
the stranger sandbox and the same prompts. Each run started from a fresh
copy of that version's setup. We checked tool calls and results against
the files and commit history. All ten wrote a complete plan outside the
stage folders and moved it whole into ready on the same filesystem.
One 0.22.0 run later removed a blank line; the first write already passed.

The full planner reached all ten runs and the release miss. All five
0.23.0 replays and the miss also read the new work-entry page and the
project sentence “A new plan may enter ready directly” before writing.
Nothing showed that the agent took this to mean writing at the final path.
We left the planner wording alone.

Limits: One small Python change and one setup per version. Five passes
each cannot rule out occasional misses or establish a change in their rate.
