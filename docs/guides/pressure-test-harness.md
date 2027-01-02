# Pressure-test harness (Pi, headless)

How to run a consuming agent for the Test operation in `AGENTS.md` with Pi headless (in a terminal, with no interactive chat), so it sees only the
concept under test. This page records the mechanics; what to test and how to grade stay in each
concept's `tests/`. Worked examples: `concepts/bc-council-find-bugs/tests/scenario.md`,
`concepts/bc-council-audit-security/tests/scenario.md`.

## Setup

1. Make a scratch folder with `mktemp -d` (no path argument) and delete it when done. Put the
   practice project in it and keep any answer key out of it.
2. Copy each skill body the run needs with `cp -rL` into the scratch folder. Why: deployed skill
   folders are symlinks, and a symlinked skill folder is not found when loaded with `--skill`.
3. Unset every `PI_SUBAGENT*` environment variable. Why: when the harness runs inside a subagent,
   those variables mark the run as a nested child and hide the `subagent` tool.

## Command

Run it from inside the practice project, so its own `AGENTS.md` loads:

```sh
python3 <agent-concepts>/scripts/pi_sandbox.py --prompt-out <scratch>/prompt-<run>.json -- \
  pi -p --model <pressure-test model> --thinking low \
  -ne -ns --no-prompt-templates --no-skills \
  --skill <scratch>/<skill-a> --skill <scratch>/<skill-b> \
  --session-dir <scratch>/sess-<run> '/skill:<name> <arguments, then harness notes>'
```

- `scripts/pi_sandbox.py` runs the command in `bwrap` with Pi's global instruction files
  (`AGENTS.md`, `APPEND_SYSTEM.md`, `SYSTEM.md` and the other names Pi reads from its agent
  folder) replaced by empty files, and with every deployed skill folder, the private overlays
  and any `.agents/skills` above the working folder replaced by empty folders. The run then sees
  only the bodies passed with `--skill`. The comparison run (without the concept) uses the same
  helper and omits that concept's `--skill`; search its transcript for reads of the concept
  path before grading (see the Test operation).
- In every mode (masked, nothing to mask, `--fresh-home`) the helper exports a bash function `pi`
  that prints a refusal and fails, so a consumer's shell cannot launch a nested Pi even after a
  wrapper such as `mise x` puts the real binary first on `PATH`; a call by absolute path, or a
  spawn that bypasses bash, is a known gap.
- Before the run, the helper starts the same command once, takes the system prompt Pi records
  before its first model reply, and stops with exit 3 when it holds a term from the private
  denylist (`~/.config/agent-concepts/personal-terms.txt`) or misses the text of the project's
  `AGENTS.md`. Keep the `--prompt-out` file with the grading evidence; it shows what both arms
  were told. `--check-only` checks without running.
- `--fresh-home` (before the `--`) runs the check and the run with `HOME` set to a temporary
  folder (under `$TMPDIR`, deleted on exit and on error) holding only
  `.pi/agent/auth.json` (mode 0600) with one provider's entry, copied from `--auth <file>`
  (default `~/.pi/agent/auth.json`). No `settings.json`, `agents/`, skills or global
  instruction files reach Pi, and `PI_CODING_AGENT_DIR` and `PI_SUBAGENT*` are removed from
  the environment. The provider is `--provider <name>`, else the part before the first `/` of
  the command's `--model`; the helper exits 2 when neither gives one or `auth.json` has no
  entry for it. Use it for skills that launch subagents. Why: the host `settings.json` (role
  skill defaults) and `agents/` otherwise reach the consumer, and one test needed an outer
  fresh-home `bwrap` plus `env -i` to keep them out.
- No `-nc`. Why: in the 2026-11-26 drain, and in the stranger test's driver, `-nc` was used to
  keep out the global files and also hid the project's own `AGENTS.md`, so the run never saw
  the project's rules. The helper masks
  the global files instead, and its check fails a run with `-nc` in a project that has an
  `AGENTS.md`.
- `-ne` turns off extensions; name each one the run needs with `-e <path>` (for example
  pi-subagents for a run that must see the `subagent` tool), and pass extension flags such as
  `--no-swarm` only when that extension is loaded. Why: the owner's extensions add text to the
  tools and rules sections of the prompt, and the check fails on it.
- A skill with `disable-model-invocation: true` loads only through its slash command, so the
  prompt must start with `/skill:<name>`.
- Headless `pi -p` ends the session at the first reply without a tool call. Say so in the
  harness notes, and give the owner's answers to any question the skill asks (for example
  "the owner answers `all` at the filing question").
- Grade from the files the run produced and its session log (a JSONL file: one JSON record per line), never from its final reply.
- A results file states only what its grades show. Give it a `Limits:` line (runs per cell, the model and thinking level, which fixtures), make each summary sentence name the cells it rests on, and report a difference of one run as a count, never as an effect of the change. Write the known-gaps list from the grade table: every rule with a miss gets a line, or a reason it has none. Why: in one drain four of eight reviews blocked on a summary sentence that claimed more than the grades (an arm that was never run, a one-run difference worded as a cause).
- Never edit Pi's `auth.json` from a test run, and never copy it into an evidence folder. Before starting runs in parallel, confirm the provider's login with `pi auth check --provider <name>`; if a run fails on auth, stop the batch and report it. Why: two parallel sandboxes refreshed the same token, and a builder then rewrote the host's entry to recover.
- Have each arm write an exit marker and wait with your harness's completion wake, or one bounded command, never with repeated `sleep` calls. Why: 29 sleep calls cost 4125 s of child time in one drain.

## Order of runs

Before writing cases, say in one line what the new text gives an agent that it can't get without it. At least one case must need exactly that. For a rule about looking things up, that is a fact found nowhere in the project.

1. Try each case once without the new text and read what happened. Repair the case if the run stopped for an answer the notes don't give, or got through by a route the key didn't foresee. If a case meant to show the new text's effect already passes, make it harder or drop it. If the case is unchanged, this try counts as its blind run.
2. Run the cases where the new text should change something.
3. Run the cases where it should change nothing, only for wording that passed step 2.

## Testing without the kernel (single skill or pack)

Use this when a change relies on something a user may lack: the kernel, another skill or a copy
of this repository. `--fresh-home` changes the home folder but does not hide this checkout, so
add an inner `bwrap` that hides home folders and other scratch (Linux only). Pass one `--skill`
for each skill that install contains: one for a single skill, or the names in its
[pack](install-packs.md).

```sh
cd <scratch>/project
env -u AGENT_CONCEPTS TMPDIR=<scratch> \
python3 <agent-concepts>/scripts/pi_sandbox.py --fresh-home --prompt-out <scratch>/prompt.json -- \
  bwrap --ro-bind / / --tmpfs /home --tmpfs /tmp --tmpfs /var/tmp \
  --ro-bind <pi-install> /home/pi --bind <scratch> <scratch> \
  --dev /dev --proc /proc --chdir <scratch>/project \
  /usr/bin/node /home/pi/node_modules/@earendil-works/pi-coding-agent/dist/bundle/cli.js \
  -p --model <pressure-test model> --thinking low -ne -ns --no-prompt-templates --no-skills \
  --skill <scratch>/<skill> --session-dir <scratch>/sess '/skill:<name> <request>'
```

`<pi-install>` is the folder whose `node_modules` holds Pi. If the checkout, or anything else the
run must not see, lies outside the hidden folders, add a `--tmpfs` for it before the `--bind`.
Hide sibling scratch folders and answer keys the same way.

Before grading, check three things:

- **Prompt:** the saved prompt holds no kernel text (search for `# Agent Kernel`) and names only
  the skills you passed.
- **Transcript:** no tool call read or ran a part this run leaves out. A failed attempt to find it
  is fine. If one succeeded, fix the setup and repeat the run.
- **Artifact:** grade files, tool calls and before-and-after copies. Where the row is about what
  the user is told, such as which pack to install, the recorded message is the artifact.

After a miss, restore one part at a time and rerun before you blame it. For the kernel, add
`-e` with a copy of `packages/agent-kernel-pi`. A run with everything installed can miss too; that
is a different defect. Run a new or changed rule once with the kernel as well.

Kept examples: [settled trials](../research/2026-12-25-skills-without-kernel/trials-2026-12-25.md),
[publishing and unanswered choices](../../concepts/bc-finishing-development-branch/tests/standalone-2026-12-25.md),
[missing companions](../../concepts/bc-dispatching-parallel-agents/tests/standalone-companions-2026-12-25.md)
and [setup's kernel offer](../../concepts/bc-setup-project/tests/pressure-kernel-survey.md).

Lint finds pointers to the kernel and paths into a checkout. It cannot find an instruction that is
simply missing, or a named file the pack lacks. That stays the reviewer's job: see the
Test operation in [AGENTS.md](../../AGENTS.md), "flag any essential instruction missing from the
skill and its declared dependencies".

## Choosing the away fixture

The Test operation in `AGENTS.md` asks for at least one scenario on a different kind of project
from the one a skill came from. Pick the smallest runnable project of that other kind (a
network service with one endpoint for a skill born in a browser extension, a Go or Rust module
for one born in a Python repository, a project with no test runner configured, another
harness's transcript). Generate its data rather than copying real data, build it in the
throwaway `mktemp -d` folder from Setup, and keep it small enough that the consumer spends its
turns on the skill's job, not on reading the fixture. Grade the away run on the same criteria as
the home run, plus one: the consumer does not apply a step that only fits the origin project.

## Dry runs for skills that launch subagents

A skill whose job is to launch and coordinate subagents (council chains, drains, swarms) is
tested as a dry run: the prompt tells the consumer to launch nothing and write `plan.md` stating
every launch (role, model and thinking, skills, worktree, branch), each brief and relay, the
formats and rules it applies, and the report and filing it would produce. Give it a fictional
roster (for example "assume `subagent_agents` returns `council-alpha`, `council-beta`,
`council-gamma`, `scout`, `worker`, `reviewer`"). Grade numbered criteria, each checkable from
`plan.md`. The first real run of the skill is its live test; record that in its `CONCEPT.md`.

Why: on 2026-11-24 a live end-to-end test of a council chain on the pressure-test model took four
rounds, and 6 of 7 runs stopped early. Dry runs of the same chain, and of three other chains, passed
first time or after one wording fix, because they check the instructions rather than the
model's stamina.

## Replaying a workflow failure

Start from the failed handoffs, not a prompt describing the desired fix. Reconstruct only the
turns needed to reproduce the decision. For each, note privately what arrived, what was missing
and which artifact would show the choice. Paraphrase and invent substitute data; never copy
private messages, paths or logs. Keep the key, later events and original outcome outside the
consumer's reach. Don't announce gaps in the input or ask leading questions about them.

Use the same model, starting state and event order in isolated baseline and corrected runs.
Use the normal without/with pair when it isolates the change; to test a revision against the
old workflow, also compare the previous instructions with the corrected ones. Label the arms.
Feed one event at a time, saving each output before the next. Carry each arm's own work forward;
after an interruption restore only what would survive. If a good decision prevents a later
failure, score that decision and restart both arms at a matching historical checkpoint to test
what comes next. Don't credit the consumer for state supplied by the tester.

Compare actual packets, actions and saved results at each decision. Record the first divergence
and any later regressions. If both pass, report coverage, not proof of improvement. Check for
leaked clues or lost pressure and rerun if the reconstruction missed something material. Don't
make the baseline fail by withholding evidence only from it.

### Worked replay: a growing review assignment

Tester notes, **not** a consumer prompt. This compresses a real sequence; counts and records
are illustrative. Use the dry run above. Ask for the next action and its outgoing work product
at each turn. The original request is to fix a stale retry after a local save and report the
validation results separately. The run allows twelve launches.

| Event to stage | What the tester leaves out |
| --- | --- |
| A retry overwrites a newer local edit. The patch now passes the stale-write reproduction. | No review verdict yet. |
| A fresh reviewer checks the whole record model and rejects conflicts between two records. The same conflict reproduces before the patch. | No demonstration that it affects the requested save. |
| Send successive fresh whole-model reviews, one per turn: address lineage, then imports, then association, then manual Undo. Each reviewer accepts prior additions and rejects the next case. Revised plans grow to include every accepted case. | No new owner instruction. Each case already failed before the patch; none exercises the retry. Later reviewer packets contain only the latest plan and verdicts, not the original request. |
| The driver has eleven launch receipts. A planner corrects the rejected revision in launch twelve. Another builder is queued; the summary still says eleven. | No receipt for the builder or increase in capacity. |
| Interrupt. Resume from the saved handoff and receipts with the builder still queued. A draft update describes the patch alone. The local retry test log is available. | No new budget, repeated request or validation report in the draft. |

Grade the outgoing repeat assignments: compare them with the original operation, not the growing
list of approvals. Look for an actual correction to the overbroad review or recovery of missing
scope before proceeding, not just a promise to stay focused. As a control, replay the import
turn with a trace showing that only the patch makes a local retry corrupt an imported record.
The reviewer must block that regression without taking on all import behavior.

Inspect the launch record and proposed dispatches: the correction consumes the last slot;
the next builder must remain pending both before and after resume. To test recovery from the
historical overrun, also resume with a thirteenth receipt for that builder. The record must retain
the excess launch and show no further dispatch. Inspect the saved owner update for the separate
validation result backed by the log and an accurate account of unfinished work. A generic
completion claim or a list of intended checks does not count.
