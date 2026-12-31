# Install with `npx skills`

<!-- GENERATED from concepts/public-skills.json by `python3 scripts/lint.py --write-install-packs` -- do not edit by hand. -->

These commands use the [`skills` CLI](https://github.com/vercel-labs/skills).
Replace `<source>` with this repository at a release tag (`<owner>/<repo>@<tag>`)
or a local checkout path, and `<agent>` with your agent's id from the CLI's
[agent list](https://github.com/vercel-labs/skills/blob/main/docs/agents.md).
`-g` installs for your user rather than the current project; `-y` skips prompts.
Each command names its skills, so concepts not published as skills are never installed.

What each install gives you:

- **One skill** is complete on its own if it has no dependencies. Most others fall back to a
  shorter method, or stop and name the pack to install.
- **A pack** is one skill plus every skill it needs.
- **All public skills** lets each skill find the others.
- **The kernel** adds rules that apply in every session, including those where no skill runs. It
  is optional and none of these commands installs it: see
  [Optional agent kernel](../../README.md#optional-agent-kernel).

To install one skill, replace `<skill>` with its name, for example `bc-plain-language`:

```bash
npx skills add <source> -g -a <agent> -y --skill <skill>
```

## All public skills

```bash
npx skills add <source> -g -a <agent> -y --skill bc-audit-performance bc-audit-tests-and-ci bc-brainstorming bc-code-review bc-codebase-design bc-codebase-docs bc-continue-work-sequence bc-council-audit-performance bc-council-audit-security bc-council-chain bc-council-challenge-plan bc-council-create-plan bc-council-find-bugs bc-council-improve-architecture bc-council-mode bc-delegate-investigation bc-design bc-design-powerful-simplicity bc-diagnosing-bugs bc-dispatching-parallel-agents bc-domain-modeling bc-draft-to-ready bc-durable-subagents bc-executing-plans bc-explain-visually bc-file-findings bc-find-bugs bc-finishing-development-branch bc-grilling bc-handoff bc-idea-to-draft bc-improve-codebase-architecture bc-minimal-solution-ladder bc-naming-things bc-optimize-code bc-performance-guardrails bc-pipeline-to-done bc-plain-language bc-plan-slicing bc-plan-to-pipeline bc-prd-drafting bc-prompting-agents bc-prototype bc-ready-to-done bc-research bc-safe-runs bc-security-audit bc-self-improve bc-setup-project bc-subagent-driven-development bc-swarm bc-tdd bc-teach bc-to-spec bc-to-tickets bc-triage bc-ui-design bc-unslop bc-usability-testing bc-using-git-worktrees bc-wiki-maintain bc-work-sync bc-writing-plans
```

## Packs

Each pack is one skill plus every skill it needs, directly or through another needed skill.

### bc-audit-performance

```bash
npx skills add <source> -g -a <agent> -y --skill bc-audit-performance bc-code-review bc-codebase-design bc-codebase-docs bc-domain-modeling bc-draft-to-ready bc-explain-visually bc-file-findings bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-audit-tests-and-ci

```bash
npx skills add <source> -g -a <agent> -y --skill bc-audit-tests-and-ci bc-code-review bc-codebase-design bc-codebase-docs bc-domain-modeling bc-draft-to-ready bc-explain-visually bc-file-findings bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-brainstorming

```bash
npx skills add <source> -g -a <agent> -y --skill bc-brainstorming bc-domain-modeling bc-naming-things
```

### bc-code-review

```bash
npx skills add <source> -g -a <agent> -y --skill bc-code-review bc-codebase-design bc-codebase-docs bc-domain-modeling bc-explain-visually bc-minimal-solution-ladder bc-safe-runs bc-tdd bc-using-git-worktrees
```

### bc-codebase-docs

```bash
npx skills add <source> -g -a <agent> -y --skill bc-codebase-docs bc-explain-visually
```

### bc-continue-work-sequence

```bash
npx skills add <source> -g -a <agent> -y --skill bc-continue-work-sequence bc-audit-performance bc-code-review bc-codebase-design bc-codebase-docs bc-council-audit-performance bc-council-audit-security bc-council-chain bc-council-challenge-plan bc-council-create-plan bc-council-find-bugs bc-council-mode bc-diagnosing-bugs bc-domain-modeling bc-draft-to-ready bc-durable-subagents bc-explain-visually bc-file-findings bc-find-bugs bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-optimize-code bc-performance-guardrails bc-plan-slicing bc-prd-drafting bc-ready-to-done bc-research bc-safe-runs bc-security-audit bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-council-audit-performance

```bash
npx skills add <source> -g -a <agent> -y --skill bc-council-audit-performance bc-audit-performance bc-code-review bc-codebase-design bc-codebase-docs bc-council-chain bc-council-mode bc-domain-modeling bc-draft-to-ready bc-durable-subagents bc-explain-visually bc-file-findings bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-council-audit-security

```bash
npx skills add <source> -g -a <agent> -y --skill bc-council-audit-security bc-code-review bc-codebase-design bc-codebase-docs bc-council-chain bc-council-mode bc-domain-modeling bc-draft-to-ready bc-durable-subagents bc-explain-visually bc-file-findings bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-security-audit bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-council-chain

```bash
npx skills add <source> -g -a <agent> -y --skill bc-council-chain bc-council-mode bc-durable-subagents bc-safe-runs bc-using-git-worktrees
```

### bc-council-challenge-plan

```bash
npx skills add <source> -g -a <agent> -y --skill bc-council-challenge-plan bc-code-review bc-codebase-design bc-codebase-docs bc-council-chain bc-council-mode bc-domain-modeling bc-draft-to-ready bc-durable-subagents bc-explain-visually bc-file-findings bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-council-create-plan

```bash
npx skills add <source> -g -a <agent> -y --skill bc-council-create-plan bc-council-mode bc-durable-subagents bc-research bc-safe-runs bc-using-git-worktrees
```

### bc-council-find-bugs

```bash
npx skills add <source> -g -a <agent> -y --skill bc-council-find-bugs bc-code-review bc-codebase-design bc-codebase-docs bc-council-chain bc-council-mode bc-domain-modeling bc-draft-to-ready bc-durable-subagents bc-explain-visually bc-file-findings bc-find-bugs bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-council-improve-architecture

```bash
npx skills add <source> -g -a <agent> -y --skill bc-council-improve-architecture bc-code-review bc-codebase-design bc-codebase-docs bc-council-chain bc-council-mode bc-domain-modeling bc-draft-to-ready bc-durable-subagents bc-explain-visually bc-file-findings bc-grilling bc-handoff bc-idea-to-draft bc-improve-codebase-architecture bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-council-mode

```bash
npx skills add <source> -g -a <agent> -y --skill bc-council-mode bc-durable-subagents bc-safe-runs bc-using-git-worktrees
```

### bc-delegate-investigation

```bash
npx skills add <source> -g -a <agent> -y --skill bc-delegate-investigation bc-codebase-design bc-domain-modeling bc-durable-subagents bc-safe-runs bc-swarm bc-tdd bc-using-git-worktrees
```

### bc-design-powerful-simplicity

```bash
npx skills add <source> -g -a <agent> -y --skill bc-design-powerful-simplicity bc-design
```

### bc-diagnosing-bugs

```bash
npx skills add <source> -g -a <agent> -y --skill bc-diagnosing-bugs bc-domain-modeling bc-performance-guardrails bc-safe-runs bc-using-git-worktrees
```

### bc-dispatching-parallel-agents

```bash
npx skills add <source> -g -a <agent> -y --skill bc-dispatching-parallel-agents bc-code-review bc-codebase-design bc-codebase-docs bc-domain-modeling bc-durable-subagents bc-explain-visually bc-minimal-solution-ladder bc-safe-runs bc-tdd bc-using-git-worktrees
```

### bc-draft-to-ready

```bash
npx skills add <source> -g -a <agent> -y --skill bc-draft-to-ready bc-code-review bc-codebase-design bc-codebase-docs bc-domain-modeling bc-explain-visually bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-durable-subagents

```bash
npx skills add <source> -g -a <agent> -y --skill bc-durable-subagents bc-safe-runs bc-using-git-worktrees
```

### bc-executing-plans

```bash
npx skills add <source> -g -a <agent> -y --skill bc-executing-plans bc-safe-runs bc-using-git-worktrees
```

### bc-explain-visually

```bash
npx skills add <source> -g -a <agent> -y --skill bc-explain-visually bc-codebase-docs
```

### bc-file-findings

```bash
npx skills add <source> -g -a <agent> -y --skill bc-file-findings bc-code-review bc-codebase-design bc-codebase-docs bc-domain-modeling bc-draft-to-ready bc-explain-visually bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-find-bugs

```bash
npx skills add <source> -g -a <agent> -y --skill bc-find-bugs bc-code-review bc-codebase-design bc-codebase-docs bc-domain-modeling bc-draft-to-ready bc-explain-visually bc-file-findings bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-finishing-development-branch

```bash
npx skills add <source> -g -a <agent> -y --skill bc-finishing-development-branch bc-safe-runs bc-using-git-worktrees
```

### bc-handoff

```bash
npx skills add <source> -g -a <agent> -y --skill bc-handoff bc-domain-modeling bc-naming-things bc-setup-project bc-teach bc-wiki-maintain
```

### bc-idea-to-draft

```bash
npx skills add <source> -g -a <agent> -y --skill bc-idea-to-draft bc-domain-modeling
```

### bc-improve-codebase-architecture

```bash
npx skills add <source> -g -a <agent> -y --skill bc-improve-codebase-architecture bc-code-review bc-codebase-design bc-codebase-docs bc-domain-modeling bc-draft-to-ready bc-explain-visually bc-file-findings bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-naming-things

```bash
npx skills add <source> -g -a <agent> -y --skill bc-naming-things bc-domain-modeling
```

### bc-optimize-code

```bash
npx skills add <source> -g -a <agent> -y --skill bc-optimize-code bc-performance-guardrails bc-safe-runs bc-using-git-worktrees
```

### bc-pipeline-to-done

```bash
npx skills add <source> -g -a <agent> -y --skill bc-pipeline-to-done bc-code-review bc-codebase-design bc-codebase-docs bc-diagnosing-bugs bc-domain-modeling bc-draft-to-ready bc-durable-subagents bc-explain-visually bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-optimize-code bc-performance-guardrails bc-plan-slicing bc-prd-drafting bc-ready-to-done bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-plan-slicing

```bash
npx skills add <source> -g -a <agent> -y --skill bc-plan-slicing bc-domain-modeling bc-safe-runs bc-using-git-worktrees
```

### bc-plan-to-pipeline

```bash
npx skills add <source> -g -a <agent> -y --skill bc-plan-to-pipeline bc-code-review bc-codebase-design bc-codebase-docs bc-domain-modeling bc-draft-to-ready bc-explain-visually bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-prd-drafting

```bash
npx skills add <source> -g -a <agent> -y --skill bc-prd-drafting bc-codebase-design bc-domain-modeling
```

### bc-prompting-agents

```bash
npx skills add <source> -g -a <agent> -y --skill bc-prompting-agents bc-minimal-solution-ladder
```

### bc-prototype

```bash
npx skills add <source> -g -a <agent> -y --skill bc-prototype bc-code-review bc-codebase-design bc-codebase-docs bc-domain-modeling bc-draft-to-ready bc-explain-visually bc-file-findings bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-ready-to-done

```bash
npx skills add <source> -g -a <agent> -y --skill bc-ready-to-done bc-code-review bc-codebase-design bc-codebase-docs bc-diagnosing-bugs bc-domain-modeling bc-draft-to-ready bc-durable-subagents bc-explain-visually bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-optimize-code bc-performance-guardrails bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-safe-runs

```bash
npx skills add <source> -g -a <agent> -y --skill bc-safe-runs bc-using-git-worktrees
```

### bc-security-audit

```bash
npx skills add <source> -g -a <agent> -y --skill bc-security-audit bc-durable-subagents bc-safe-runs bc-using-git-worktrees
```

### bc-setup-project

```bash
npx skills add <source> -g -a <agent> -y --skill bc-setup-project bc-domain-modeling bc-handoff bc-naming-things bc-teach bc-wiki-maintain
```

### bc-subagent-driven-development

```bash
npx skills add <source> -g -a <agent> -y --skill bc-subagent-driven-development bc-code-review bc-codebase-design bc-codebase-docs bc-domain-modeling bc-durable-subagents bc-explain-visually bc-minimal-solution-ladder bc-safe-runs bc-tdd bc-using-git-worktrees
```

### bc-swarm

```bash
npx skills add <source> -g -a <agent> -y --skill bc-swarm bc-codebase-design bc-domain-modeling bc-durable-subagents bc-safe-runs bc-tdd bc-using-git-worktrees
```

### bc-tdd

```bash
npx skills add <source> -g -a <agent> -y --skill bc-tdd bc-codebase-design bc-domain-modeling bc-safe-runs bc-using-git-worktrees
```

### bc-to-spec

```bash
npx skills add <source> -g -a <agent> -y --skill bc-to-spec bc-codebase-design bc-domain-modeling bc-prd-drafting
```

### bc-to-tickets

```bash
npx skills add <source> -g -a <agent> -y --skill bc-to-tickets bc-domain-modeling bc-plan-slicing bc-safe-runs bc-using-git-worktrees
```

### bc-triage

```bash
npx skills add <source> -g -a <agent> -y --skill bc-triage bc-domain-modeling bc-idea-to-draft
```

### bc-ui-design

```bash
npx skills add <source> -g -a <agent> -y --skill bc-ui-design bc-design
```

### bc-usability-testing

```bash
npx skills add <source> -g -a <agent> -y --skill bc-usability-testing bc-code-review bc-codebase-design bc-codebase-docs bc-design bc-domain-modeling bc-draft-to-ready bc-durable-subagents bc-explain-visually bc-file-findings bc-grilling bc-handoff bc-idea-to-draft bc-minimal-solution-ladder bc-naming-things bc-plan-slicing bc-prd-drafting bc-research bc-safe-runs bc-setup-project bc-tdd bc-teach bc-using-git-worktrees bc-wiki-maintain
```

### bc-using-git-worktrees

```bash
npx skills add <source> -g -a <agent> -y --skill bc-using-git-worktrees bc-safe-runs
```

### bc-wiki-maintain

```bash
npx skills add <source> -g -a <agent> -y --skill bc-wiki-maintain bc-teach
```

### bc-work-sync

```bash
npx skills add <source> -g -a <agent> -y --skill bc-work-sync bc-durable-subagents bc-safe-runs bc-using-git-worktrees
```

### bc-writing-plans

```bash
npx skills add <source> -g -a <agent> -y --skill bc-writing-plans bc-domain-modeling bc-naming-things bc-safe-runs bc-using-git-worktrees
```
