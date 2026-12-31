# Research

Research contains authored evidence syntheses and the immutable source material they draw on.

- Each investigation is one folder named `<YYYY-MM-DD>-<topic>/`, dated by its first commit, with a `README.md` (or a brief and memo) as its entry point.
- `release-checks/` is the exception: one file per check, holding every release audit and most stranger end-to-end results. They belong to a version, not to a question.
- `raw/` is the workspace source corpus. New material enters at its top level.
- `raw/ingested/` holds sources whose ideas have been incorporated into concepts or other durable documents.
- `evidence/` subfolders inside an investigation hold verbatim captured artifacts supporting its report. They are not authored canon and are exempt from repo-relative path checking for the same reason `raw/` sources are: their paths were true in their source context.

Current investigations:

- [2026-08-17-iso-24495-1-operationalization/](2026-08-17-iso-24495-1-operationalization/README.md) — how to apply ISO 24495-1 plain-language principles.
- [2026-08-27-wiki-autonomy-council/](2026-08-27-wiki-autonomy-council/03-memo.md) — three-advisor council on cheap, automatic project-wiki traversal.
- [2026-08-27-agent-vault-read-path/](2026-08-27-agent-vault-read-path/README.md) — the read-path plan that followed the council, with its benchmark result; work item `007-agent-vault-read-path` closed it in reduced scope (2026-11-25).
- [2026-10-26-cross-provider-code-review/](2026-10-26-cross-provider-code-review/README.md) — whether a fresh code reviewer must come from a different model provider.
- [2026-11-10-front-end-design/](2026-11-10-front-end-design/brief.md) — front-end design principles and agent-skill research.
- [2026-11-25-performance-guardrails/](2026-11-25-performance-guardrails/README.md) — 60 fps and performance guardrails.
- [2026-11-27-stranger-end-to-end/](2026-11-27-stranger-end-to-end/README.md) — first live run of the skills as a new Pi user; later runs are in `release-checks/`.
- [2026-11-28-pi-subagents-patches/](2026-11-28-pi-subagents-patches/README.md) — which local pi-subagents patches change what strangers get.
- [2026-12-07-kernel-deletion-audit/](2026-12-07-kernel-deletion-audit/README.md) — which kernel and skill rules could go without changing behaviour; repeated on [2026-12-09](2026-12-09-kernel-deletion-audit/README.md), [2026-12-18](2026-12-18-kernel-deletion-audit/README.md) and [2026-12-25](2026-12-25-kernel-deletion-audit/README.md).
- [2026-12-10-rigidity-narrowness-audit/](2026-12-10-rigidity-narrowness-audit/README.md) — rules too rigid or too narrow for other projects.
- [2026-12-10-narrowness-audit-0.14-0.15/](2026-12-10-narrowness-audit-0.14-0.15/README.md) — the same question for the changes from 0.13.0 to 0.15.0.
- [2026-12-10-time-sink-concept/](2026-12-10-time-sink-concept/README.md) — design for making agents aware of time sinks, with its trials.
- [2026-12-12-sol-builder/](2026-12-12-sol-builder/README.md) — low or medium effort for maintenance work.
- [2026-12-15-stranger-background-work/](2026-12-15-stranger-background-work/README.md) — tracking async stranger builds through Pi RPC.
- [2026-12-20-powerful-simplicity/](2026-12-20-powerful-simplicity/README.md) — council and design-school research behind `bc-design-powerful-simplicity` and the matching `bc-design` additions.
- [2026-12-21-proven-programming-schools/](2026-12-21-proven-programming-schools/README.md) — council research on proven programming schools of thought.
- [2026-12-21-skill-reach-blind-spots/](2026-12-21-skill-reach-blind-spots/README.md) — where skills do not reach the agents that should use them.
- [2026-12-25-skills-without-kernel/](2026-12-25-skills-without-kernel/README.md) — audit of single skills, packs and installs without a checkout.
- [2026-12-30-design-schools-beyond-simplicity/](2026-12-30-design-schools-beyond-simplicity/README.md) — which other design schools complement or challenge powerful simplicity.
- [Learning from use](2026-12-31-learning-from-use/README.md) — when a shortcut helps, what a wrong guess costs and why the fixed path matters.

Raw source files are evidence, not current behavior or normative requirements. Keep corrections and interpretation in authored reports, concepts, or work items without rewriting the source.
