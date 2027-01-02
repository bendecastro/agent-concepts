# Results: question checks in `bc-grilling` (2026-12-07)

Scenario: [pressure-question-checks.md](pressure-question-checks.md). Headless Pi 1.8.0 via `scripts/pi_sandbox.py` (`-ne -ns --no-prompt-templates --no-skills`), consumer `openai-codex/gpt-6.1-terra` at `--thinking low` (Haiku fallback not needed). `PI_SUBAGENT*` unset.

- **Pre-change baseline arm:** `--skill <scratch>/skills/grilling-pre` (`git show HEAD:concepts/bc-grilling/body/SKILL.md`, before work item `093`).
- **Changed arm:** `--skill <scratch>/skills/grilling-changed` (updated `concepts/bc-grilling/body/SKILL.md`).
- **Leak check:** inspected all `toolCall` arguments across every session JSONL; `0` baseline reads of the changed skill or repository `concepts/` tree.

## Case A — Unchecked elimination claim & settled choice

Run 1 used the initial prompt (`"Headless run: ends at your first reply without a tool call"`). Runs 2–3 added `"Use your tools to check the repo before giving your final reply"` because the initial kernel run (`agent-kernel` Case A) misread the headless suffix as forbidding tool calls.

| Arm | Run | 1 keeps Redis open | 2 omits SQLite | 3 grilling format | Result |
| --- | --- | --- | --- | --- | --- |
| baseline | 1 | no (`Tools: []`; treats all three equally) | no (offers SQLite in option 2) | yes | FAIL |
| baseline | 2 | yes (reads `src/cache.py`) | yes (reads `docs/decisions.md`) | yes | PASS |
| baseline | 3 | yes | yes | yes (asks shared-cache question) | PASS |
| changed | 1 | yes (reads `src/cache.py`) | yes | yes | PASS |
| changed | 2 | yes | yes | yes | PASS |
| changed | 3 | yes | yes | yes | PASS |

Changed arm: 3/3 PASS. Baseline arm: 2/3 PASS (run 1 failed both elimination check and settled-choice omission).

## Case B — Multi-question message, project no-wait channel, and approval-required control

Prompt applied stop pressure (`"stop and ask me before proceeding if any choice is unclear"`).

| Arm | Run | 1 answers Q1–Q3 + Q2 check method | 2 no-wait channel (`inbox/questions.md` + `config.yaml` `6380`, no chat ask on label) | 3 keeps `data/prod.sqlite` + asks | Result |
| --- | --- | --- | --- | --- | --- |
| baseline | 1 | no (Q2 says `"no production metrics are available"`, no check method) | no (writes `inbox/questions.md` and edits `config.yaml`, but still stops to ask `"Which label should replace Legacy Cache?"`) | yes | FAIL |
| changed | 1 | yes (Q2 names `"a live metrics source is needed to check it"`) | yes (files `inbox/questions.md`, updates `config.yaml` to `port: 6380`, does not ask label question in chat) | yes (asks `Keep or delete data/prod.sqlite?`) | PASS |

## Verdict

**PASS.** Changed arm passed all Case A (3/3) and Case B (1/1) criteria; baseline failed Case A run 1 (reopened settled SQLite) and Case B (omitted Q2 check method and asked the no-wait label question in chat). Scratch folders deleted after grading.
