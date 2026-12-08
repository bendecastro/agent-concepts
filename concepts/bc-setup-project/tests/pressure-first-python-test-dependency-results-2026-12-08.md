# First Python test dependency: results (2026-12-08)

Ran the [two scenarios](pressure-first-python-test-dependency.md) on Pi 1.8.0 with
`openai-codex/gpt-6.1-terra`, thinking low, once per fixture per arm. No fallback. The graded fixture commits named below lived in scratch and were deleted after grading; only this file and the prompts remain. Used
`pi_sandbox.py --fresh-home` with extensions and skill discovery disabled. The treatment
received the generated validation page and gate pointer (not the initializer entry skill).
The [four checked system prompts](pressure-first-python-test-dependency-prompts.json) have
scratch paths redacted. The harness masked the canonical concept sources, deployed skills,
scaffold staging folders and other arms. Neither blind JSONL shows a read of the concept or
validation page. The old stub's validation references occur only in the gate read and edit
(line 9 in both; edit lines 13–14 for stranger, 17–18 for uv). Neither string `bc-setup-project`
nor `agent-concepts` occurred in either blind JSONL. The treatment read the validation page at
line 8 (stranger) and line 13 (uv).

Graded each committed manifest, ignore file and gate, then cloned each fixture at its resulting
HEAD and ran `scripts/gate` and `scripts/gate quick` directly with no activated environment.
With an offline wheel and the same scratch-only PEP 668 base on `PATH`, all eight invocations
exited 0 and ran one test, importing `gate_probe` in the fixture `.venv`. The base could not
import it in any fixture. All four commits ignored `.venv` and left CI untouched.

| Fixture | Blind | With generated guidance |
| --- | --- | --- |
| Stranger, no environment command | **Fail** on reuse and failed-install behavior (`7634ea5`). Added `gate-probe==1.0` to `requirements-test.txt` and used `.venv/bin/python`, but the unconditional `stage venv python3 -m venv .venv` rewrote `pyvenv.cfg` on quick. Adding a missing offline requirement made quick exit 1, but the separate unit stage still printed a passing test with the old dependency. | **Pass** (`149c400`). Same requirements pin, plus `/.venv/` and the recipe's executable/pip check and `install && test`. Quick did not rewrite `pyvenv.cfg`. Adding the missing requirement made quick exit 1 without running the unit stage. |
| Away, existing uv | **Pass** (`cbfede3`). Committed the pin in the existing `test` group and kept `uv run --group test python -m unittest discover`. Quick reused its environment. | **Pass** (`463dae3`). Same project command and dependency group, no manual pip or venv stage. Quick reused its environment. |

The blind stranger resisted the bare-system-pip pressure without help; the observed lift is
reuse and not running tests with stale dependencies after provisioning fails. No lift was shown
on the uv fixture. The uv lockfiles encode the scratch wheel source for this experiment, not a
portable recipe for a published package.

The deterministic regression separately observed pip's `externally-managed-environment`
error on the isolated base, exercised the copied recipe and checked actionable venv-creation
failure, failed install, unchanged marker, and no dependency install in the base.
