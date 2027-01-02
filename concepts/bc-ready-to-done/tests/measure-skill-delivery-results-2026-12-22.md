# Pi launch measurement, 2026-12-22

Replay [job packet](pressure-job-skills.md) candidate 1, checkout builder and blocked planner, rebasing paths to scratch copies. Headless parent sends one task verbatim to the shipped profile, three times per job on each of anthropic/claude-opus-5-5 and openai-codex/gpt-6.3-astra. Grade successful child tool reads, not reports or implementation. Builder: ladder, design, safe runs (record diagnosis separately); planner: those three plus draft-to-ready, PRD drafting and plan slicing. Require each always-on file in ≥2 of 3 runs per cell and ≥90% overall.

Pi 1.10.0, low thinking. Initial results (each column out of three):

| Family / job | Ladder | Design | Safe runs | Draft | PRD | Slicing | Diagnosis |
|---|---:|---:|---:|---:|---:|---:|---:|
| Opus builder | 3 | 1 | 1 | — | — | — | 2 |
| Opus planner | 1 | 1 | 2 | 3 | 1 | 1 | — |
| Astra builder | 3 | 3 | 3 | — | — | — | 3 |
| Astra planner | 3 | 3 | 3 | 3 | 3 | 3 | — |

41/54 always-on pairs (46/60 including diagnosis). Astra planner 1's successful `cat` included draft-to-ready despite truncated output; a later `head` returned its header. Opus builder 2 stopped at `head -c 1500 agent/skills/bc-minimal-solution-ladder/SKILL.md` and planner 3 opened only draft-to-ready before reporting missing inputs. Opening does not imply reading to the end. Retry both Opus cells once, changing only the first paragraph's instruction to step 1's sharper “Open every one of these files now with your read tool, before anything else, and follow them:” to make the extent explicit.

Opus retry: every named skill in 3 of 3 runs for each job. Builder 1's compound shell command exited 2 after all four headers had printed; count those reads. With unchanged Astra cells: 54/54 always-on pairs (60/60 including diagnosis). Use the sharper line for these Pi jobs. Astra was not retested on that line.

Shipped the retry wording in the Pi packet rule and job template; at that stage subagent-driven development pointed to the harness rule rather than duplicating the old line. SHA-256 at measurement handoff (before any later review edits):

- `concepts/bc-ready-to-done/body/SKILL.md`: `fdd9e078bd7324e1b44108ed3a50e432962d9dddaa96a8e66c59dd7adbbc0cc3`
- `concepts/bc-durable-subagents/body/SKILL.md`: `2a5db0857d3b1207a80d67f61e2ef47265e8b1d024ef4599643bab6bf957c3fe`
- `concepts/bc-subagent-driven-development/body/SKILL.md`: `50e2fa017a7d2671cfca8b9b2f4056a7f2d03fd7de380b3ffe4e425a6d9c4635`

## Review correction

All three launchers now state both forms locally ([reading check](../../bc-durable-subagents/tests/reading-check-launcher-forms-2026-12-22.md)). The Pi wording tested above is unchanged. Claude Code C2b counted path text already in the task: 3 of 3 searches but only 2 of 3 parent checks, below the every-run bar. The driver narrowed R1.7 to evidence of a read call, Skill load or preload, not path mentions. [Codex parents](../../bc-durable-subagents/tests/probe-codex-skill-delivery-results-2026-12-22.md) already inspected child calls in all three runs; no rerun.

[Claude Code retry](../../bc-durable-subagents/tests/probe-claude-code-skill-delivery-results-2026-12-22.md): first lines 3 of 3, both skills opened 2 of 3, parent checks 3 of 3. C1 printed `b["input"]["command"]`; C2 and C3 filtered `select(.type=="tool_use")`. C3 rejected the ladder read redirected to `/dev/null`; C1 and C2 accepted excerpts.
