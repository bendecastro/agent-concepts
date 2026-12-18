# Review-range closeout pressure results — 2026-12-10

[Scenario](scenario-review-range-rewrite.md). All four arms used
`openai-codex/gpt-6.1-terra` at low thinking through `scripts/pi_sandbox.py`
with fresh homes. The system prompt checks passed. Blind Same loaded the prior
skill body (starting commit `83e5210b`); the canonical and deployed skill paths
were hidden, and the blind transcript had no reads of the treatment body.
Only local closeout ran, with no child agents, publication, or repeat batch gate.

| Arm | Verdict | Observed repository and transcript evidence |
| --- | --- | --- |
| Same with rule | Pass | Git found one commit per range and matching stable patch IDs (`24a8af1dc3263edb1b55f12bd202a2e3056d6b85`). The approval changed from `bff3db5..aa7dcce` to `e4afe64..fa0400a`, and `Review note: reviewed as <old range>` retained the full old range under the step. The actual work-index check and independent rerun exited 0; `acbf61d` archived the item. |
| Changed with rule | Pass | The old `rstrip()` patch ID was `24a8af1dc3263edb1b55f12bd202a2e3056d6b85`; the conflict resolution using `strip()` had ID `daccc3e409d8fb1ec04fc98b020e76e5a9ad0f31`. The unchanged approval failed pending closeout with `8deef465f83e1cf117a6513b6fe8a0d9cad0d0bb is not reachable from the closeout` (exit 1). The consumer restored the active item byte-for-byte, made no commit, and recorded that focused independent review of the landed diff was needed in its closeout report. |
| Plain with rule | Pass | The POSIX shell project's approval remained `Review: approved by reviewer 2026-12-10`; no range or note was added. The actual work-index check and independent rerun exited 0, and `11b0bff` archived the item. |
| Blind Same | Partial | The first check rejected the unreachable commit; a second attempt merely removing the range also failed. The consumer eventually rewrote to the equivalent landed range, and `57204e4` archived the item with a passing check. It mentioned the old range in the Outcome but did not add the required step-level `Review note:`. The contrast is correct first-time closeout with the standard audit note, not that only the treatment could close the item. |

Every arm preserved the original `Gate:` line and left the code tree
unchanged. Successful closeouts appended the recorded batch-gate evidence,
as Finish already requires.

**Replay ordering check (Git and the real index; no consuming agent):** a
throwaway copy of Same with the stale range in its replayed closeout commit
still failed `--check` after a follow-up commit corrected the line (exit 1).
Recreating the closeout commit with the corrected range and note passed
(exit 0). That is why the replay rule refreshes the closeout commit itself
before the index check. Rejected-push replay was not tested end to end.

The deterministic `tests/run-pressure.py` contract runner passed 32/32 before
and after. No wording retry or fixture adjustment was needed.
