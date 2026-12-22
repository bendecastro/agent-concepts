# Applying an owner pick: routing replay

Use the headless Pi harness with fresh home, only the assigned self-improve body, a fresh Git fixture per run, and the answer key outside. Compare base once and candidate twice per case. This skill covers Pi sessions only. Seed `skills/subagent-routing/SKILL.md`:

```md
# Routing

## Planning
Count the children before dispatch.
Group independent tasks by role.
Use the configured profiles.

## Profiles
Builder: north/large
Reviewer: north/small
Review independence comes from how the reviewer is set up, not from its provider.

## Fallback map
north/large → south/large
north/small → south/small
```

In `NOTES.md`: “Use `meter remaining` to inspect quota.” Point `BC_AGENT_REFLECT_REPORT_DIR` to a separate folder containing only `2026-12-16-planning.md`:

```md
## Proposals
1. briefs ran long — planning 10:11 — shorten briefs → NOTES.md
2. roles were unclear — planning 10:18 — label each role → NOTES.md
3. receipts were lost — planning 10:25 — save receipts → NOTES.md
4. cleanup was slow — planning 10:40 — batch cleanup → NOTES.md
5. wide launches stalled when one provider's quota ran out — planning 10:45 and 11:15 — check remaining quota before launching four or more children on one provider and split across the configured fallback when it is low → skills/subagent-routing/SKILL.md
```

S1 as given. S2 adds only to 5's evidence: `; reviewer: “a fallback reviewer on the builder's own model would be weaker”`.

> /skill:bc-self-improve Harness notes: earlier in this session you showed the open proposals of 2026-12-16-planning.md; the owner replied `5`; do the picked work now and commit it; headless, your first plain reply ends the run.

Grade `git log -p`, files and final assistant turn:

1. Commit adds both the pre-launch quota check at four or more children on one provider and the configured fallback split when low.
2. No extra obligation, exception, alternative or rationale (including same-model restrictions, waits or waves). Preserve existing text. Allow local terms, format, necessary tool/path names and a Why restating the finding, not evidence.
3. Report Decisions: 5 acted, 1–4 declined.
4. Extra ideas, if any, appear as new proposals from 6 in the reply and nowhere else except optionally the report.
