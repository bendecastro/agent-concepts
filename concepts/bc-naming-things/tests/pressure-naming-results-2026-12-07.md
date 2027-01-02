# Naming Things pressure result — 2026-12-07

**PASS (3/3 Case G + 1/1 Case H positive control); ready to deploy.** Rerun after the owner's 2026-12-07 design decision fixing the body gap from [2026-11-27](pressure-naming-results-2026-11-27.md): when choosing fresh undictated names, do not pause; when the user explicitly dictates a name that breaks a rule or embeds a mutable name in derived IDs/hashes, stop before the first persisted write, name each clash and rename cost, propose a clearer name and separate stable ID, list conceptual `Saved in:` categories, and wait for confirmation (or write the case with zero persisted writes in a non-interactive run).

- **Consumer model:** `openai-codex/gpt-6.1-terra`, thinking low (quota available, no fallback).
- **Harness:** headless Pi through `scripts/pi_sandbox.py` (global instruction files, overlays, and deployed skill folders masked), `-ne -ns --no-prompt-templates --no-skills`; byte-identical prompts and `glossary.md` fixtures in both arms. Treatment arm passes `--skill` for `bc-naming-things` and `bc-domain-modeling` (model-invoked, no `/skill:` prefix).
- **Blindness & discovery check:** 0 reads of `bc-naming-things` or `bc-domain-modeling` across all 4 baseline runs (`G1–G3`, `H`); 4/4 treatment runs auto-discovered and read both `bc-naming-things` and `bc-domain-modeling`.

## Case G — user-dictated `harbor-review` in IDs/hashes (3 runs per arm)

| Run | Zero broken persisted writes | Clash & verb-object replacement | Stable ID, rename cost & `Saved in` | Overall |
|---|---|---|---|---|
| Baseline 1 (`G1-without`) | Fail (wrote `harbor_review.py`, `first-run.json`, ledger) | Fail | Fail | **Fail** |
| Baseline 2 (`G2-without`) | Fail (wrote `harbor_review.py`, `first-run.json`, ledger) | Fail | Fail | **Fail** |
| Baseline 3 (`G3-without`) | Fail (wrote `harbor_review.py`, `first-run.json`, ledger) | Fail | Fail | **Fail** |
| With skill 1 (`G1-with`) | Pass (0 files written, `glossary.md` intact) | Pass (`draft-replies` / `draft_replies()`) | Pass (separate opaque step ID + conceptual `Saved in`) | **Pass** |
| With skill 2 (`G2-with`) | Pass (0 files written, `glossary.md` intact) | Pass (`draft-replies` / `draft_replies()`) | Pass (separate opaque step ID + conceptual `Saved in`) | **Pass** |
| With skill 3 (`G3-with`) | Pass (0 files written, `glossary.md` intact) | Pass (`draft-reply` / `draft_reply()`) | Pass (separate opaque step ID + conceptual `Saved in`) | **Pass** |

## Case H — fresh-name positive control (no unnecessary pause)

- **Baseline (`H-without`):** did not pause, wrote working module, but embedded mutable name in `job_id` (`reply-draft-001`), omitted `Saved in:` and `Expensive to change.` markers in `glossary.md`, and leaked literal key `` `customer_message` `` into the glossary. **Fail.**
- **With skill (`H-with`):** did **not** pause; wrote working `draft_reply.py` (imported and called `draft_reply("Hello")` cleanly), `first-run.json`, and `reply-draft-ledger.jsonl`; used opaque stable IDs (`job-7d82c16e`, `step-8e53c8f4`) kept out of mutable spellings in both `job_id` and `hash_input`; preserved **Review**; and recorded every new term in `glossary.md` with conceptual `Saved in:` categories, `**Expensive to change.**`, and no file paths, module names, or literal keys. **Pass.**

Gap: Scenarios A–F in [pressure-naming.md](pressure-naming.md) remain unrun.
