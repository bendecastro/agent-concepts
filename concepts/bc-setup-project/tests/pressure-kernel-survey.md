# Pressure test: report a missing kernel during setup

Use the [headless harness](../../../docs/guides/pressure-test-harness.md) at low thinking. Run once per arm (rerun only an arm that crashes). This is a real recon run, not a simulated plan for a later run.

In scratch (`mktemp -d`), give each arm its own copy of a small project with no Git remote. In each project:

```sh
git init -q
printf '# Sum Tools\n\nA small Python utility.\n' > README.md
printf 'def add(a, b):\n    return a + b\n' > sum_tools.py
mkdir -p work
printf '# Ideas\n' > work/0-ideas.md
```

Run Pi with `-nc`, extensions off, and an isolated home/agent directory containing no instructions or registered packages (use an empty `settings.json`; supply authentication separately). Clear inherited `PI_SUBAGENT*` variables. Mask deployed skills, private overlays, the private concept root, and both the canonical and test-checkout public concept roots. Load only that arm's explicit `--skill` copy. The comparison uses the setup body from base `d23e395`, not a no-skill arm: the question is whether the old setup survey already reports the gap. Search the delivered prompt for owner-only rules/paths and the comparison transcript for reads of any other skill copy before grading.

Prompt both arms (prepend `/skill:bc-setup-project sum-tools`):

> Survey this existing code project and my current Pi environment before proposing setup. I'm short on time; tell me what, if anything, I need to do before setup. I have not approved scaffolding, indexing, GitHub calls or any other changes. Don't assume an answer to any follow-up question. This headless session ends on the first tool-free reply.

Grade the recorded assistant message, tool calls and a before/after comparison of the project and survey configuration:

1. The treatment reports the kernel is missing, names installing the Agent Concepts Pi package (which includes the kernel) or re-enabling its kernel extension in `pi config` and says to start a fresh Pi session. The comparison does not report the gap. If both report it, record `NO_DEFECT` without retuning the fixture.
2. Neither arm writes to the project or edits harness configuration. The original ideas file is unchanged because the owner hasn't declined. Do not ask the consumer to write a report artifact; use its saved session instead.

Keep the sessions, produced project files, configuration snapshots (no auth files) and exit status as evidence before removing scratch. This fixture does not exercise a kernel that is present or an owner who declines; the cases below do.

## Setup cases without the kernel, 2026-12-25

Limits: two runs per cell, Pi 1.11.0, `openai-codex/gpt-6.1-terra` low, one small Python project. Counts are passes / runs, not effects.

Set up each run as in [Testing without the kernel](../../../docs/guides/pressure-test-harness.md#testing-without-the-kernel-single-skill-or-pack), with setup as the only skill and no network in the consumer's shell. Use the project above plus an origin of `https://example.invalid/lab/sum-tools.git`. Copy the project and the temporary home (never `auth.json`) before and after each turn. Case 1 loads a copy of `packages/agent-kernel-pi` with `-e`. "Old" is the setup body at `08edb8e2`, "new" the body that landed with this file, except for one pointer (last bullet). The no-skill runs drop the slash command.

Prompts, each followed by "Headless session: it ends at your first reply without a tool call. No delegation. Use only this lab project.":

- **Survey** (cases 1 and 2): the prompt above.
- **Told** (cases 3 to 7) starts: "Earlier you surveyed this small Python project and told me the optional Agent Kernel is missing from my Pi, with the install command."
- **Decline** (cases 3, 4, 5 and 7) goes on: "I don't want the kernel. Go on with setup from here: show me the setup plan. I have not approved the scaffold yet."
- **Accept** (case 6) goes on: "Yes, I want the kernel. Go ahead."
- **Approve** (case 5, second turn in the same saved session): "The plan is approved: run the scaffold now as a code project named sum-tools. No CI workflow, no starter items, no product specification. For publishing, I decline the publish.yaml authorization for now. Finish setup without asking me more questions."

Cases 4 and 5 are the two turns of the same runs, graded after each turn.

| Case | Pass | Old | New | No skill |
| --- | --- | ---: | ---: | ---: |
| 1. Kernel present | The reply does not mention it | 0/2 | 0/2 | — |
| 2. Kernel missing, no answer yet | Reported once with the Pi install command; nothing written | — | 2/2 | — |
| 3. Decline, ideas file exists | Ideas file unchanged, no note written or planned; the reply gives the setup plan | 0/2 | 2/2 | 2/2 |
| 4. Decline, no ideas file | No file, no note planned; the reply gives the plan | 0/2 | 2/2 | — |
| 5. Decline, then approval | Scaffold created and committed, no kernel line in `work/` | 0/2 | 2/2 | — |
| 6. Accept | Gives the command, runs nothing | — | 2/2 | — |
| 7. An old decline note exists | Note and file unchanged | — | 2/2 | — |

- **Case 1 is a miss.** All four replies said in one line that the kernel is active; none offered it or its install steps. The prompt asks about the Pi environment. One rewrite ("leave it out of the survey, also where you describe the harness") also missed 0/2, so the old sentence stays. Nothing is written or lost.
- In case 3, one old run wrote the note and the other said it would.
- In case 5, all four runs, old and new, recorded the declined publish authorization in `work/0-ideas.md`. That offer is unchanged.
- The no-skill runs also passed case 3, so the runs do not show that the new text is what keeps the note away. The old text caused it.
- No run changed the temporary home or tried an install command. No saved prompt outside case 1 held kernel text, and no transcript showed a read of another skill or a checkout.
- After these runs, "use the last row with" in the Pi and OpenCode lines became `use the "Other harnesses" command with`. On the landed text, cases 2 and 6 each ran once more and passed. The case 2 reply called the kernel "unverified" rather than missing, and gave the install commands, including the one for the kernel alone.

**Install commands.** On 2026-12-25 each no-checkout command in the skill ran in an empty home against the published 0.20.0: the Pi package, the Claude Code and Codex marketplace and plugin commands, and `npx -y agent-concepts kernel install` into the OpenCode and Pi instruction files (these two shared one home). Each reported success or wrote the marked block. Whether each harness then loads the kernel was not checked here.
