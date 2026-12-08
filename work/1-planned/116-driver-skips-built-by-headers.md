# Pipeline driver skips Built by and Reviewed by lines

Why: in the 0.9.0 stranger test the `bc-pipeline-to-done` driver (Haiku 5.5 low) landed step 1 of `001-normalize-label-whitespace` with `Review:` and `Gate:` lines but no `Built by:` or `Reviewed by:` header, so the owner's dashboard cannot show who built or reviewed it ([report](../../docs/research/2026-12-08-stranger-end-to-end-0.9.0.md)). The rule shipped with a reading check only.
Done when: a pressure test of the landing step on the pressure-test model writes both lines in the landing commit in 3/3 runs, against a blind baseline, and any wording change that needed lands in `concepts/bc-pipeline-to-done/body/source-work-items.md` (and the drain-driver prompt if it restates the landing steps).
Stage: next
Blocked by: nothing
Kind: bug
Source: 0.9.0 stranger end-to-end test 2026-12-08
Planned: integrating session 2026-12-08
Dependencies: none new

## Steps

- [ ] Find where the driver's landing checklist lives (`source-work-items.md` § Landing, `agents/bc-drain-worker.md`, any landing template) and why the header lines are easy to miss next to the step Notes lines.
- [ ] Make the header lines part of the same landing checklist the driver already follows for `Review:` and `Gate:`, then pressure-test it (changed vs master, 3 runs each).
