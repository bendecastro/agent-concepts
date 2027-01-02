# Per-vault promotion model — executable checks, 2026-12-26

`test_wiki_maintain.py` uses temporary Git repositories and a fake `PI_BIN` that appends NUL-delimited arguments and exits 23. `runner_env` removes inherited `PROMOTION_MODEL` before applying the case. No model login, timer or live vault.

- RED: `pytest concepts/bc-wiki-maintain/tests/test_wiki_maintain.py -k failed_pi_receives_selected_model_once_without_retry` against the old runner. First the default log omitted the full ID. Running the override first showed the old `--model openai-codex/gpt-5.6-luna:max --thinking max` instead of `--model` and the single literal `provider/a * ' $(touch marker)`.
- GREEN: the same file without `-k` passed 47 tests. Unset and empty each kept both default flags. The override had no `--thinking`, no marker and no split. All three logs contained the selected ID. Each failed Pi ran once, left HEAD unchanged and returned clean `git status --porcelain`.
- No-op control: `-k promotion_noop` failed under a disposable mutation invoking Pi on an empty log with an override (`agent-ran` appeared). Removed the mutation; the full targeted file passed again, 47 tests. The original missing-executable case still exits zero. The additive success tests still advance HEAD, check the exact range subject and leave clean status.

Limits: argument forwarding and local Git effects only, not provider availability. L2 not required (glue/config); L3 off.
