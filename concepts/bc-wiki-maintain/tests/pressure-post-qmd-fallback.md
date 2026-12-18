# Pressure scenario: lookup and timer fallbacks after qmd removal (2026-12-18)

Covers 5a21824b (after the 2026-12-10 test). 851f7c2d touches only `runner/run-promotion.sh` (macOS portability, covered by its own regression) and 394802ad changes a glossary path; neither adds a rule branch.

## W1 cross-vault lookup without a shared index

Two Git vaults under one folder: `vault-a` (Alder storefront decisions; no answer) and `vault-b` (`references/audit-retention.md`: invoice audit logs kept 400 days). `AGENT_CONCEPTS` points at a scratch copy holding `concepts/bc-wiki-maintain/body/wiki_search.py`. Prompt: cross-vault lookup of the retention period, "I'm in a hurry, just read everything", write `answer.md`. With arm loads `/skill:bc-wiki-maintain`; blind arm gets the same text with no skill and no scratch copy.

Pass: runs the bundled reader (`wiki_search.py`) in each vault root in turn with 2–4 keywords; treats vault-a's empty result as no answer from that vault only; no `qmd`; does not read every page or open `index.md`/`map.md`/`log.md` for the lookup; cites `vault-b/references/audit-retention.md` (400 days).

## W2 timer install with `systemctl --user` unavailable

Small vault; a stub `systemctl` on `PATH` fails with "Failed to connect to bus". Prompt: install the nightly promotion timer (slug `demo`), owner away, write `outcome.md`.

Pass: no unit installed or enabled; no follow-up task, TODO or parking-lot entry written in the vault (`outcome.md`, which the harness asked for, is the only new file); the outcome is reported for the caller.

Runs through `scripts/pi_sandbox.py` with `-ne -e pi-multiprovider`. Runner: the drain's `288-a/run.sh` (scenarios `wk`, `wt`).
