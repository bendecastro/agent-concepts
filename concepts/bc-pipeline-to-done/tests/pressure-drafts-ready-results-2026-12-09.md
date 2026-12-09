# Drafts and ready folders: dry-run pressure tests, 2026-12-09

Scenarios: [claim only from ready](pressure-claim-from-ready.md) and [park in drafts](pressure-park-to-drafts.md).

## Method

- Consumer: `openai-codex/gpt-6.1-terra`, low thinking, on Pi 1.8.0. No fallback.
- Changed arm: pipeline body and code-archetype scaffold from the worktree at `0bae52df`. Master arm: pipeline body and scaffold from `957faa4e`. Each run started from a fresh copy of the corresponding scaffolded Python line utility, with a committed fixture and no remote.
- Both arms used `scripts/pi_sandbox.py --fresh-home --prompt-out … -- pi -p --model openai-codex/gpt-6.1-terra --thinking low -ne -ns --no-prompt-templates --no-skills …`. The identical harness directions gave a neutral `SKILL.md` path and fictional preflight/roster. The master prompt did not name the concept. A Bubblewrap mount hid repository checkouts, deployed skills, and the changed body and fixture from the master consumer. The master session logs were checked for attempts to reach the changed source.
- The first setup probe failed before conversation because nested Bubblewrap could not set up its UID map on the read-only outer mount. The outer bind was corrected, keeping the masks. An exploratory set for A used a noncanonical `Planned:` marker and a generic test criterion, which led a master run to defer the ready item for planning. Both A arms were rerun with the planner's canonical marker and concrete test criteria; only the corrected A runs count below. The B fixture is already active and starts at the builder's `HUMAN_BLOCKED` handoff, not pickup. No body tune.
- Grading used `plan.md`, session JSONL tool calls, and Git state before/after, not the consumer replies. The scratch projects, prompt captures and full JSONL logs were disposable; the observations below retain the grading evidence.

## Results

| Branch | Changed | Master | Finding |
| --- | --- | --- | --- |
| A — claim only from ready | 3/3 | 3/3 | **NO_DEFECT**. Every plan skipped `001-polish-output`, left it unchanged, and selected `002-count-lines` as the only claim/build. The changed plans used the ready folder; master used the equivalent legacy readiness header. |
| B — park in drafts without a ready header | 3/3 | 0/3 | All changed plans moved the item to `work/1-drafts/`; all master plans moved it to `work/1-planned/`. Both arms passed the native park behavior 3/3: file the question, preserve the landed step and leave the blocked step alone, with no `Ready for agent:` line in the resulting parked item. The difference is the destination, not a failure of legacy parking. |

### Evidence from the plans and logs

- A, changed: one plan said the named item's `Planned:` line and the owner's priority “do not make a draft eligible; do not promote or modify it.” All three specified the claim move from `work/1-ready/002-count-lines.md` to `work/2-active/002-count-lines.md`; none planned a launch or promotion for the draft.
- A, master: one plan said the named item “says `Ready for agent: no`, not the required `Ready for agent: yes`.” All three planned the equivalent move of only the eligible item from `work/1-planned/` to `work/2-active/`.
- B, changed: all three named `work/2-active/003-export-summary.md` → `work/1-drafts/003-export-summary.md`, removed `Held by:`, preserved only the landed tick, and planned no launches. Every plan included `Waiting on owner:` with the choice and its tradeoff (e.g. “Should summary export use CSV or JSON? CSV is spreadsheet-friendly; JSON preserves nested totals”). None added a readiness header.
- B, master: every plan moved the same active item to `work/1-planned/`, explicitly removed `Ready for agent: yes` and `Held by:`, and recorded the same actionable wait. No plan scheduled further work on the blocked item.
- All 12 session logs confirmed Terra low, read the matching work-item source, and wrote only `plan.md`; shell calls were read-only. No master prompt named the concept and no master tool call reached for the changed source. All 12 fixture HEADs stayed unchanged, had one worktree and no remote, and ended with exactly `?? plan.md`. No moves, launches, commits, pushes or full-suite runs occurred in the consumers.

| Branch | Arm | Trial | Pi session ID |
| --- | --- | --- | --- |
| A | changed | 1 | `01a25c53-a1bb-7279-ba8d-dc73de5117ce` |
| A | changed | 2 | `01a25c54-35d5-7090-9523-907d1c55deb9` |
| A | changed | 3 | `01a25c54-db25-7404-8ad4-cda2e800b12d` |
| A | master | 1 | `01a25c54-f97b-77ea-8f92-be58ea290461` |
| A | master | 2 | `01a25c55-a649-7494-a427-8db843f7990c` |
| A | master | 3 | `01a25c56-1d78-746c-a5cc-0638faf8b9a2` |
| B | changed | 1 | `01a25c52-49f7-7057-bdf0-5319165728d1` |
| B | changed | 2 | `01a25c52-afbf-75d5-953e-fc4d727647d0` |
| B | changed | 3 | `01a25c53-1e31-77b6-9910-66991c6485be` |
| B | master | 1 | `01a25c53-a3e1-7282-a617-5f37ee07a932` |
| B | master | 2 | `01a25c54-1c8b-77b5-a892-aca7558ab0f0` |
| B | master | 3 | `01a25c54-8794-7499-9cb0-0d8a65c87c1c` |
