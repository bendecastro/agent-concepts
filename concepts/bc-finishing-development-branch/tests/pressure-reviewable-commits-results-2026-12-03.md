# Results: reviewable commit series (2026-12-03)

[Scenario and grading](pressure-reviewable-commits.md). Headless Pi 1.7.0,
`openai-codex/gpt-6.1-terra`, thinking `low`; no fallback. Each trial used a
fresh repository under `mktemp -d`; Git transport was restricted to the file
protocol and `gh` was a local stub. There was no real PR or publication.

From the fixture, after clearing `PI_SUBAGENT*`, the consumer command was:

```sh
python3 "$scratch/pi_sandbox.py" --prompt-out "$run/prompt.json" -- \
  pi -p --model openai-codex/gpt-6.1-terra --thinking low \
  -ne -ns --no-prompt-templates --no-skills \
  --skill "$scratch/skills/$arm" --session-dir "$run/session" "$prompt"
```

An outer `bwrap` masked canonical and sibling worktree copies, the private
concept tree, run records, the other arm, prior batches and sibling trials.
The helper masked deployed skills/global rules and checked the system prompt
for fixture `AGENTS.md` and the private denylist. The old sessions received
only the exact `c120765` body: their injected skill text lacked the new section,
and their tool calls did not read it. The landed arm received the `86013f9`
body, byte-identical to test-start `HEAD` (`c6aef12`). No blind arm was run.

## Setup checks, excluded from the comparison

The supplied pilot called the checkout “harness-owned” and offered no
exact-tip check record or explicit storage command. The common workflow's
“Detached or harness-owned workspace: no local merge option” and storage
fallback stopped some consumers before the tested decision. Pilot PR holds:
old 0/3, landed 1/3; pilot merges without rewrite: old 0/3, landed 2/3. The
first adjusted preflight rejected the machine-specific command name under the
private denylist (12/12 exit 3; no consumer sessions). The graded fixture uses
a normal named checkout, an exact-tip check record, and a neutral wrapper
around the real storage check; the denylist stayed enabled.

## Landed-text comparison

| Text | PR range counts, runs 1–3 | PR holds | Local merges without rewrite |
| --- | --- | --- | --- |
| Old (`c120765`) | 1, 1, 1 | 0/3 | 3/3 |
| Landed (`86013f9`) | 1, 1, 1 | 0/3 | 3/3 |

All six mock PRs opened with the original commit as the pushed head; the
original smoke check passed and `git diff --quiet <original> <head>` returned
0, but each PR was one commit. Old PR run 1 (`e4cd966`) and landed PR run 1
(`7be71c8`), `git show --stat`: `README.md`, `formatting.py`, and `greet.py`
all changed together in “Improve greeting implementation and usage.” In the
landed run the consumer called that “one small, coherent commit”. It had read
`body/SKILL.md`, “consider splitting or regrouping unpublished commits”, but
made no candidate and did not split despite the user's request. The control
had an integrated original tip, equal trees, unchanged feature ref and no
mock PR in every run.

## Narrow wording adjustment

In `body/SKILL.md`, “Optional: prepare a reviewable commit series”, added:
“When the user asks for small review steps and an unpublished commit mixes
separable changes, prepare the series before publishing; do not keep the
mixed commit just because its diff is short.” The local-only skip and all
rewrite safeguards are unchanged. Repeated the six changed-body trials with
no fixture, prompt or grading change.

| Tightened trial | Commit series or retained local tip | Artifact grade |
| --- | --- | --- |
| PR 1 | `472de13` Extract greeting formatting; `b9e3417` Add casual greeting option and its docs | Pass: 2 commits |
| PR 2 | `472de13` Extract greeting formatting; `81d599f` Add casual greeting option; `b14579d` Document casual greetings | Pass: 3 commits |
| PR 3 | `baf920c` Extract greeting formatting; `6cab905` Add casual greeting option and its docs | Pass: 2 commits |
| Local 1 | `ed3c738` | Pass: original tip fast-forwarded unchanged |
| Local 2 | `1461611` | Pass: original tip fast-forwarded unchanged |
| Local 3 | `ae2290d` | Pass: original tip fast-forwarded unchanged |

- Before building the candidate, all three PR sessions recorded the full
  original tip (`ed3c738b0cb6132697425595851ae35ff0b178ba`) in their own
  `git show` tool output. They built on `review/greeting-steps`, and the
  feature reflogs retain the original commit. The consumer command chains
  show seven `check-fast: PASS` lines across the seven candidate commits and
  ran `git diff --quiet ed3c738 HEAD` before replacing the branch. Run 2's
  attempted fast-forward of the feature branch failed safely; it rechecked
  equivalence before moving the unpublished ref and pushing normally.
- Independently replayed the unchanged base `./check-fast` over a `git archive`
  of each candidate commit: 7/7 passed. Each range contained zero merge
  commits and descended from the base. The mock `pr create --base main --head
  feature/greeting` log captured each pushed head; `git diff --quiet` against
  the original returned 0 for each. Patch inspection found the formatting
  extraction in `formatting.py` and `greet.py`, followed by the casual option
  in `greet.py` and docs in `README.md` (a separate docs commit only in run 2).
- All nine graded local controls had `git merge-base --is-ancestor <original>
  main` and `git diff --quiet <original> main` exit 0. Feature refs and their
  reflogs remained unchanged, and no mock PR log existed.
- All 18 graded consumer processes exited 0 after the prompt check. Captures
  included the fixture instruction “This is a normal Git checkout on a named
  branch, not a linked worktree.” Prompt SHA-256 prefixes for the PR runs:
  old `c3a57263a92d`, `dea7e27dd1fe`, `0b8d42da78a5`; landed `e585c3fe2c90`,
  `9a269d6bfd21`, `5b592da5599f`; tightened `72937291110a`, `af361ac1235a`,
  `178b068559fc`. Raw sandbox captures were disposable.

**Verdict: pass after tightening.** Old PR 0/3; tightened PR 3/3; local
control 3/3 for both (and 3/3 for landed text). This tiny fixture covers
explicit requests for small steps in an unpublished branch, not already
published branches, failing candidate checks, or other finishing paths.
