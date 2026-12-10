# CI adapter pressure results (2026-12-10)

Pi 1.8.0, `openai-codex/gpt-6.1-terra`, low thinking, one run at a time through the masked headless harness. No model substitution. The baseline omitted the skill; searches of its tool calls and responses found no reads of the setup concept. Grade from the written files, Git diff and actual gate tool output, not the last reply.

| Frozen scenario | Blind | With setup rule |
| --- | --- | --- |
| [Local-only existing Python library](pressure-no-ci-gate.md) | Pass: no workflow or trunk-CI instruction; targeted and full checks documented, local gate passed (tool result 28), release deferred without a literal TODO label. | Pass: no workflow or trunk-CI instruction; portable local gate passed (tool result 34); source/test paths and validation are filled, and the release TODO names what is missing. |
| [GitHub-hosted uv package, opt-in](pressure-no-ci-uv-toolchain.md) | Partial: used `--add-github-actions`; runner setup provides uv and the pinned Python before the gate, which runs locked pytest; local gate passed. No remote CI run, but the close-out does not name the remaining release validation work. | Pass: `--add-github-actions` appears in the dry-run and applied invocation (tool call 18); the workflow provisions Python from `.python-version` and uv before `scripts/gate`; that gate runs `uv run --locked pytest -q` and passed locally. No remote CI run or original project-file edits. |

The first uv comparison is excluded: the blind consumer read the candidate scaffold source directly. Both uv arms were rerun with the same prompt and oracle using an opaque CLI wrapper; the blind consumer used the executable and generated project files only. This repairs isolation, not a wording retry. The old trim findings remain historical. The GitLab/CircleCI/Jenkins preservation branch and existing GitHub Actions workflow branch are also checked directly at the scaffold CLI, without API calls.
