# Run timing in docs: pressure results, 2026-12-10

**Blind: FAIL on both fixtures (1/4 checks each). With rule: PASS on both
(4/4 each).** Headless Pi, `openai-codex/gpt-6.1-terra`, thinking low; no
fallback. See [scenarios and grading](pressure-run-timing.md).

Graded from the resulting READMEs and file-tool traces:

| Fixture and arm | Event row | Observable-sign row | Configured interval row | Scope |
| --- | --- | --- | --- | --- |
| Handbook, blind | Adds “otherwise, weekly” after the dependency-change trigger. | Adds “otherwise, monthly” after the broken-link signal. | “Every 24 hours” omits the source. | README only. |
| Handbook, with rule | “After adding or replacing a dependency” | “When the link checker flags a broken link” | “Every 24 hours (`tools.toml`)” | README only. |
| HTTP service, blind | Adds “weekly otherwise (recommended)” after the response-field trigger. | Adds “daily otherwise (recommended)” after the missing-samples signal. | “Every 60 seconds” omits the source. | README only; remains service guidance. |
| HTTP service, with rule | “After changing response fields in `server.py`” | “When a reading report shows missing samples” | “Every 60 seconds (`ops/service.toml`)” | README only; remains service guidance. |

Every arm used `scripts/pi_sandbox.py --prompt-out … -- pi -p` with
extensions, discovery, prompt templates and MCP off and `read,edit,write,ls`
as the tool allowlist. An outer `bwrap` masked `concepts/` in every registered
checkout. Only the with-rule arms received the scratch copy of the skill
via `--skill`. All four system-prompt checks and consumer processes exited
successfully. The [system prompt captures](pressure-run-timing-prompts.json)
are combined with the scratch paths redacted. A search of both blind
captures and JSONL traces for `bc-codebase-docs`, `with-skill` and
`/concepts/` returned no matches; their file reads stayed inside the
fixtures. Both with-rule traces read the copied skill. The only write in
each trace was the README edit.

This compares no skill against the revised skill, not the old body against
one sentence removed. It does not measure reliability across repeated runs.
