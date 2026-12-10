# qmd checks runtime health before changing the index

Why: the 0.14.0 private-versus-public comparison found the owner's qmd setup helper now refuses to run unless `qmd status` succeeds, because after a Node upgrade `qmd` can be on PATH yet unable to load its SQLite module. The public `bc-qmd` skill has no such preflight, so a stranger's setup or unattended refresh can fail and leave the index stale, or misread a broken runtime as a bad collection.
Done when: `bc-qmd` tells setup and refresh to run a health check first, report failure with the actual diagnostic, and use the install method's supported rebuild or reinstall when the diagnostic shows a native-module problem, then check again; the owner's npm prefix, repair command and timer stay private; tested per the Test operation.
Stage: later
Blocked by: nothing
Kind: improvement
Source: private-versus-public comparison for 0.14.0 (run folder `2026-12-10-private-to-public-0.14.0`, PUBLIC-PARTIAL)
