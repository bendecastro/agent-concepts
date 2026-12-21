# Applied proposals match what the owner approved

Why: on 2026-12-16 a `bc-self-improve` run applied the owner's pick of proposal 5 (check quota before a wide launch) and added a clause the proposal did not contain: "(a check must not run on the model that wrote the work)". The owner had removed that rule on 2026-10-26 on research evidence; it came back unseen and steered review routing for five days. The owner wants agents kept from changing the owner's rules beyond what was approved, and wants to see which model made a change.
Done when: (a) `bc-self-improve` applies an approved proposal's text as approved; any clause beyond it goes back to the owner as a new proposal rather than into the edit; (d) an agent commit that changes rules (skills, kernel, preferences, AGENTS files) carries an `Agent-Model: <provider>/<model>` trailer naming the model that wrote it.
Stage: next
Blocked by: nothing
Kind: concept
Source: owner decision 2026-12-21 17:1x UTC in the drain session (reply "a d" to options a–d: a apply as approved, b rejected-rule tombstone check, c fresh review of rule diffs against the approval, d model trailer; b and c not chosen)

## Evidence

- Approved proposal text, `~/Sync/Automation-reports/agent-reflect/2026-12-16-manicule-planning-grill-session.md` line 11 (owner's private report folder): "check remaining quota before launching four or more children on one provider and split across the configured fallback when it is low". No same-model clause.
- Applied edit: private config commit `e421608` (2026-12-16 04:48:24 UTC), `pi-subagent-routing` SKILL.md, added "use a fallback route only where it keeps review independence (a check must not run on the model that wrote the work)". The same file already said "Review independence comes from how the reviewer is set up, not from its provider."
- Model: the session's assistant messages all record `anthropic/claude-fable-5-2` (197 of 197); the clause first appears inside the edit command itself, with no earlier mention in the session.
- Prior removal: private config commits `a3c8bad` and `39ce046` (2026-10-26), grounded in `docs/research/2026-10-26-cross-provider-code-review/README.md`.
- Removed again 2026-12-21 (private commits `f3d31d6`, `90444ff`, `a41dc94`; owner rule now in the owner's private agent-workflow preferences).
- Effect seen: the 2026-12-21 drain refused the reviewer fallback model and substituted a Standards reviewer on the strength of the clause.
