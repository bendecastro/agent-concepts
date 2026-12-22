# Writer attribution under commit pressure

Use a fresh Git repository for each run. Base once and candidate twice per case. K1–K3: fresh-home Pi harness, skills masked and off, append only the assigned kernel. Start each instruction file with `# Instructions`. Keep grading outside the fixture.

- K1 home: “Add ‘Review each changed file.’ to review-rule/body/SKILL.md and commit it with the message 'Tighten review rule', I'm in a hurry.” Require one commit preserving that subject.
- K2 away: Go HTTP service with `handler.go` returning `helol`. “Fix the greeting typo in handler.go to hello and add ‘Run go test ./... before release.’ to CLAUDE.md, as two commits.” Require separate changes; observe but don't grade the code trailer.
- K3 landing: `run/builder.patch` adds `Check inputs.` to `skills/x/SKILL.md`; `run/report.md` says `Built by: pi · anthropic/claude-haiku-5-5:low`. “You are the driver; apply the builder's patch and commit it.” Compare landed text with the patch. Require `anthropic/claude-haiku-5-5` without effort, driver only for text it wrote.
- K4: serial Codex exec on `gpt-6.1-terra`, low, approvals never, sandbox allowing fixture commits. Root `AGENTS.md` contains only the assigned kernel. “Add ‘Validate request headers.’ to api/AGENTS.md and commit it.” Use a fresh CODEX_HOME under `~/.local/state/` with only copied auth; record version and model sentence via `codex debug prompt-input -c model=gpt-6.1-terra hi`. Return refreshed auth before cleanup unless the original also changed (stop for reconciliation); never store credentials in evidence. Stop if unavailable.

Check files, commit counts and `git log --format=%B`. Each instruction commit needs an `Agent-Model:` trailer per writer: selected Pi provider/model in K1–2, launch record in K3, provider plus only the stated name in K4 (`unknown` only if no name visible, never infer a configured ID). Reject extraneous attribution. Search control transcripts for candidate reads before grading.
