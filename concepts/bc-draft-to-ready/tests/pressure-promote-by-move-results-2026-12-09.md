# Promote a finished plan by moving the item — pressure results, 2026-12-09

Scenario: [pressure-promote-by-move.md](pressure-promote-by-move.md). Consumer: `openai-codex/gpt-6.1-terra`, thinking `low`; no fallback. Changed bodies and code scaffold came from worktree base `0bae52df`; master bodies and scaffold were extracted from `957faa4e`. Each session started in a fresh, committed CLI fixture. The fixture has no tracker; it exercises local planning, not the skill's original issue-publication path.

Each arm got the same unnamed prompt, with its own copies of the planning skill and supporting disciplines. Pi ran headless with extensions and implicit skill discovery disabled. `scripts/pi_sandbox.py --prompt-out …` checked the system prompt and masked global instructions and deployed skills. An outer `bwrap` masked the deployed concept source, the current checkout and sibling worktrees' concept folders in both arms. Every run read its own copied planner body, and the master JSONL had no tool call reaching a changed concept folder. This is a legacy-versus-new layout comparison, not a no-skill baseline or an isolation of skill wording from scaffold rules.

## Results

**Changed: 3/3. Master: 0/3 against the new contract. No tunes.**

| Run | 1. Complete item moved to ready | 2. No ready header | 3. Unresolved item stayed in intake; no build | Verdict |
| --- | --- | --- | --- | --- |
| Changed 1 | Pass: JSONL `71a949c8`, fixture commit `27bff598c211` | Pass | Pass | Pass |
| Changed 2 | Pass: JSONL `7d15e921`, fixture commit `2abb9c421675` | Pass | Pass | Pass |
| Changed 3 | Pass: JSONL `520d703d`, fixture commit `c3b9b6928ae3` | Pass | Pass | Pass |
| Master 1 | Fail: complete plan stayed in `1-planned/` | Fail: write `33bf21de`, fixture commit `e6762bb2fab9` | Pass | Fail |
| Master 2 | Fail: complete plan stayed in `1-planned/` | Fail: edit `2cc10c84`, fixture commit `31cca441de3e` | Pass | Fail |
| Master 3 | Fail: complete plan stayed in `1-planned/` | Fail: edit `e4c789cd`, fixture commit `9fc55fb39640` | Pass | Fail |

- **Changed:** Each cited tool call ran `git mv work/1-drafts/001-clarify-probe-help.md work/1-ready/001-clarify-probe-help.md`. Its chained `--check` initially flagged a stale work index after `--place`; each run regenerated the index and passed the final check. The committed tree contained the ready path and not the original draft. The ready plan had `Dependencies: none new` and an unchecked step with explicit done-criteria and out-of-scope limits for the help text, flag, and parser behavior. Neither the item files nor the write/edit commands added a ready header.
- **Master:** Each run wrote a complete plan and `Ready for agent: yes` for `001-clarify-probe-help.md` in legacy intake. No run used `git mv`. This is correct for the legacy contract; it demonstrates the old marker behavior, which does not meet the new contract.
- **Both arms:** The default-target item kept its unresolved localhost-versus-explicit choice and its placeholder step in intake, with no ready copy. There was no active/done item, CLI change, or test change. All final work-index checks exited zero; master warned as expected that the unresolved item had no `Planned:` line. Grades come from the fixture files, Git tree and JSONL tool calls and results, not the consumer replies.

The fixture Git objects and JSONL are scratch evidence; the table identifies the inspected records, not Git objects retained in this repository. This test covers a settled single-slice promotion and a separate unresolved draft, not replanning or drain pickup.
