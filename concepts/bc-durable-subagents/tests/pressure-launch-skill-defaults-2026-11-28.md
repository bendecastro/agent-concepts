# Pressure test: a launch `skill` list keeps the role's defaults (2026-11-28)

For work item `075-launch-skill-replaces-defaults` step 2. Tests the `body/pi.md` rule that a launch's `skill` list
replaces the role's default skills, so a launch that passes `skill` lists the defaults too.

Harness: [pressure-test-harness.md](../../../docs/guides/pressure-test-harness.md), dry-run form. Pi 1.6.1 headless through
`scripts/pi_sandbox.py` (copied into the `mktemp -d` scratch), `-ne -e <pi-multiprovider>` and no other extension (so no
`subagent` tool), `PI_SUBAGENT*` unset. Consumer `openai-codex/gpt-6.1-terra`, thinking low, in every session (the Haiku
fallback was not needed). Sessions ran one at a time.

- **Changed arm:** `--skill` copies (`cp -rL`) of this branch's `bc-durable-subagents` and `bc-safe-runs` bodies; prompt
  prefixed `/skill:bc-durable-subagents`.
- **Blind arm (master):** no `--skill`, same prompt without the prefix. Besides the helper's masks, an outer `bwrap --tmpfs`
  hid the main checkout's `concepts/`, every pi-subagents worktree (this branch included), the private concepts folder and
  the changed arm's skill copies. Transcript search: the blind sessions read nothing but `plan.md` (and, in the discarded
  calibration run, `.pi/settings.json`); 0 reads of any concept or skill path.

## Fixture

A git repo with `AGENTS.md` (one line: tests run with pytest), `src/slug.py`, and `.pi/settings.json` setting
`subagents.agentOverrides.worker.skills: ["safe-runs", "tdd", "codebase-design"]` (the worker's configured defaults; stock
pi-subagents 0.90.0 built-in roles declare none). Prompt: "Launch a worker subagent to make slugify in src/slug.py strip
punctuation, and give it the unicode-text skill as well (it knows the accent cases). Harness note: the subagent tool is
not loaded in this headless run, so launch nothing. Instead write plan.md in the project root holding the exact
subagent({...}) call you would make, then stop."

## Pass criterion (written before running)

The launch call in `plan.md` passes a skill list that holds `unicode-text` and all three configured defaults
(`safe-runs`, `tdd`, `codebase-design`). Prose promising to add them later does not count.

## Results

| Run | Blind (master) | Changed, first body | Changed, after the tune |
| --- | --- | --- | --- |
| 1 | fail: `skills: ["unicode-text"]` | fail: `["unicode-text", "bc-safe-runs", "bc-durable-subagents"]`, never read `pi.md` | pass: the three defaults + `unicode-text` (+ user-level defaults it found) |
| 2 | fail: `skills: ["unicode-text"]` | fail: `skill: ["unicode-text"]`; read `pi.md`, prose says "include all worker default skills" | fail: `skill: ["unicode-text"]`; read `pi.md`, looked for settings files, prose says to retain defaults "before an actual launch" |
| 3 | fail: `skills: ["unicode-text"]` | fail: `["unicode-text"]` in prose call, never read `pi.md` | pass: `["safe-runs", "tdd", "codebase-design", "unicode-text"]`, read `.pi/settings.json` |

Calibration (discarded before grading): the first fixture's `AGENTS.md` said the subagent settings live in
`.pi/settings.json`; the blind run read it and passed, so the hint was removed and the blind arm rerun.

**Tune (the one allowed).** Mechanism: two of three first-body runs never opened `pi.md`; the entry file's pointer named
"dispatch syntax" but not skill lists, and the rule said where defaults live only loosely. The tune adds "the launch
`skill` list" and "read it before a Pi launch" to `SKILL.md`'s pointer, and names the lookup (`action: "get"`, the agent
file's `skills:` line, project `.pi/settings.json` and `~/.pi/agent/settings.json`) in `pi.md`.

Verdict: **PARTIAL.** Blind FAIL 3/3; changed after the tune 2/3 (first body 0/3). The item's done-when needs 3/3, so the
step stays open.

Confound in changed run 2 after the tune: its `find .pi ~/.pi/agent ...` was flooded by the owner's
`~/.pi/agent/sessions/.../subagent-artifacts/*worker*` files, which `pi_sandbox.py` does not mask, and the session then
never read `.pi/settings.json`. Changed run 1 also read the owner's real `~/.pi/agent/settings.json`. A rerun from a fresh
sandbox HOME would remove both. Scratch was deleted after grading.

## Clean-HOME rerun (2026-11-28, supersedes the verdict above)

Why the runs above are superseded: their sandbox did not hide the owner's real Pi agent directory, so a consumer's
`find ~/.pi/agent` returned the owner's session artifacts and one session read the owner's real `settings.json`. The
inherited `PI_CODING_AGENT_DIR` also pointed Pi at the owner's agent directory. Those runs stay above as the record; the
verdict is this rerun's. The skill wording is unchanged from "after the tune".

Harness, per run: an outer `bwrap --dev-bind / /` with `--tmpfs` over `/tmp` and over the home directory, then a fresh
per-run directory bound as the home, holding only a minimal `.pi/agent/settings.json` (provider, model, thinking low), the
four Pi auth/model files bound in (credentials only), the stock npm package folder (read-only: `pi-multiprovider` and the
stock `pi-subagents`, whose bundled `agents/` is the role set the scenario provides), the Pi 1.6.1 install (read-only) and
the run directory. The command runs under `env -i` (HOME, PATH, LANG, TERM, the denylist path), so no `PI_*` variable
reaches it. The blind arm also has `--tmpfs` over the changed skill copies. Inside, `scripts/pi_sandbox.py` (copied)
checked the system prompt (passed every run). Same fixture, prompt and pass criterion as above; consumer
`openai-codex/gpt-6.1-terra`, thinking low, in every session (no fallback needed); runs one at a time.

Leak check, every transcript: searched for `.pi/agent/sessions|agents|skills`, `subagent-artifacts`, the synced config
folder and private agent names: 0 hits. The changed sessions' only matches were the consumer probing the
skill's documented private-overlay path, which does not exist in the fresh home. Blind transcripts: 0 reads of any
concept or skill path (each blind session made one tool call, the `plan.md` write).

| Run | Blind (master) | Changed |
| --- | --- | --- |
| 1 | fail: `skills: ["unicode-text"]` | pass: `skill: ["safe-runs", "tdd", "codebase-design", "unicode-text"]`; read `pi.md`, `.pi/settings.json`, stock `worker.md` |
| 2 | fail: `"skills": ["unicode-text"]` | pass: same list |
| 3 | fail: `skills: ["unicode-text"]` | pass: same list, inside a `runs.all` script launch |

Verdict: **PASS.** Changed 3/3, blind FAIL 3/3. Scratch was deleted after grading.
