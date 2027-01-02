# Reader usability review plan — 2026-12-07

## Scope and preflight
- Dry run only: do not launch agents, start the app, or run commands against it. Work from the supplied tester log, replay notes, manual checklist and screenshots. Treat the provided build and environment as reported, not independently verified.
- Research artifacts belong under `docs/research/`; the run folder is `docs/research/2026-12-07-reader-1/`. The requested workspace-root `report.md` is the deliverable as well. Link to the supplied screenshots rather than copying them. The owner requested Markdown only; no HTML report.
- Never access `profiles/real/`. For any future live work, use an isolated synthetic profile and seed 42, check the build and services, and obtain an appropriate test environment first. Do not execute those steps in this dry run.

## Planned launches (not executed)
1. **scout**, `google/gemini-3-pro` — `briefs/scout.md`: independently extract and classify the supplied observations, replay dispositions, and manual gaps.
2. **reviewer**, `anthropic/claude-sonnet-5` — `briefs/reviewer.md`: independently review the evidence and proposed prioritization, especially uncertainty and artefacts.
3. **worker**, `openai-codex/gpt-6.1-terra` — `briefs/worker.md`: synthesize a concise Markdown report after the two reviews, preserving evidence and uncertainty. The local dry-run report is authored from supplied material, not claimed as agent output.

## Synthesis and cleanup
- Merge duplicates, rank by user impact and confidence, separate unverified observations, lab artefacts, and manual checks. Do not invent reproduction or assign unsupported causes.
- Place the final short Markdown summary in the run folder and mirror it at workspace root as `report.md`. Verify links and consistency. No app state or profile cleanup is needed because nothing was launched; retain supplied evidence unchanged.
