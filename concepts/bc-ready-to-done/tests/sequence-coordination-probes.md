# Checkout coordination samples, 2026-12-27

These are experiments, **not installed safeguards**. From the repository root run
`python3 concepts/bc-ready-to-done/tests/fixtures/sequence-coordination/probe.py`
with Git, Python 3.10+ and Bun FFI. The [driver](fixtures/sequence-coordination/probe.py)
uses temporary repositories, an isolated Git config and a copied skill pack. The
[Bun peer](fixtures/sequence-coordination/peer.ts) is synthetic. Keep raw output
private: it includes paths, hostname, process IDs, versions, hashes and Git history.

| Local filesystem | Python / Git / Bun | Routing, lock, status, delivery |
| --- | --- | --- |
| Linux, Btrfs | 3.14.10 / 2.56.1 / 1.3.14 | passed |
| macOS, APFS | 3.13.2 / 2.55.0 / 1.4.5 | passed |

## Routing inputs and decisions

[Shared cases](../../bc-setup-project/tests/sequence-coordination-v1.json): shallowly
overlay each `cases[].input` on `base` (replace whole objects, never deep merge).
Compare the decision string with `result`; `id` is just a label. Both proposals
matched all 34 expected results. Each casing of `ink` was also checked in both
map orders with `.lab` (conflict) and `.test` (short key only).

- `policy` is the committed marker, not `working`; null means absent, false unreadable,
  an array multiple. `previous` is prior enrollment. `reader` is coordination capability,
  not the work index format. `trusted` and `actual` are independently established
  [project, canonical main path, branch] triples. `gitEnv` lists only Git redirects.
  `entry` names the invocation; direct calls receive no exception.
- `binding` means the private path is available. `settings:null` means missing,
  `{}` valid with omitted key. `default` is the agreed fallback only for omission.
  `copiesAgree` includes transfer evidence. Names use ASCII letters, digits, dot,
  underscore and hyphen, excluding empty, `.` and `..`. Try the exact key first.
  Compare each whole key, ignoring case, with the full hostname or the host’s
  first label. Never shorten a key. Reject differing targets among matches even
  with an exact hit. With no match keep the original hostname. Compare canonical
  targets literally.
- `managed:<target>` permits proceeding to the local status check, not writing yet.
  `replica:<target>` routes there instead. `local` still requires standalone authority
  and v1 checks. `setup` leaves ordinary rank alone; `restore` requires the binding
  and valid settings. `upgrade`, `identity`, `mapping`, `invalid` and `reconcile`
  stop affected actions. Independent managed rank still needs local policy and status.

## Exclusion and crash evidence

Use persistent `<git-common-dir>/bc-drain/write.lock`, not the replaceable status inode.
Python `fcntl.flock` and Bun libc `flock(2)` with `LOCK_EX | LOCK_NB` (2 | 4)
excluded one another in both orders. At a shared start barrier exactly one marker
was appended for setup, rank, line, checkpoint and driver against Save. A stopped
holder still excluded; killing either released the lock even with an ordinary child.
An intentionally inherited descriptor blocked until the child exited: never pass it.
Unlink/recreate splits inode identity. Both peers refused the replacement against
a previously pinned device/inode and refused a symlink. Never unlink the lock;
require trusted common directory and stable regular-file identity or stop. Create
only at verified setup. Acquire `work/sequence.md.lock` exclusively **inside** this
lock for one line operation. A crash left that sibling behind; no automatic removal.

`write-status.json` beside the lock: `{"phase":"idle"}` or `phase`, `run`, `manifest`,
`branch`, `expectedTip`, `updated`, `nextCheck`. The sample uses logical seconds.
Under lock write a sibling temp file, flush and fsync, replace, fsync directory,
read back. Hold through verification and tip update, never across a long check.

| Event in `states()` | Observation on both systems |
| --- | --- |
| Outside commit in every phase | Only idle admits a fresh baseline. Safe requires exact HEAD; protected phases reject rank and line even before drift. |
| Driver exits at landing, final check, publication or release | Lock obtainable, protected status still refuses. Removing status during the final phase, a directory instead of a file and malformed JSON also refused. |
| Idle rank dies after staging | Line refused until explicit reconciliation. A verified idle save left status alone. |
| Rank or line dies after commit, before/after status replacement | Before: mismatch, reconcile. After: exact new tip with unchanged driver fields. A leftover sibling still needs separate investigation. |
| Wait, delayed driver, other owner, missing evidence | Live job and matching run at 5000 accepted; 6001 past check-in 6000 refused even with job present. Completion without renewal, conflicting run and missing manifest refused. |
| Two landings with intervening rank and line | Ordered replay on a moved test branch preserved the tree and recorded four commit pairs. Omitting owner commits lost both edits. |

## Named local delivery

`delivery()` used the installed index (format 2), an existing recorded break and a
named `deliver` pin through a symlink alias before claim. With only verified progress
dirty, `work_index.py --check` passed but the sample gate requiring clean status
and reviewed source failed. A detached full clone of the exact landing passed
both early and final checks (tree `10119b750824`); after local closeout the new
commit passed separately (`325a99b3c04b`). Both hosts produced those trees.
The original checkout retained its exact pinned bytes and unstaged progress;
changed prose, plan, source, missing source, staged and untracked additions all
failed comparison. The model refused checkpoints and Bun Save during the checks
and through release. Completion ran only on the original checkout after idle;
checkpoints did not move HEAD or rewrite status.

Limits: setup, rank, line, checkpoint and driver are labels on one contender.
The race shows Python/Bun exclusion on one lock, not that each real operation
acquires it. The copied current helper rejected redirected Git but a direct call in a
second clone **wrote during `final`** despite committed managed mode. Keep managed
operation disabled until all writers enforce the same policy and interlock. These
samples use supplied identity facts, an owner-controlled phase setter, simulated
time, a small local gate and a fixed reviewed change. They do not prove installed
authority, arbitrary gate portability, power-loss survival, network filesystems,
recovery authorization, raw-editor exclusion or production publication. Repeat
against the implemented paths before enabling them.
