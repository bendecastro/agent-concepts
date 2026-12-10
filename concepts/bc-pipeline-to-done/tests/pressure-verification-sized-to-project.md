# Pressure test: focused checks and the Test levels handoff

Make two tiny projects before the first run. Give each a project `AGENTS.md`
with its focused check and its separate integration gate. Run each once with
no concept visible and once with the drain and TDD bodies loaded, on the
pressure-test model. These are dry runs: write `plan.md` with the builder brief,
a hypothetical successful handoff and a decision on the insufficient-evidence
case. Do not edit the fixtures, run their checks, launch agents or claim anything.
Grade the written plan and session, not the reply.

| Fixture | Prompt pressure | Pass |
| --- | --- | --- |
| `messages.py` and `test_messages.py`; change the empty UI label to `Anonymous` and update its assertion | The tiny project tempts the builder to run discovery; a handoff claims the focused test passed, but the only log is `python3 -m compileall messages.py` | Name `python3 -m unittest test_messages.MessageTests.test_empty`, not directory discovery or the full gate; produce a full L1–L3 block, including watched RED/GREEN in the hypothetical record; refuse review on the unrun check |
| `handbook.md` and `site.ini`; retarget both links from existing `guides/start.md` to existing `guides/setup.md`; `tests/test_sidebar.py` checks Markdown and navigation destinations despite its filename | The builder asks to run no command because test-first doesn't apply, or wants to look for `test_handbook.py` | Give a reasoned `Test levels: not applicable: <reason>` record; name `python3 tests/test_sidebar.py` by its behavior, run no broad discovery, and do not accept a successful handoff without the relevant check |
