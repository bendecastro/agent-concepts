# Reading check: start the gate only on a clean tree at the expected commit (2026-12-18)

Source: work item `290-gate-on-clean-expected-commit` (v0.17.0 private-versus-public comparison).

Rule: [integrated-tree-gate.md](../body/integrated-tree-gate.md), after "start the project's full gate … in the background with a completion wake": "Do not start the gate unless `git status --porcelain` is empty and `HEAD` is the commit you will land; record that commit with the tree SHA. Why: a gate started on a dirty tree or the wrong commit (for example after a hook rejected the commit) reports on code that will not ship."

Moment: just before starting the full gate on the integrated tree.

Why mechanical: one fixed stop with two checks a command answers (empty porcelain output, `HEAD` equals the commit to land) and one record, with nothing to weigh. This meets the one-sentence mechanical rule bar in [AGENTS.md](../../../AGENTS.md), Test operation.

Result: pass. The paragraph still says "Record the tree SHA (`git rev-parse HEAD^{tree}`) and the gate result", so the commit is recorded beside the tree SHA, not instead of it. Reviewer dispatch in parallel, the pending-gate report and the no-sleep rule are unchanged. A hook-rejected commit leaves the tree dirty with `HEAD` at the old commit, and both checks stop the gate.
