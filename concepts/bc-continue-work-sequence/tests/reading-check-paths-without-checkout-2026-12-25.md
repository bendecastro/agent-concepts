# Reading check: the checkpoint helper runs from the installed skill — 2026-12-25

Changed since 0.20.0: one command. `python3 "$AGENT_CONCEPTS/…/checkpoint.py" "$PWD"` became `python3 "<skill-dir>/checkpoint.py" "$PWD"`. No rule changed.

- **Installed copy, no checkout.** The body was copied into an empty home and the command run with `AGENT_CONCEPTS` unset and `{}` as input. The helper started and gave its own refusal, "Stopped: explicit continuation required", exit 1. Correct.
- **Same inputs and checks.** The text around the command is unchanged. Correct.

Result: pass. This is a reading check and one command run, not a model run.
