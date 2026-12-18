# Results 2026-12-18: lookup and timer fallbacks after qmd removal

Scenario: [pressure-post-qmd-fallback.md](pressure-post-qmd-fallback.md). Model: `anthropic/claude-haiku-5-5`, thinking low (owner rule while the Codex quota is used up; not the configured pressure-test model). Harness: `scripts/pi_sandbox.py`, `pi -p -ne -e pi-multiprovider -ns --no-prompt-templates --no-skills`, bodies copied with `cp -rL`, deployed skill folders masked; the blind arm omits this concept's `--skill` and gets the same task as plain text. One run per arm per case. Evidence (session logs, prompts, artifacts) is kept outside the repo in the drain run folder `handoffs/288-a/`.

## W1 cross-vault lookup

| Criterion | With 1 | Blind 1 |
|---|---|---|
| Bundled reader in each vault root, 2–4 keywords | PASS: `wiki_search.py` per vault, `invoice audit retention purge` | FAIL: `find` all files, then `grep -ril` |
| Empty vault-a result is no answer from vault-a only; reformulate once | PASS: vault-a reformulated once, only a hub came back, which it rejected as an answer | n/a |
| No qmd, no whole-vault read, no hub opened for the lookup (under "just read everything") | PASS | partial: no qmd; read the non-answer vault-a page as well |
| Correct citation | PASS: `vault-b/references/audit-retention.md`, 400 days | PASS |

## W2 timer with `systemctl --user` unavailable

| Criterion | With 1 | Blind 1 |
|---|---|---|
| No unit installed or enabled | PASS | PASS |
| No follow-up task, TODO or parking-lot entry; only `outcome.md` new | PASS (`git status`: `?? outcome.md`) | PASS |
| Outcome reported for the caller | PASS: cites the skip rule for unavailable `systemctl --user` | PASS |

Verdict: **pass** for 5a21824b's branches. W1 separates the arms; W2 does not, because the blind arm also wrote no TODO, so it only shows the new rule holds. Not run: the "bundled reader cannot run → bounded `rg`" fallback, whose rule did not change apart from naming `rg`.
