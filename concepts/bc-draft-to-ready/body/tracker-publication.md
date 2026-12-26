# Tracker publication

Before any write on this page, check that the user did not narrow the request (see **Tracker or no tracker** in `SKILL.md`). This covers issues, labels, edits and closing.

## Parent

5. **Publish the PRD parent issue (tracker mode only; skip without a tracker).** The parent is a planning/coordination artifact, not a drainable implementation task, so do **not** label it `ready-for-agent`. Its body is a coordination pointer, not a second copy of the PRD (a duplicated PRD drifts from the canonical one): the problem/solution summary plus `Planning artifacts: <path of the work item or change folder>` (use the intended project path, not a temporary assembly path).
   ```
   gh issue create --title "PRD: <feature name>" --body-file <summary-with-pointer>
   ```
   Keep the returned issue number as the parent and record it on the work item's `Issue:` line (in `plan.md` for a large item). Only implementation slices get the `ready-for-agent` label. A small item with a single slice skips the parent: its one slice issue goes on the `Issue:` line in step 8.

## Pending tags

Tag each new or changed requirement `(pending #<parent>)` (the single slice's issue for a small item) so unimplemented spec text is detectable; whoever touches the spec after the queue drains drops the tag.

## Slices

Apply step 7’s plan review before handing off tracker slices. Create slices in dependency order (blockers first) so real `#NN` fill each "Blocked by"; put `## Parent #<parent>` (when there is a parent), the `Plan review:` line and the item's state tables or its `State model: none, …` line in each slice body. Add `--label ready-for-agent` only when the review clears handoff; otherwise create issues without the label or defer creating them. Each slice body must include an `## Agent Brief`-equivalent contract (desired behavior, key interfaces/domain concepts, acceptance criteria, out-of-scope, blockers) so `/bc-ready-to-done` can run AFK without prior conversation:
   ```
   gh issue create --title "<slice title>" --body-file <path>  # add --label ready-for-agent only when Plan review clears
   ```
   When the source is a `draft`-labelled issue, the label timing is the same whichever route you take: the plan written into the source issue's body, or separate slice issues created unlabelled (a small item's one slice issue is such a slice). While `Plan review:` is pending, no issue gets `ready-for-agent`, and the source keeps `draft` and stays open. Once the review clears, `ready-for-agent` is added only to the slice issue(s) (to the source itself when the plan is in its body, in the same edit that removes `draft`), and `draft` comes off the source, which then either is the parent of the slices or is closed with links to them; otherwise the next survey plans it again. Then record the real numbers. With a table: write the final breakdown into the item's `## Steps` (a large item's `plan.md`), each unchecked step with slice title, its issue `#NN`, blocked-by references, user stories covered, done-criteria and out-of-scope from the issue brief; a small item also records its slice issue on the `Issue:` line. The folder the item sits in and its checked steps are its status, so add no status text. Without a table: write `docs/changes/<change-slug>/tasks.md` with the same entries. It's the map of the change, written once the real numbers exist — **not** a status board: completion state lives only in the tracker (duplicated state drifts; whoever wants status runs `gh issue list`).

## Close-out

If the final item path differs from the intended path in the parent’s `Planning artifacts:` pointer, update it. Report the parent and slice issue numbers. For standalone issues or a linked item in work-ready, recommend the handoff only for slice issues that actually have the `ready-for-agent` label: **"Next: `/bc-ready-to-done` to execute this queue autonomously."** Otherwise report what blocks handoff.
