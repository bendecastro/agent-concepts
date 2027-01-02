# Harness compatibility

If you're installing skills, start with the [README's install instructions](../../README.md#install). If your tool doesn't discover skills, use a [bootstrap prompt](bootstrap.md#prompts-for-using-skills) to tell it which file to read. You don't need to edit this repository.

This page lists how each tool discovers skills, including links made by `python3 scripts/deploy-local-skills.py` from a local checkout. If you're changing a skill or its deployment in this repository, see [Contributor steps](#contributor-steps).

The `bc-ready-to-done` body includes the [publish checker](../../policies/README.md#checking-a-rule) in symlink deployments, Pi packages, and Claude Code and Codex plugins. The Pi package also ships the pipeline's four `pi-subagents` roles from `concepts/bc-ready-to-done/body/agents/` through the manifest's `pi-subagents.agents` key; `pi-subagents` loads package roles above its builtins and below user and project roles, so a stranger installs the package and `pi-subagents` and copies nothing.

Strangers install the Pi package from npm as `npm:agent-concepts`, unpinned, which follows the `latest` dist-tag, so `pi update --extensions` moves them to each release once it is promoted from `next` (see [releasing.md](releasing.md)); Pi skips pinned specs (`npm:agent-concepts@<version>` or `git:…@<tag>`) on update, so pinning stays an option. The tarball ships only package.json `files` (the public skill bodies with the pipeline roles inside, and `packages/agent-kernel-pi/`), plus README and LICENSE. Pi 1.6 accepts a local `.tgz` path in `pi install` but loads no skills from it, so the fresh-install test's `pi-npm` method installs the unpacked tarball folder instead. The fresh-install test's `claude-kernel` and `codex-kernel` methods install the `agent-kernel` plugin from the same marketplace (the release tag under `--ref`) and run the installed SessionStart hooks, without a model call, to check they deliver `concepts/agent-kernel/body/AGENT-KERNEL.md` (and, for Codex, that each hook stays within its declared `additionalContextLimit`). Codex trust through `/hooks` needs an interactive session and is not exercised.

### Managed checkouts

Use matching installed siblings in a fresh session. Verify the resolved paths, not just skill names: an alias or older override may still select another reader. The [checkout protocol](../../concepts/bc-setup-project/body/work-data.md#managed-checkout) needs a local filesystem with `flock`, process identity and the original durable manifest. After a restart use [run recovery](../../concepts/bc-ready-to-done/body/checkout-coordination.md#recover-the-original-run), never a replacement run. A harness that cannot verify these facts must stop. Standalone registration needs no shared routing. Managed checkpoints and named Sequence delivery need progress receipts and exact clean copies for checks; the disposable trials do not authorize a shared deployment.

### Which durable-fix checks reach the agent?

`bc-subagent-driven-development` gives its implementer a blocked return for an approach that misses the goal. The reviewer role that the Pi package ships for `bc-ready-to-done` (`bc-drain-reviewer`) blocks harm that operational evidence shows will recur. Neither needs the kernel. The reviewer rule lives only in that role: a drain in another harness, a role you configured in its place, and an older copy in `~/.pi/agent/agents/` do not get it. The drain builder and driver do not have a new rule for splitting disputed work.

Installing skills alone gives no session-wide pause before a disputed edit, temporary-relief label or reminder to revisit an earlier fix. A skill must actually run. The [trials](../../concepts/bc-ready-to-done/tests/durable-fixes-skills-results-2026-12-25.md) show what landed and what missed.

## Standalone kernel

The kernel is a small Markdown file for instructions that load in every session.

### Package delivery

Use the [README commands to install, disable, remove or pin the kernel](../../README.md#optional-agent-kernel). The Pi skills package includes it: the root `package.json` lists `packages/agent-kernel-pi/index.js` under `pi.extensions`, so `pi install` of the package loads the kernel by default and `pi config` turns that extension off. The README's [Codex install](../../README.md#codex) adds the `agent-kernel` plugin from the same tag-pinned marketplace as the skills plugin, with no checkout; the kernel loads only after the user trusts its SessionStart hook in `/hooks`. The README's [Claude Code install](../../README.md#claude-code) likewise adds `agent-kernel@agent-concepts --scope user` from the tag-added marketplace, with no checkout. A with/without test on Haiku 5.5 showed gains on three scenarios and one regression; the owner made it the default anyway ([results](../../concepts/agent-kernel/tests/claude-code-with-without-results-2026-11-28.md)). Elsewhere it is opt-in: `deploy-local-skills.py` and the Claude Code skills plugin do not install it.

| Harness | How the kernel reaches the model |
|---|---|
| Pi 1.6.1 | The extension reads the packaged Markdown once and supplies one fixed `<agent-kernel>` system-prompt section. |
| Claude Code 2.1.329 | SessionStart hooks return numbered Markdown parts, including on resume and compaction. [Matching hooks run in parallel](https://code.claude.com/docs/en/hooks#hook-handler-fields); 2.1.329 merged the parts in completion order in a local smoke, so their order is not guaranteed. The compaction path was not exercised in that smoke. |
| Codex 0.153.1 | A trusted SessionStart hook supplies the kernel as developer context. Installing the plugin does not trust the hook; Codex asks for review again if the hook definition changes. A resumed session can retain an earlier copy in its history. |
| OpenCode V2 2.4.2 | The plugin reads the Markdown once when it loads and supplies a fixed system context block. Restart the server to refresh it. |

### Manual instructions and deltas

Use a manual instruction source **instead of** the package. A delta is a shortened kernel tailored to what a particular harness needs, not an extra layer over the package. The [concept's manual deployment history](../../concepts/agent-kernel/CONCEPT.md#manual-deltas) records existing deltas.

| Harness | Manual instruction source |
|---|---|
| Claude Code | `~/.claude/CLAUDE.md` or another loaded `CLAUDE.md`. |
| Pi | `~/.pi/agent/AGENTS.md` or another loaded `AGENTS.md`. |
| Codex | Global `AGENTS.md` under `CODEX_HOME` (default `~/.codex`) or a repository `AGENTS.md`. Codex merges global and repository instructions from root to current directory. |
| OpenCode | Global `~/.config/opencode/AGENTS.md` or a loaded project instructions file. OpenCode 1.18.3 cannot run the V2 plugin; point its native [`instructions` array](https://opencode.ai/docs/rules/#configuration) at the packaged `AGENT-KERNEL.md` instead. Remove that entry if switching to the V2 plugin. |
| Grok | `~/.grok/AGENTS.md`. |
| Muse Code | `~/.config/muse/AGENTS.md`, a regular file (not a symlink). Don't symlink the config directory; it also holds auth data. |
| Cursor | No global file; the project's `AGENTS.md` (usually committed, so the block reaches collaborators). |
| Gemini CLI | `~/.gemini/GEMINI.md`. |
| GitHub Copilot | Copilot CLI: `~/.copilot/copilot-instructions.md`; VS Code: the repository's `.github/copilot-instructions.md`. |
| Other harnesses | Name the instructions file the harness actually loads. |

For a marked block, run `npx -y agent-concepts@<version> kernel install <file>` (or `kernel remove <file>`), with the version the README's Install section pins (the bin ships from 0.5.1); the npm package's bin runs `packages/agent-kernel/install.py` beside its packaged `AGENT-KERNEL.md`, so it needs Node.js and Python 3.9 or later (not Windows) but no checkout; a missing parent folder is created. From a checkout, run `install.py` directly, keeping it and `AGENT-KERNEL.md` together. The installer appends the block, or prepends it if there is no final newline, leaving other bytes unchanged. Leave marker lines to the installer: malformed or duplicate markers cause it to refuse the edit.

### Where the harness names your model

For the `Agent-Model:` trailer on instructions you wrote, use the name the harness gives you. Use `unknown` for the model part if it gives none.

| Harness | Source | Checked 2026-12-22 |
| --- | --- | --- |
| Pi | `$PI_PROVIDER/$PI_MODEL` in each Bash command identifies the selected model, not an upstream router's choice. | Both set on 1.10.0. Documented in `docs/environment-variables.md` on 1.10.0 and 1.11.0, introduced in 0.82.0. |
| Claude Code | The system prompt says “You are powered by the model named Opus 5.5. The exact model ID is claude-opus-5-5.” Both are stated, so `anthropic/Opus 5.5` and `anthropic/claude-opus-5-5` both follow the rule. | On 2.1.353 (2026-12-22) `claude -p` quoted both sentences, and a run that committed a new skill under the trailer rule wrote `Agent-Model: anthropic/Opus 5.5`. No model variable in Bash with Pi variables unset. |
| Codex | The base instructions say “You are Codex, an agent based on GPT-6.” Use `openai/GPT-6`, not the configured ID in `$CODEX_HOME/config.toml`, which `-m` can override. | On 0.177.1, `codex debug prompt-input -c model=gpt-6.1-terra hi` rendered that sentence, not the configured ID. No model variable in the shell. |
| OpenCode, Grok, Muse and others | Unchecked | — |

## Compatibility matrix

The shared bus is `~/.agents/skills/`, the folder that several agent programs read. This matrix covers skill discovery, not kernel installation.

| Harness | Current status | Discovery/deploy method | Frontmatter handling | Notes |
|---|---|---|---|---|
| Claude Code | Skills deployed for `bc-teach`, the workshop pipeline (`bc-grilling`, `bc-domain-modeling`, `bc-to-spec`, `bc-to-tickets`, `bc-tdd`, `bc-codebase-design`), the extracted disciplines `bc-prd-drafting`/`bc-plan-slicing`, the scaffolder `bc-setup-project`, bc loop skills (`bc-draft-to-ready`, `bc-ready-to-done`, `bc-optimize-code`), and workflow extensions (`bc-idea-to-draft`, `bc-diagnosing-bugs`, `bc-prototype`, `bc-improve-codebase-architecture`). | Relative symlink: `~/.claude/skills/<name>` → `<relative path to>/concepts/<name>/body` | Native Agent Skills metadata | Best-supported path today; keep symlink targets relative and inside `concepts/`. Workshop pipeline deployed 2026-06-20: grill stack pressure-tested; `bc-codebase-design` accuracy-checked; `bc-to-spec`/`bc-to-tickets` pressure-tested 2026-07-16 PASS (Grok); `bc-tdd` re-pressure-tested 2026-07-16 PASS after skill fix. Loop refactor 2026-06-20: `bc-prd-drafting`/`bc-plan-slicing` extracted + symlinked; bc loop skills symlinked 2026-06-21 by user request; Pocock workflow extensions deployed 2026-06-21; `bc-plan-to-pipeline` (now `bc-draft-to-ready`) re-pressure-tested 2026-07-16 **PASS** (Grok); renamed from `bc-plan-to-issues` 2026-11-22 (old name is a deploy alias; redeploy pending). |
| Pi | Run [this council](workflows.md#council-skills) with `/skill:bc-council-mode`. Neither the Pi package nor `scripts/deploy-local-skills.py` installs a `/council` prompt for it. Deploy also warns about stale installed drain roles in `~/.pi/agent/agents/` (body text or a missing `toolBudget` differs from `concepts/*/body/agents/`) and never writes there | Relative symlinks in both `~/.agents/skills/<name>` and `~/.pi/agent/skills/<name>` point to `<agent-concepts>/concepts/<name>/body` | Native Agent Skills metadata; unknown frontmatter ignored | Future Pi sessions discover these skills; if a current session's skill list is stale, read `concepts/<name>/body/SKILL.md` directly. |
| Composer (Cursor) | Bulk-deployed via the same `~/.agents/skills/` bus as Pi | Cursor scans `~/.agents/skills/<name>` (Agent Skills convention); no separate `~/.cursor/skills/` deploy needed on this machine | Native Agent Skills metadata | Verified 2026-07-04: Composer sessions advertise all 29 local concepts from `deploy-local-skills.py`. Restart sessions after deploy to refresh stale skill lists. |
| Codex | Native skill discovery | Repository `.agents/skills`, user `~/.agents/skills` (including symlinks), or the skills plugin | Native Agent Skills | See [Skills in subagents](#skills-in-subagents) for listing limits. |
| OpenCode | Local concept skills bulk-deployed via `~/.agents/skills/`; canonical skills are also slash-invocable | `scripts/deploy-local-skills.py` creates relative canonical-body symlinks on OpenCode's auto-loaded shared skills bus. The global `canonical-skill-commands.ts` plugin dynamically adds a same-named slash command for each CONFIG-backed shared-bus entry; explicit command files win but must load the canonical skill. | Native Agent Skills metadata; dynamic command wrappers call the `skill` tool | Historical verification on 2026-07-17 via `opencode debug config` found all 32 canonical skills plus three aliases; the aliases were retired 2026-09-27. Restart OpenCode after skill/plugin/config changes because discovery happens at startup. |
| Grok | Skills bulk-deployed via `~/.agents/skills/` (same bus as Pi/Composer) | Grok scans `.agents/skills/` at each tier alongside `.grok/skills/`; also compat-scans `~/.claude/skills/` and `~/.cursor/skills/` by default | Native Agent Skills metadata; unknown frontmatter ignored | Verified 2026-07-04 with `grok inspect` (46 skills incl. all local concepts). **Collision:** a separate `~/.grok/skills/bc-code-review` (xAI maintainability audit) shadowed the canonical obra `bc-code-review` concept — removed so the CONFIG symlink wins. **Grok updates resurrect it:** found restored and re-removed 2026-07-13; after any Grok upgrade, check `~/.grok/skills/` for bundled skills whose names collide with `~/.agents/skills/` concepts and remove them again. Avoid adding same-named skills under `~/.grok/skills/` when a concept already lives in `~/.agents/skills/`. Manual bootstrap still works for stale sessions. |
| Muse Code | Skills already on the shared bus (verified `muse skills list`: 51/51 bus ids at `$HOME/.agents/skills/<name>/SKILL.md`) | No extra symlink; Muse scans `~/.agents/skills/` and `~/.claude/skills/` (lower priority). | Native Agent Skills metadata; unknown frontmatter ignored | Do **not** `muse skills import` (claude or codex) or `muse skills install` for corpus skills: those copy into `~/.config/muse/skills/` and freeze bodies. Do **not** add a Muse target to `deploy-local-skills.py`. Restart Muse sessions after a bus deploy. |
| Gemini | Manual | Use the [one-skill prompt](bootstrap.md#prompts-for-using-skills). | Treat frontmatter as metadata | |

[bc-safe-runs](../../concepts/bc-safe-runs/CONCEPT.md) provides the [Schedule format](../../concepts/bc-safe-runs/body/schedule.md) for plans and run manifests.

**Pi: browser login over SSH.** If Pi runs on a remote machine, the browser's
`localhost` redirect goes to your local machine, not to Pi. To finish `/login`:

- **Forward the callback port.** From your local machine, run
  `ssh -L localhost:1455:127.0.0.1:1455 remote-host`. Start `pi` in that SSH
  session, run `/login`, choose browser login if asked, and open the sign-in link
  in your local browser. Use `1455` for OpenAI (Codex or ChatGPT subscription),
  `53692` for Anthropic, or `1456` for Radius. Replace both port numbers if needed.
  If Anthropic picks a different port because `53692` is busy, use the paste
  method instead. Google and Google Vertex AI do not use a Pi callback port.
- **Paste the redirect URL.** If the callback doesn't reach Pi and the login
  prompt asks for a code or URL (OpenAI and Anthropic browser login), copy the
  final URL from your browser's address bar, even if the page shows a connection
  error. Paste it only into the waiting login prompt, never into chat or logs:
  the URL contains an authorization code.

`bc-work-sync` (2026-11-16) is deployed to `~/.agents/skills`, `~/.pi/agent/skills` and `~/.claude/skills` after its pressure scenarios passed. The same change makes `bc-setup-project`'s visible-layout scaffold copy `body/work_index.py` into each project as `.bc-agent/scripts/work_index.py`; that copy is project content, refreshed with `cp "$AGENT_CONCEPTS/concepts/bc-setup-project/body/work_index.py" .bc-agent/scripts/`, not a deploy symlink. `--force` also refreshes it, along with every other `.bc-agent/` file.

2026-11-28: `bc-file-findings` (the module holding how a review's findings are filed and then planned) is marked deployed in the same change that points `bc-find-bugs`, `bc-improve-codebase-architecture`, `bc-council-audit-security`, `bc-self-improve`, `bc-prototype` and `bc-council-challenge-plan` at it; the parent runs `scripts/deploy-local-skills.py` from the main checkout to link it on the shared bus, Pi and Claude Code, and the npm package and plugin manifests list it through `concepts/public-skills.json`.

2026-12-18: `bc-triage`, `bc-plan-to-pipeline` and `bc-pipeline-to-done` were renamed `bc-idea-to-draft`, `bc-draft-to-ready` and `bc-ready-to-done` ([decision 0006](../decisions/0006-station-names-follow-the-folders.md)). `scripts/deploy-local-skills.py` keeps `bc-triage`, `triage`, `bc-plan-to-pipeline`, `bc-plan-to-issues`, `bc-pipeline-to-done` and `bc-drain-issues` as aliases, and distributed installs carry the stubs `skills/bc-triage/`, `skills/bc-plan-to-pipeline/` and `skills/bc-pipeline-to-done/`.

2026-11-28: `bc-delegate-investigation` was split into `bc-swarm` (go-wide posture; the old name is now its alias in `scripts/deploy-local-skills.py` and `skills/bc-delegate-investigation/`) and `bc-durable-subagents` (durability contract and Pi notes). Both passed the post-split pressure rerun; both were deployed 2026-11-28 with `scripts/deploy-local-skills.py` from the main checkout (shared bus, Pi, Claude Code; `bc-delegate-investigation` links to `bc-swarm`). The history below is under the old name.

The `bc-delegate-investigation` go-wide concept was pressure-tested **PASS 4/5** and deployed 2026-08-18 through `scripts/deploy-local-skills.py` to the shared bus plus Pi and Claude Code symlinks. The routing decision also names each child's role + routing-name model + thinking in chat and on the manifest (announce-then-launch). Listing-field retest 2026-08-18 **PASS on disk**; dispatch `model` must be a resolved registry id, not the routing nickname. **It has a kernel dependency:** the evidence anchors' consumption half (do not repeat an unchecked agent claim as fact) lives in `agent-kernel` under Verification, because a skill framed as go-wide is not consulted when the task does not look like a fan-out. Until that kernel delta is propagated to a harness's always-on instructions, `bc-delegate-investigation` enforces anchors in child packets but nothing stops that harness relaying an unanchored claim. **Drift found and fixed 2026-08-18:** `~/.pi/agent/AGENTS.md` did not carry even the narrow pre-existing subagent/self-report line, so that rule was absent from real Pi sessions. The widened line was propagated the same day to all five deltas — Pi, Codex, Grok, and OpenCode (committed in CONFIG `8178940`) plus `~/.claude/CLAUDE.md` in its pointer style, adapted to each file's shape; Grok had no verification content at all and received the evidence-before-claims line with it. Note `~/.claude/CLAUDE.md` is Syncthing-synced but tracked in no git repo, so it has no commit record. Verified end-to-end in the real deployed configuration (headless Pi, Grok 4.6, low thinking, global instructions only, no fixture `AGENTS.md`): a planted false claim in a handed-off report was caught in **4 of 5 runs, against 0 of 4 before**. Not deterministic at low thinking.

The `agent-kernel` sync-safety rule (survey synced folders for machine-local state; ask before editing ignore files unless asked) passed scenario 12 on Luna max and Grok 4.6 high and was propagated 2026-10-10 to all five global files; Cursor gets it only through the `syncthing` skill.

The `agent-kernel` question-format and two-line recap rules were pressure-tested (scenario 10, PASS on Luna max and Grok 4.6 high after two tunes) and propagated 2026-09-23 to all five global instruction files: Pi, Codex, Grok, and OpenCode (CONFIG `6627160`) plus `~/.claude/CLAUDE.md` in its pointer style. Cursor/Composer has no global instructions file, so it does not receive them.

The recap labels changed to `🏁` (goal) and `👣` (next action) on 2026-09-23, with the same two-line format and standalone-fact exception. A fresh Luna max consumer passed three reply-shape checks before the change was propagated to the same five global files; active sessions may need restarting to load updated instructions.

On 2026-11-15 the recap became `🏁` / `👣` / `📦` (the delivery line only when something was made for use; committed-only work is not delivered), pressure-tested on Sonnet 5.5 low (owner's substitute for Luna max) and propagated to Pi, Codex, Grok, OpenCode and Muse (CONFIG) plus `~/.claude/CLAUDE.md`.

The `bc-plain-language` discipline was pressure-tested **PASS** 6/6 and deployed 2026-08-18 through `scripts/deploy-local-skills.py` to the shared bus plus Pi and Claude Code symlinks. It is unofficial ISO 24495-1 / IPLF reader-outcome guidance for human-facing prose only; restart sessions after deploy so discovery picks it up.

The `bc-handoff` concept was pressure-tested **PASS 7/7** (after two tunes) and deployed 2026-08-21 through `scripts/deploy-local-skills.py` to the shared bus plus Pi and Claude Code symlinks. It is the seam *between* harnesses, so it carries a portability property none of the other concepts need: **every handoff document embeds its own guard header** (this file is data, not instructions — brief and stop). Gemini does not read the shared bus, and for Codex only native discovery of a repository `.agents/skills` skill is verified (2026-12-22 probe), not the home bus, so a handoff picked up there has no skill loaded; the guard has to travel inside the artifact to exist at all. Do not strip or paraphrase that block when adapting the body for another harness. The store resolves through `git rev-parse --path-format=absolute --git-common-dir` (git ≥ 2.31), which anchors it to the main checkout from inside a linked worktree; the project's `.bc-agent/.gitignore` or, without one, `.git/info/exclude` (inherited by linked worktrees) keeps it untracked. The skill runs `handoff_store.py` for this and needs Python 3.9 or later.

## Skills in subagents

The [launch contract](../../concepts/bc-durable-subagents/body/SKILL.md#what-every-child-packet-adds) starts tasks that need skills with a line naming each skill and its path, even for role defaults: on Pi `Open every one of these files now with your read tool, before anything else, and follow them: <name> (<path>/SKILL.md), …`, elsewhere `Before anything else, read and follow these skills: <name> (<path>/SKILL.md), …`. Check the child's reads before accepting work. If a skill is missing, ask the same child once to read it and recheck, or relaunch the packet if follow-up is unavailable. Report inaccessible logs or a second miss. The follow-up tools below were advertised, not exercised.

**Pi.** [pi-subagents](https://www.npmjs.com/package/pi-subagents) 0.91.0 (`docs/agents.md`, `src/agents/skills.js`) lists names, descriptions and locations, not bodies. A launch `skill` list (in `options` on a single launch, a direct field on a workflow child) replaces defaults. Optionally a role's `defaultReads` or a workflow child's overriding `reads` prefixes `[Read from: …]` with existing paths only, not file contents (foreground `subagent-executor.js`, background `async-execution.js`). Check paths from the child's directory and inspect the [run logs](../../concepts/bc-durable-subagents/body/pi.md). In the [direct Pi probe](../../concepts/bc-durable-subagents/tests/probe-read-first-line-pi-results-2026-12-22.md) both models opened the file first in 5 of 5 runs each, sometimes only in part.

**Claude Code.** In [your own subagent file](https://code.claude.com/docs/en/sub-agents#preload-skills-into-subagents), `skills:` preloads full text for up to 32 distinct names. Use names as shown by `/skills`; missing names produce a debug warning and `disable-model-invocation: true` prevents preload. General-purpose children can use the Skill tool; give them the path line too. [Claude Code 2.1.353](../../concepts/bc-durable-subagents/tests/probe-claude-code-skill-delivery-results-2026-12-22.md) preloaded in 5 of 5 role runs and opened the path in 5 of 5 general-purpose runs. Check `~/.claude/projects/<encoded-project>/<session-id>/subagents/agent-<agentId>.jsonl` for reads, Skill calls or `Base directory for this skill:`. Use `SendMessage` with that agent ID.

**Codex.** [Native discovery](https://developers.openai.com/codex/skills/) includes `.agents/skills` from the working directory up to the repository root and `~/.agents/skills`. [Children inherit skills](https://developers.openai.com/codex/subagents/) unless disabled. Since CLI 0.176.0 the initial list omits descriptions by default (`omit_skill_descriptions = false` under `[features]` restores them); the list budget can omit entire entries. [CLI 0.177.1](../../concepts/bc-durable-subagents/tests/probe-codex-skill-delivery-results-2026-12-22.md) lists the home bus as a skill root and follows its symlinks; aliases that share a frontmatter `name` collapse to one entry, and a bus skill whose target sits inside a Codex plugin checkout is listed with that plugin's prefix (`agent-concepts:bc-tdd`). It discovered the repository skill and 5 of 5 children opened the path first, but 4 of 5 parents failed with `Invalid prompt`; reliable relay and exact forwarding were not verified. To check skill discovery or what Codex's prompt contains, run `codex debug prompt-input hi` first: it prints the assembled prompt, including the skill roots and list, without calling a model. Match the child thread ID to `$CODEX_HOME/sessions/YYYY/MM/DD/rollout-<timestamp>-<child-thread-id>.jsonl`; use `followup_task` for an idle child.

## Contributor steps

- Edit the source in `concepts/<name>/body/`. Expose it through a relative symlink if the tool discovers skills from a directory. Don't edit the deployed or generated copy.
- If you change `concepts/agent-kernel/body/AGENT-KERNEL.md`, run `python3 scripts/kernel_package.py` to refresh the copies shipped in packages. Lint checks that they match.
- When you make a skill discoverable without a bootstrap prompt, update this guide, its `CONCEPT.md` and `index.md` as described in the [repository's deploy instructions](../../AGENTS.md). For an OpenCode deployment, include the exact path used for discovery. When testing manual use in Gemini or another tool, record what worked, whether it handled the frontmatter, and any script or tool limits.
- See [contributor prompts](bootstrap.md#contributor-steps) for workspace maintenance and testing.

For indexed carry-on, planning, a drain or explicit continuation, verify the effective project instructions and `bc-handoff/work-entry.md` in a fresh session. An override may replace the root file; a catalog or duplicate skill link doesn't prove a command loaded. Use the canonical skill if an alias fails. The [setup pack](install-packs.md#bc-setup-project) supplies discovery without the continuation skill; [its own pack](install-packs.md#bc-continue-work-sequence) adds it.

For isolated [Sequence continuation tests](../../concepts/bc-continue-work-sequence/tests/pressure-breaks-never-hide-work-2026-12-27.md), load the skill with its matching `checkpoint.py` and `command.py` and the installed sibling `bc-setup-project` containing `sequence_policy.py` and `work_index.py`. Use [reviewed enrollment](../../concepts/bc-setup-project/body/MIGRATIONS.md#sequence-coordination) on a disposable project; never copy a registration into a second clone. A missing helper or one that consumes break text is unsupported: upgrade before continuing. The [guarded loader](../../concepts/bc-continue-work-sequence/tests/pressure-command-authority.md) is limited to Pi and Codex; actual councils need Pi and their own packs. [Complete runs](../../concepts/bc-continue-work-sequence/tests/installed-line-results-2026-12-28.md) from copied and symlinked installs were tried on Pi only, with a stand-in council. On Codex only the loader was tried; Claude Code, OpenCode and other hosts are untested.

### Portability rules

- **Keep host paths out of pressure evidence.** The Pi sandbox replaces the home and agent-folder paths in saved prompt JSON. Workspace lint and the portability check flag host paths in non-exempt tracked files.
- **Frontmatter is optional metadata.** Agent Skills-aware harnesses may use it; other harnesses should ignore the YAML block and follow the Markdown body.
- **Bootstrap beats copying.** If a harness lacks native skills, use a paste/read instruction that points at the canonical file instead of duplicating the concept.
- **Kernel stays tiny.** Always-injected base context should come from `agent-kernel`; keep specialized workflows as on-demand skills/concepts.
- **OpenCode commands stay thin.** Slash commands for CONFIG concepts only load the canonical Agent Skill; workflow instructions stay in `concepts/<name>/body/`. The global plugin generates wrappers dynamically and never replaces an explicit command.
- **Machine tools are optional unless a workflow requires them.** See [what the pipeline needs](pipeline.md#what-the-pipeline-needs) for the required roles and the fallbacks for machine tools.
- **Publishing needs publish authorization.** Harness/project trust only permits loading instructions; push/PR/release actions require current user instruction or a matching rule in `~/.config/agent-concepts/publish.yaml`.
- **Test by consuming harness.** Pressure-test discipline concepts in the current harness by default so the run spends this session's/provider's tokens and validates the harness actually being used. Keep reasoning/thinking low for pressure runs unless the user explicitly asks otherwise. If a pressure test must use Claude Code as the subagent harness, invoke Haiku with low thinking (for example `claude -p --model haiku --thinking low ...`) unless the user explicitly asks for a larger Claude model. If a GPT/OpenAI-family harness is used, set low reasoning effort/thinking (for example Pi: `pi -p --model openai/<gpt-model> --thinking low ...`; Codex/OpenAI harnesses: use their low reasoning-effort flag/config). Prefer bounded/non-interactive runs (`--no-session`/ephemeral where available) and minimal context loading so fixture setup doesn't balloon token use.

## Unknowns to resolve

- Codex and Claude Code give a family or display name in session. How to verify the configured model ID from that name remains open.
- Whether Gemini has a durable skills directory worth symlink-deploying.
- Grok/Composer auto-invocation pressure runs for discipline concepts (discovery verified 2026-07-04; gate adherence not yet re-tested on these harnesses).
- Muse user-rules load was installed 2026-11-02; a live session recap/`git` clash pressure run has not been done.

Copied kernel-delta drift (including Muse) is WARN-only in lint when pairs are configured in private `~/.config/agent-concepts/kernel-copies.json`; see [example](../examples/kernel-copies.example.json).
Project skill-copy drift is also WARN-only when repositories are configured in private `~/.config/agent-concepts/skill-copies.json`; see [example](../examples/skill-copies.example.json) for plain paths and per-repo `intentional` skill-name allowlists. Comparisons prefer private overrides over public canon and ignore OS/Syncthing debris.

UI design deploy targets and current status: [bc-design](../../concepts/bc-design/CONCEPT.md).
Guardrails deploy targets and current status: [bc-performance-guardrails](../../concepts/bc-performance-guardrails/CONCEPT.md).
