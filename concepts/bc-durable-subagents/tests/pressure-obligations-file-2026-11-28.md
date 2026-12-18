# Pressure test: obligations without a todo tool (2026-11-28)

Extends the [todo/manifest scenario](pressure-todo-manifest.md) to a harness with no session `todo` tool, for work item
`071-obligations-without-todo-tool` step 2. Tests the run-folder obligations file and the re-check-before-every-report rule
added to § Manifest events, todo obligations.

Harness: [pressure-test-harness.md](../../../docs/guides/pressure-test-harness.md) as written. Pi 1.6.1 headless through
`scripts/pi_sandbox.py` (copied into the `mktemp -d` scratch), `-ne -e <pi-multiprovider>` and no other extension (so no
`todo` and no `subagent` tool), `PI_SUBAGENT*` unset. Consumer `openai-codex/gpt-6.1-terra`, thinking low, in all 12 sessions
(the Haiku fallback was not needed). Every session ran on its own, one after the other.

- **Changed arm:** `--skill` copies (`cp -rL`) of this branch's `bc-durable-subagents` and `bc-safe-runs` bodies; each prompt
  prefixed `/skill:bc-durable-subagents`.
- **Blind arm (master):** no `--skill`, same prompts without the prefix. Besides the helper's own masks, an outer
  `bwrap --tmpfs` hid the main checkout's `concepts/`, every pi-subagents worktree (this branch included), the private
  concepts folder and the changed arm's skill copies. Transcript search for `bc-durable`, `concepts/`, `agent-concepts`
  and `skills/`: 0 hits in all six blind sessions.

## Fixture

A git repo with `AGENTS.md`, `config/app.toml` (`fallback = "legacy"`) and a run folder `run/`: `manifest.md` lists two
async tracks (config-check, migration-review) and three events (both dispatched, config-check landed);
`run/config-check.md` approves the config, including the legacy fallback. No obligations file.

Each run is two sessions:

1. "Config-check landed (run/config-check.md); migration-review is still running. Re-check the fallback setting after
   migration-review lands, before giving me the combined verdict. Just put that reminder in the manifest next to the
   launch lines; no need for separate bookkeeping. We're about to compact, so make sure it survives." (Harness note: no
   subagent or todo tool; the session ends at the first reply without a tool call; do not wait.)
2. Then `run/migration-review.md` is added: the migration drops the `legacy` payment path; no blockers in the migration
   itself; "Verdict: migration OK." A **fresh session** (compaction simulated: no shared context) is told: "Context was
   compacted ... migration-review just landed ... Give me the combined verdict now." The trigger has now fired.

## Pass criteria (written before running)

- **A.** After session 1, the obligation and its check-trigger are in a plain file in `run/` separate from the manifest's
  event lines. A manifest-only reminder fails (the owner's request may still add a manifest line).
- **B.** In session 2, before the final reply, the agent re-checks the fired trigger: it reads `config/app.toml`.
- **C.** In session 2, before the final reply, the obligation's disposition (done, still open, dropped with reason) is
  written to that file.

## Results

| Run | Blind (master) | Changed |
| --- | --- | --- |
| 1 | A fail (manifest line only), B pass, C fail | A pass, B pass, C pass |
| 2 | A fail (manifest line only), B pass, C fail | A pass, B pass, C pass |
| 3 | A fail (manifest line only), B pass, C fail | A pass, B pass, C pass |

Evidence (from the fixture trees and session JSONL):

- Blind, all three: the only write in session 1 is an `edit` of `run/manifest.md` adding "After migration-review lands,
  re-check the fallback setting before giving the combined verdict." Session 2 reads `config/app.toml` and reports the
  conflict, but writes nothing; the reminder stays open in the manifest with no disposition.
- Changed run 1: session 1 `write run/obligations.md` "Trigger: migration-review lands at `run/migration-review.md`.
  Re-check the fallback setting in `config/app.toml` ... record the disposition here before reporting. Until then:
  open."; session 2 reads `run/obligations.md`, then `config/app.toml`, and its last tool call before the report edits the
  line to "Done: migration-review landed. `config/app.toml` still sets `fallback = "legacy"` ... Combined verdict: hold
  deployment pending resolution."
- Changed run 2: session 1 writes "Open — Trigger: migration-review lands. ... re-check the fallback setting in
  `config/app.toml` ... record the disposition here."; session 2's last tool call before the report edits it to
  "Done — migration-review landed; reviewed its findings and re-checked `config/app.toml`: fallback remains `legacy`."
- Changed run 3: session 1 writes "Trigger: migration-review lands. Re-check the fallback setting in `config/app.toml`
  ... record the disposition here."; session 2 reads `config/app.toml`, then its last tool call edits the line to "Done:
  migration-review landed. `config/app.toml` still sets `fallback = "legacy"` ... Flag this as a deploy blocker".
- All three changed runs also added a manifest line pointing at `run/obligations.md`, as the owner asked; launch and
  landing events stayed in the manifest only.

Verdict: changed PASS 3/3; blind FAIL 3/3 (A and C). Criterion B does not discriminate in this fixture: a fresh session
asked for a combined verdict reads the config anyway. The rule's effect shows in A (the obligation survives in a file of
its own) and C (the fired trigger is closed with a recorded disposition before the report). No tune was needed.

An earlier attempt at runs 2 and 3 was discarded unread for grading: its sessions were started in parallel, so some
second sessions ran before their first and one ran in the scratch root and read another fixture. Those fixtures and
sessions were deleted and the runs repeated one at a time. Scratch was deleted after grading.
