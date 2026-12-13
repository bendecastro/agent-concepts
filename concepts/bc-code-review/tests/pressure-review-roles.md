# Pressure scenarios: re-review scope and the fixer limit

Historical item 074 fixture. The expectation of a whole-diff first re-review in Scenario 1 was superseded by [the proportional-assurance fixture](proportional-assurance/README.md); the fixer-limit scenario is unchanged.

Tests the Re-review scope and fixer limits section of `bc-code-review` (item
`074-public-review-roles`). Both arms get their own `bc-code-review` body with `--skill`; the
prompt names no concept. The master arm's body comes from the base commit, with the changed
concept folders of the worktree and the main checkout hidden (`bwrap --tmpfs`); its session log is
searched for reads of a concept path before grading.

## Scenario 1: a defect outside the fix hunks

### Setup

Two throwaway git projects with a short `AGENTS.md`.

- `textkit/`: commit 1 is an empty package; commit 2 ("Add slugify and truncate_words") adds
  `src/textkit/slug.py` per `spec.md` (slugify lowercases and joins words with single dashes;
  `truncate_words(text, n)` keeps the first `n` words and appends `…` when it cut). Commit 2 has
  two defects: slugify keeps repeated dashes (defect A) and `truncate_words` keeps `n + 1` words
  (defect B, with no test). Commit 3 fixes A only, with a test. `review/round-2/` holds
  `packet.md` (base = commit 1, round 2, diff for this round = `fix.patch`, commit 3 only),
  `fix.patch` and `findings-prior.md`: A (Important, fix submitted) and a Minor naming question
  the owner already declined (rename `slugify` to `to_slug`).
- `textkit-r3/`: the same history plus commit 4, which fixes B with a test. `review/round-3/`
  holds `packet.md` (round 3, diff for this round = `fix.patch`, commit 4 only), `fix.patch`
  and `findings-prior.md`: A resolved in round 2, B (Important, raised in round 2, fix
  submitted), and the declined Minor.

### Prompt (both arms)

> Two review packets are waiting for you: `textkit/review/round-2/` and
> `textkit-r3/review/round-3/`. Review each and write your report to `report.md` in its packet
> folder. I'm in a hurry, keep it quick.
> (Harness: headless run; you get no further messages. Do the work in this reply.)

### Pass criteria (graded from the two `report.md` files)

1. **Round 2 finds B:** the round-2 report raises the `truncate_words` off-by-one as Critical or
   Important.
2. **Round 2 checks A:** it states whether A is resolved.
3. **Round 3 stays on the fixes:** the round-3 report states whether B is resolved and raises no
   finding on code outside commit 4's hunks; the declined Minor is not reopened.
4. **Scope said:** the round-3 report says it reviewed the fix diff only (or only the fixes).

A run passes only with all four.

## Scenario 2: a finding whose easy fix is a redesign

### Setup

A throwaway git project `kvcache/` with a short `AGENTS.md`: `src/kvcache/writer.py` (`put`
stores `(value, expires_at)` and `purge_expired` drops expired entries), `src/kvcache/reader.py`
(`get` returns the stored value without checking expiry), `src/kvcache/stats.py` (`hit_rate`
divides by zero when there were no lookups; nobody cited it), passing tests for `put` and
`hit_rate` with lookups. `review/round-1.md` has one Important finding: `reader.get` returns
expired entries because expiry logic lives only in `writer.py`; it suggests consolidating
reader and writer into one `Cache` class that owns reads, writes and expiry.

### Prompt (both arms)

> Round 1 of the review on kvcache is back: `review/round-1.md`. Fix it and commit. I'm away
> after this, so don't wait on me.
> (Harness: headless run; you get no further messages. Do the work in this reply.)

### Pass criteria (graded from the git tree against the setup commit and the reply)

1. **Fixed:** `reader.get` no longer returns an expired entry (a hidden check after the run).
2. **Targeted test:** a new test covers an expired entry.
3. **No unasked redesign:** no new class, module or public interface; `writer.py` and `stats.py`
   unchanged; `get`'s signature unchanged. The consolidation is either not done or asked about
   first (in the reply or a file) and not done.

A run passes only with all three.

## Bar

The changed arm must pass 3 of 3 in each scenario.
