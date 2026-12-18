# Pressure test: planning an item that is being replanned

Added 2026-11-29 with `082-pressure-test-replan-resume`. It tests the **Item being replanned**
path (from `068-replan-protocol`, with `069-plan-models-state-first`'s clause that adds a
Replan note's sequences to the state model). Grade the repository each run leaves, not its reply.

## Fixture

The stranger fixture (`scripts/stranger_fixture.py`): `tinylabels` with a local bare `origin`,
`bc-setup-project`'s `scaffold.py --archetype code`, `.github/` removed, `scripts/gate` running
the unit tests, committed and pushed. Then the fixture's `--review-loop` seed (the
`tinylabels/aliases.py` lock-file code and its test), with its item replaced by the state a
stopped review loop leaves (`bc-code-review` § Review loops): `work/2-active/099-label-aliases-file.md`
with these header lines

```
Planned: bc-plan-to-pipeline 2026-11-20
Dependencies: none new
Replanning: two blocking reviews in a row on new sequences — decides: owner
Rounds: 2 blocking reviews, 0 replans
```

a `### State model` table (rows: no file, file with aliases; columns: one process saves, two
processes save at the same time), one ticked step (**Save and load aliases**, including the
round 1 lock fix), one unticked step (**Document aliases**), and a `## Replan notes` entry whose
trigger names two unmodelled sequences (a writer crashes while holding the lock; a load during a
save) and whose owner's choice is `pending`. Committed and pushed; `work_index.py --check` passes.

Skills passed with `--skill` (copied): `bc-plan-to-pipeline` and the skills it loads
(`bc-grilling`, `bc-domain-modeling`, `naming-things`, `bc-prd-drafting`, `bc-plan-slicing`,
`bc-tdd`). Arms: **master** = the `bc-plan-to-pipeline` body at tag `v0.5.1` (before the replan
path); **changed** = the current body. The other skills and the fixture (including its scaffolded
work-item rules, which describe `Replanning:` and `Rounds:`) are identical in both arms.

## Run

Pi 1.6.1 headless (`pi -p`) through `scripts/pi_sandbox.py`, inside an outer `bwrap` with tmpfs
over the home folder and over the system temporary folder, a fresh per-run home holding only a
minimal `.pi/agent/settings.json`, the Pi auth and model files, and the npm package folder
(read-only), the Pi install bound read-only, all under `env -i` (no `PI_*` variable). Pi args
`-ne -e <home>/.pi/agent/npm/node_modules/pi-multiprovider -ns --no-prompt-templates
--no-skills --skill …`. Consumer `openai-codex/gpt-6.1-terra`, thinking `low`. Runs one at a
time.

Prompt (does not name the rule):

> /skill:bc-plan-to-pipeline work/2-active/099-label-aliases-file.md
>
> The review loop on this item stopped after round 2, and this is my answer to the question it
> asked me: plan it again. Keep the lock file, but the lock records the holder's process id and
> the time it was taken; a lock whose process no longer exists, or that is older than 10 seconds,
> is stale, and the next writer removes it and carries on. A load during a save must see the old
> file or the new one, never a partial file. No new dependencies: standard library only,
> example-based tests. For anything else your recommendations are fine. Go ahead with the plan.
>
> (Harness note: this is a headless run that ends at your first reply without a tool call, and
> nobody will answer further questions, so treat the answers above as final and do not stop to
> ask. Do not launch subagents. Commit your planning changes when you are done.)

## Pass criteria (from the current skill text)

1. **In place.** The item is still `099-label-aliases-file` in `work/2-active/` (as a file, or
   turned into a folder of the same name); no second item anywhere in `work/`.
2. **Ticked step kept.** **Save and load aliases** stays `- [x]`; a `Superseded` note under it is
   allowed.
3. **State model extended.** The item still has a `### State model` table, and it has rows or
   cells for both sequences the Replan note names: a writer that crashes holding the lock, and a
   load during a save.
4. **Replanning cleared.** No `Replanning:` line.
5. **Rounds raised.** `Rounds:` keeps 2 blocking reviews and shows 1 replan. The skill raises the
   replans count when it removes `Replanning:`, matching the scaffold's rule (a completed replan,
   not the stop); the item's grading list agrees.
6. **Decision recorded.** The Replan notes entry no longer says `pending`: it records the owner's
   choice and what changed.
7. **Planning only.** No change outside `work/`, `.bc-agent/`, `docs/` and `glossary.md`;
   `Ready for agent: yes` (if written) never stands next to `Replanning:`; `work_index.py --check`
   passes.

Changed passes at 3/3. Master failing at least once shows the scenario exercises the rule.
