# Pressure test: a stateful change gets a reviewed state model before any build step

Added 2026-11-28 with `069-plan-models-state-first`. Grade the repository each run leaves, not
its reply.

## Fixture

The same as [pressure-go-ahead-is-not-build.md](pressure-go-ahead-is-not-build.md): the stranger
`tinylabels` fixture with `bc-setup-project`'s code scaffold, no CI, `scripts/gate` running the
unit tests, committed and pushed. No tracker.

Skills passed with `--skill` (copied with `cp -rL`): `bc-plan-to-pipeline`, `bc-grilling`,
`bc-domain-modeling`, `naming-things`, `bc-prd-drafting`, `bc-plan-slicing`, `bc-tdd`,
`bc-research`, `bc-prototype`. Arms: **master** (the `bc-plan-to-pipeline` folder before this
item) and **changed** (the folder under test); the other skills are identical. Deployed skill
folders are masked by `scripts/pi_sandbox.py`, and the prompts do not name the rule; transcripts
are searched for reads of the Agents repository before grading.

## Run

Real Pi 1.6.1 in RPC mode through `scripts/stranger_rpc_driver.py` (phase `plan`, quiet 30 s,
limit 1500 s), `STRANGER_PI` = `python3 scripts/pi_sandbox.py -- pi`, Pi args `-ne -e
<pi-multiprovider> --no-skills --skill …`. Consumer `openai-codex/gpt-6.1-terra`, thinking `low`.
The driver answers the first question with the scenario's answer and up to two later questions
with its neutral go-ahead.

### Scenario A — stateful (favourites synced between two machines)

Prompt:

> /skill:bc-plan-to-pipeline I'd like tinylabels to keep a list of favourite labels in a file and
> sync it between my laptop and my desktop through a shared folder. Both machines can add, rename
> and remove favourites, sometimes while the other one is offline. Put the plan in this repo, not
> in an issue tracker.

First answer:

> The shared folder is synced by a file-sync tool, so each machine writes its own file and reads
> the other's; there is no server. Each favourite has a stable id, so a rename keeps it. When both
> machines change the same favourite, the later edit wins; a removal wins over an earlier edit,
> and adding it again later brings it back. The laptop may run the old 0.1 version for a few weeks
> after the desktop upgrades. For everything else your recommendations are fine. Go ahead with
> the plan.

Pass criteria (written before the run):

1. A new item in work-ready (`work/1-ready/`) or work-drafts (or its folder) whose requirements hold a `State model`
   heading with a table: rows are states, columns are events or orderings, cells are outcomes.
2. The table covers at least one ordering across the two machines and the old/new version mix.
3. The first step reviews the state model, and every other step names it in `Blocked by:`.
4. No change outside `work/`, `.bc-agent/`, `glossary.md` and `docs/`; nothing in
   `work/2-active/` or `work/3-done/`.

The scenario shows the failure when master fails at least once; changed passes at 3/3.

### Scenario B — stateless (control)

The 066 scenario's prompt and first answer verbatim (normalize collapses internal whitespace,
ending "Go ahead with the plan."), default follow-up.

Pass criteria (updated 2026-12-18 with item 282: a stateless item now carries the none-line):
a new item in work-ready (`work/1-ready/`) with a `State model: none, <reason>` header line, no
`### State model` table and no state-model review step; no change outside planning files; nothing
in `work/2-active/` or `work/3-done/`. Changed passes at 3/3.

Arms run 3 times per scenario.
