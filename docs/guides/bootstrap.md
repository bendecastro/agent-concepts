# Bootstrap lines per agent

For regular installation, use the [README's install instructions](../../README.md#install). If your tool cannot load skills on its own, paste a prompt that tells it which file to read. You don't need to edit this repository. If you're here to maintain or test skills, see [Contributor steps](#contributor-steps).

## Prompts for using skills

In the prompts below, replace `<agent-concepts>` with the path of your local copy of this repository. See [harness compatibility](harnesses.md) for which tools discover skills on their own.

- **Always-on base include:**
  `Include <agent-concepts>/concepts/agent-kernel/body/AGENT-KERNEL.md in the harness's main agent instructions.`
- **Use one skill in this session:**
  `Read <agent-concepts>/concepts/<name>/body/SKILL.md fully. Ignore any YAML frontmatter (the settings between --- lines at the top of the file) if your tool does not support Agent Skills metadata. Follow the Markdown body as your instructions for this session.`

## Harness-specific entry points

### Claude Code

With the contributor install (`python3 scripts/deploy-local-skills.py`), Claude Code discovers deployed concepts automatically through relative symlinks (shortcuts to a folder, written as a path relative to the shortcut, so the checkout can live anywhere):

`~/.claude/skills/<name>` → `<relative path to>/concepts/<name>/body`

Current deploys are recorded in each concept's `CONCEPT.md` and summarized in [index.md](../../index.md) and [harnesses.md](harnesses.md).

### Pi

Pi discovers global skills from `~/.pi/agent/skills/`. The contributor install links each deployed concept there as a relative symlink to its body, so sessions can load a skill when a request matches it (for example `bc-teach` when the user asks to learn something); type `/skill:<name>` to load one directly.

If Pi doesn't list the skill, use the [one-skill prompt](#prompts-for-using-skills).

### Codex

Codex has the `agent-kernel` delta (a shortened version of the kernel instructions, tailored to that agent) in `~/.codex/AGENTS.md`, its documented global instruction layer. Codex discovers skills natively in repository `.agents/skills` and user `~/.agents/skills`; no kernel reference is needed. See [Skills in subagents](harnesses.md#skills-in-subagents). Manual bootstrap also works.

Example task frame:

```text
Goal: Use the <name> concept for this session.
Context: The canonical instructions are at <agent-concepts>/concepts/<name>/body/SKILL.md.
Constraints: Read that file fully; ignore YAML frontmatter if unsupported; follow the Markdown body for this session.
Done when: The requested task is complete.
```

### OpenCode

OpenCode has the `agent-kernel` delta in `~/.config/opencode/AGENTS.md`. For a skill that OpenCode doesn't discover, use the [one-skill prompt](#prompts-for-using-skills).

### Composer (Cursor)

Composer discovers deployed concepts automatically from the shared bus (the `~/.agents/skills/` folder that several agent programs read):

`~/.agents/skills/<name>` → `<relative path to>/concepts/<name>/body`

**For contributor checkouts:** Populate that bus with `python3 scripts/deploy-local-skills.py` from this workspace (same command as Pi). Restart Composer sessions after deploy if the skill list is stale.

If Composer doesn't list the skill, use the [one-skill prompt](#prompts-for-using-skills).

### Grok

Grok discovers the same `~/.agents/skills/<name>` symlinks (verified 2026-07-04 via `grok inspect`).

**For contributor checkouts:** Run `python3 scripts/deploy-local-skills.py` to refresh them. Avoid placing same-named skills in `~/.grok/skills/` — that directory outranks the shared bus and will shadow canonical concepts (e.g. the bundled `bc-code-review` maintainability skill vs the obra concept).

For a session that hasn't picked up the skill or for one-off use, use the [one-skill prompt](#prompts-for-using-skills).

### Muse Code

Muse discovers corpus skills from the shared bus (`~/.agents/skills/`).

**For contributor checkouts:** Run `python3 scripts/deploy-local-skills.py` — do not add a Muse-specific symlink, and do not `muse skills import` or `muse skills install` those skills (that copies into `~/.config/muse/skills/`). Restart Muse after deploy.

If Muse doesn't list the skill, use the [one-skill prompt](#prompts-for-using-skills).

Always-on kernel is a **delta**, not the full `AGENT-KERNEL.md` (Muse bundled `git` forbids unsolicited commits). Canon: a machine-local kernel source you keep. Runtime: regular file `~/.config/muse/AGENTS.md`, copied from that source by your own setup step. Never dir-link `~/.config/muse` (auth lives there). Muse rejects a symlink as the user-rules path. `/rules import` copies Claude/Codex rules; do not use it for this kernel.

### Gemini / other agents

Use the [one-skill prompt](#prompts-for-using-skills).

## Per-agent quirks

**Codex** (from OpenAI's Codex prompting guide and current docs, see [OpenAI's Codex prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide)):
- AGENTS.md discovery: concatenates `~/.codex/AGENTS.md` plus every AGENTS.md from repo root down to CWD; later (deeper) files override earlier ones. So a concept can be deployed to Codex by referencing it from an AGENTS.md at the right directory level — no skills directory needed.
- The model is specifically trained to adhere to AGENTS.md content — durable rules belong there, not in the task prompt.
- Do NOT add instructions asking pre-5.3 Codex models for upfront plans, preambles, or mid-task status updates — this causes it to stop before the task is complete. (gpt-5.3-codex and later handle promptable updates fine.)
- Task prompts: OpenAI's recommended frame is Goal / Context / Constraints / Done-when.

## Contributor steps

Use these prompts only when working on this repository's skills or testing a deployment:

- **Workspace maintenance:**
  `Read <agent-concepts>/AGENTS.md and follow it. Then: <operation>.`
- **Test a skill:**
  `Act as the consuming agent for <agent-concepts>/concepts/<name>/body/SKILL.md in a throwaway workspace. Run the scenario in <agent-concepts>/concepts/<name>/tests/<test>. Produce artifacts, then grade by file inspection, not self-report.`

See [deployment records for contributors](harnesses.md#contributor-steps) for what to update when you make a skill discoverable.
