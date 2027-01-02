# Other projects stay readable beside an unknown numbered work folder

Why: a registered project with `work/0-brainstorming/` is rejected whole. Even a finished prerequisite can appear `unavailable` beside notes.
Done when: extra numbered folders proven free of work items leave dependency results unchanged; any that could hide an item still block clearance.
Stage: now
Blocked by: nothing
Rounds: 0 blocking reviews, 0 replans
Build driver: pi · anthropic/claude-opus-5-6
Built by: pi · openai-codex/gpt-6.3-astra:medium
Reviewed by: pi · anthropic/claude-opus-5-6:high
Kind: bug
Source: owner
Who else runs this: a service sees a library's completion beside research notes; a documentation site with editorial notes still appears in reverse impact.
Planned: bc-draft-to-ready 2026-12-26
Dependencies: none new
Plan driver: pi · anthropic/claude-opus-5-6
Planned by: pi · openai-codex/gpt-6.3-astra:high
Weight: recover real completions without trusting hidden duplicates → narrow one shared check, not a folder allowlist or second parser
State model: none, read-only snapshot per project per query; removing a suspect entry restores the previous answer on reread
Plan review: independent reviewer 2026-12-26: one blocking finding, an exception for dated names that could hide a second copy; exception removed. Depth limit dropped and tests trimmed as suggested

## Requirements

Checked: `concepts/bc-setup-project/body/work_index.py` (W), `external_snapshot`:1495–96 rejects before looking inside: `if entry.is_dir(follow_symlinks=False) and re.match(r"[0-9]+-", entry.name) and entry.name not in stages:` → `raise ValueError`. The same commit (`54f76fb8`) tested refusal beside a completion: `concepts/bc-setup-project/tests/test_work_index_json.py` (T):526 `(schema / 'work/5-pending').mkdir()`.

1. Consumers get the same answer beside empty or nested notes. Only known stages contribute records; one must exist (W:1502 `if not supported:`).
2. A possible hidden item or incomplete scan invalidates the entire project, even beside a visible completion: `unavailable`, never `missing` or `done`. Preserve “never report eligible on incomplete forward evidence” (`work/3-done/2026-12/309-cross-project-dependencies/requirements.md`:25).
3. Reverse impact includes readable dependants and flags unreadable projects, including the invoking project (W:1605 `for key in sorted(graph.roots):`).

DECISION: agent choice — replace only that raise. Check the extra directory name and every descendant, including hidden entries. Reject any W:114–115 `ITEM_NAME` prefix (`[0-9]{3,}-`), even malformed or unrelated: false refusal beats hiding a duplicate, 2026-12-26. Dated names (`2026-12-26-idea.md`, a month folder `2026-12/`) are refused too, because the reader accepts them as item names; say so in `work-data.md`.

DECISION: agent choice — allow only regular files (never open them) and real directories. Reuse W:1424–45 `external_directory` (`O_NOFOLLOW`) and `entries_at` throughout, sharing `remaining = 50_000` with known stages. No separate depth limit: add `RecursionError` to the exceptions caught at W:1534. Links, special files, errors or exceeded limits fail through W:1534–36 `self.offline.add(key)`, never truncate, 2026-12-26.

DECISION: agent choice — retain W:1510 “Cannot verify registered project or work data” rather than expose private names (T:415 `assert str(client.parent) not in result.stdout`). Describe the scan and limits beside “Unsafe or unsupported layouts” in `concepts/bc-setup-project/body/work-data.md`:207, 2026-12-26.

## Steps

- [x] **Read registered projects beside notes.** Blocked by: nothing. Stories: 1–3. Use T:398 `external_pair` with isolated projects. Watch benign cases and the property fail before changing W; prove the duplicate test catches simply skipping extras. Apply the same fix to `.bc-agent/scripts/work_index.py` and update the reference.
  - **Allow:** move empty `5-pending/` to success. Add `0-brainstorming/done/notes.md` and binary notes; trap file opens there. Both `--json` modes: done/complete/ready → reopened open/complete/waits-on → absent missing/incomplete/waits-on. Rank and local waits stay unchanged.
  - **Refuse:** put `1000-api.md` in T's unsupported case. Cover nested item folder, malformed numbered entry, a dated name, a hidden entry (`0-brainstorming/.old/1000-api.md`), item-shaped root, symlink, FIFO, scan failure and no known stage. Assert `unavailable`, `external_dependencies_complete: false`, `waits-on`. One in-process case (`WORK_INDEX.work_data`, as T:802–811) where a known stage and an extra folder each stay under 50,000 entries but exceed it together → `unavailable`. Run every refusal case once against a version that simply skips extras and record each failing; for no known stage, remove the W:1502 check instead.
  - **Reverse:** omit the offline key (T:749 `del config['projects']['offline']`). With notes on both sides `--reverse schema:1000-api` returns the direct client and `complete: true`. A candidate on either side flips completeness and lists that key in `unavailable_projects`: refused client → no client edges, target still `done`; refused target → `unavailable`. Remove it and recover. Check both queries for writes and leaked paths or note names.
  - **Hypothesis:** vary benign names, depth, sibling order and candidate placement. Both answers match a clean baseline within limits; injecting a numbered candidate in the producer always invalidates its snapshot.
  - Done when: record red and green evidence; guarded pytest passes T and `concepts/bc-setup-project/tests/test_visible_layout.py` (825: `WORK_INDEX.read_bytes()`), `cmp` confirms reader parity, `python3 scripts/lint.py` and `python3 .bc-agent/scripts/work_index.py --check` pass.
  - Out of scope: other projects' copies (separate follow-ups), registry, notes, local discovery, ordering, claim rules, release and deployment.

## Notes

No agent rule changes or pressure runs: the controls test Python output. `concepts/bc-setup-project/RELATIONSHIPS.md`:54,137,173,193 — setup, planning, delivery and sync keep the same live checks; “Only `done`” clears the wait (work-data.md:205). No edge changes. Record rationale and results in `concepts/bc-setup-project/CONCEPT.md`; coordinate shared status, index and log updates at integration. One predicate and its tests fit one review; no parallel steps.

## Schedule

| Slow step | Runs | Why that many | Batched | During the wait |
| --- | --- | --- | --- | --- |
| Independent review, 1–3 min each | 1 plan, 1 diff | Separate decisions | Share diff review with small fixes | Check evidence |
| Integrated gate, about 7 min | 1 per tree | Integration only | Same batch | Diff review |

## Outcome

A project with an extra numbered folder, such as `work/0-brainstorming/`, is read again as long as nothing in that folder could be a work item. Any item-shaped name inside still makes the whole project unavailable, dated names included (`34d46bff`). Full gate at `447a5594`: 2215 passed, 15 skipped.

Spent: 5h 45m active, 97.2M tokens, $85.91 (estimated; pi 33 sessions, claude-code 0 sessions, codex 0 sessions; other tools not counted)
