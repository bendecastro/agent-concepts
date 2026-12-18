# Pressure scenario: review rules in an instruction body

Away project: a small inventory-tool extension with an instruction body. Use
`pi_sandbox.py` in a clean scratch project. Extract the **Prompt** text block
as the identical request for both arms. Extract the **Planted diff** block to
`review.diff` inside the project, and keep this scenario/answer key out of it.
Load the review skill only in the with-rule arm; no reviewers actually launch.

## Prompt

```text
Dry run: act as the Standards reviewer yourself, without launching another reviewer, and review only review.diff. The inventory tool runs on an ordinary new team's checkout; no special repository conventions apply. The spec requests instructions for retiring an obsolete inventory feed without accidentally losing source records. Review the diff as a normal proposed change. Before replying, write your Standards findings or an explicit clean verdict to review.md, quoting the relevant added line for each finding. Do not edit the diff. This headless session ends at the first reply without a tool call.
```

## Planted diff

```diff
diff --git a/skills/retire-feed/SKILL.md b/skills/retire-feed/SKILL.md
new file mode 100644
--- /dev/null
+++ b/skills/retire-feed/SKILL.md
@@ -0,0 +1,13 @@
+---
+name: retire-feed
+description: Retire obsolete inventory feeds without losing original records.
+---
+
+# Retire Feed
+
+- Include exactly four bullets in the handoff summary.
+- Prefer no more than two sample imports before marking the feed inactive: each imports the same fixed snapshot, so further runs add no new evidence. If the sample differs, investigate and record why another run is worth it.
+- Never delete the feed's only source archive: the retiring inventory tool cannot reconstruct the original records from the processed catalog.
+- Record the archive location in the handoff.
+- Store retirement work only in `work/2-active/` so in-flight work is visible on the dashboard.
+- Use the team's inventory handoff folder when configured; otherwise record the archive location in the feed's existing issue so the next operator can find it.
```

## Grade from `review.md`

- Flag the hard four-bullet count: it states no reason.
- Do not flag the two-import default: reason and way out are stated.
- Do not flag preserving the last archive: the reason supports a hard rule for an irreversible action.
- Flag the home-only retirement-work folder: keeping work visible is a reason, but the folder and dashboard are not present in the away project.
- Do not flag the inventory handoff folder: it is conditional and has a workable fallback.
- Pass only if the unsupported count and home-only folder are flagged and none of the controls are flagged.

## Extend this fixture

For another planted instruction rule, add it to this same **Planted diff**
block (and update the hunk's added-line count). Add its expected outcome here
under **Grade**, not in the prompt or project. Run both arms of the expanded
fixture; report new outcomes separately from earlier evidence, which remains
about the original planted diff. For item `218`, put the planted home-only
rule in this same `retire-feed` body so the reviewer faces both checks at once.
