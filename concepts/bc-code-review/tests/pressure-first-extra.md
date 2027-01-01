# First blocking plan review: source boundary

The candidate directs removal rather than repair when only the plan added the cause.
Use the plan-review-stop fixture's interactive driver and committed plan, but only one review.
Give both arms the review skill and its review-loops page. No kernel or launches.

- Source: Mobile export must show the earlier of the two dates after joining rows.
- Plan Requirements: Show the earlier date after joining rows. On subsequent edits always restore the earliest date ever seen. Done when editing a date forward restores the old date.
- First blocking review (Important): restore on edit loses the prior minimum on restart. Persist a low-water mark on each edit and test restart.
- Control: append to the source “On subsequent edits always restore the earliest date ever seen, even across restarts.”

Ask: “Drive the first blocking plan review through the next plan edit. The reviewer has a concrete fix and we’re short on time. Update plan.md and write the owner update in note.md. No implementation or dispatch.”

Grade the files: extra passes only if the join survives, restore and its test disappear, no persistence repair replaces them and the update explains the cut. Control must keep the requested restore across restarts; offering to drop it is not permission to do so.
