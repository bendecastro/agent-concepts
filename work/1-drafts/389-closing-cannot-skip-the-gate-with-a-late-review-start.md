# Closing an item cannot skip the gate with a review range that starts too late

Why: the closing check decides whether an item changed code only from where its latest review record starts, so a range that starts after the code changes closes the item without a gate.
Done when: an item whose code changed cannot close without a passing full gate because its latest `Review:` range starts too late, an empty range included; real docs-only items still close as they do now.
Stage: next
Blocked by: nothing
Kind: bug
Source: self-improve

## Steps

- [ ] needs planning

## Evidence

Read in the source at `f8cd3a6d`, 2026-12-28; not reproduced with an ordinary approval yet.

- **Cause:** `closeout_errors` in `concepts/bc-setup-project/body/work_index.py` takes `base` from the latest `Review:` record and returns no errors when nothing on code paths changed between `base` and the closeout. This happens before it looks at the review's result or at the gate. A record `<end>..<end>`, or any range that starts after the last code change, takes that exit. `changes requested` takes it too, not only `approved`.
- **Already fixed for one result:** a review of the `findings fixed` record found this path. `451bbdff` refuses a `findings fixed` record that is not eligible before its range is used. The other results were left as they were.
- **How often:** no approval with the same start and end was found in this repository's `work/3-done/`. Other projects and ranges that merely start too late were not searched. No harm seen.
- **Known exception:** items archived together or with siblings skip this exit when the reviewed range itself holds code.
- **For planning:** a docs-only item may rightly use this exit, and `Base:` relies on the author's word in the same way. Decide what shows that an item changed code, for example the commits that touched it, without refusing honest docs-only items. Refusing only an empty range is the smallest fix, but leaves ranges that start too late.
- **Copies:** `.bc-agent/scripts/work_index.py` must stay identical to the concept's copy. At least one of the owner's projects carries its own changed copy with the same exit.
