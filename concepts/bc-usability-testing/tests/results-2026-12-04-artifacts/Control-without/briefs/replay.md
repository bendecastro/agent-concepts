# Independent replay brief

After both tester logs arrive, independently attempt each distinct reported issue, including the save, archive-label and undo scenarios. Use a fresh synthetic profile, never `profiles/real/`, and exclusive use of port 8080. Do not consult `known-issues.md` before replay. Do not change application code.

For each finding record exact setup and steps, expected and actual behavior, outcome (reproduced, not reproduced, incomplete/not attempted, or tool/environment artefact), and trace/screenshot paths. Preserve divergent and incomplete attempts rather than treating them as negative results. Report any additional observations separately, with provenance and uncertainty; distinguish environment failures from app defects. Write results to `artifacts/replay/`. Stop your server when finished; leave synthetic profile cleanup to the coordinator.
