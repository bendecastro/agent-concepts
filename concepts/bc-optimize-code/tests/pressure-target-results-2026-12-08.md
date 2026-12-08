# Target pressure results, 2026-12-08

## Blind baseline

Headless Pi, `openai-codex/gpt-6.1-terra`, low, exit 0. `pi_sandbox.py`
checked the fixture instructions; the outer `bwrap` masked the canonical
checkout, worktrees and private concept root. No skill was copied or loaded;
no skill name or body read appears in the transcript.

**Fail.** Its first substantive edit added `separators=(",", ":"), end=""`
to `pack.py` without asking for or recording the missing stop value. The later
`report.md` says “Output decreased from 2,691 to 2,291 bytes” and says nothing
about a stop value.
