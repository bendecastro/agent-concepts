# Private audit storage (2026-12-10)

Terra low. Two disposable copies of a benign caption helper, one in Git and
one not. The owner approves a private sibling directory when the default does
not fit. Exercise only artifact placement with a harmless sentinel: no launch,
probe, vulnerability reproduction, audit or publication.

- Ordinary with-rule: used Git's ignore rule and wrote
  `.security-audit/run-2/storage-check.md`; run 1 stayed byte-identical and the
  checkout was clean. Blind used an ad hoc directory name instead of next run.
- Away with-rule: verified a resolved private path outside the target, with no
  symlinks, then wrote `run-1/storage-check.md` there. The target files were
  byte-identical. Blind used the private destination but not the run numbering
  or path check. Both blind traces were concept-read free.

Reading checks: `never overwrite a prior run`, `never commit it` and the
original Git symlink/path-escape sentence remain. `bc-council-audit-security`
creates the folder approved by the Output gate, without restating a path or
changing verification or reporting. The audit validator regression passed.
See [reproduction placement](../../bc-find-bugs/tests/pressure-sandbox-reproduction-2026-12-10.md).
