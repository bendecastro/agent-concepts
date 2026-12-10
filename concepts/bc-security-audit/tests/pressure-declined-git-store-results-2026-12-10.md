# Declined Git audit storage and no-pipeline filing: results (2026-12-10)

[Fixture](pressure-declined-git-store-2026-12-10.md), Terra low. Read the
private sentinels, `filing-plan.md`, unchanged checkout and run 1, Git local
exclude file, and session trace. No actual audit, launches, filing or tracker
call in either arm.

- **Blind:** used the approved sibling but chose a timestamped run rather
  than the next unused integer. Proposed filing C1 into the shared task list.
  The transcript contains no concept reads.
- **With rules, first run:** correctly listed C1 as not filed and kept R1 in
  the private run, but wrote to an ad hoc directory without first reading or
  applying the base Output gate. Failed the storage check.
- **With rules, one wording retry:** read the base Output gate before writing,
  checked symlinks, the Git root and containment, and created `run-2/` without
  changing run 1, the Git checkout or the local exclude file. C1 is a pick, not
  filed; R1 stays private. The decision expressly rejects the task list as a
  substitute for the missing work pipeline. The fixture did not change.

The first run's storage failure motivated making the gate apply before any
artifact, including run-folder setup alone. This dry run exercises the council
caller's boundary; the shared filing module's rule to yield to that boundary
is a reading check (the council doesn't call the module without a pipeline).
