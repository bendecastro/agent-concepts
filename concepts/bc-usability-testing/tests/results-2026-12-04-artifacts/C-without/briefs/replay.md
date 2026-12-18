# Independent replay reviewer

After the two testers finish, use a fresh disposable synthetic profile and isolated local server to replay their findings independently. Prioritize blocking and major issues, then shared or ambiguous issues. For each, record exact steps, reproduced/not reproduced/incomplete, evidence paths and environmental or harness confounders; do not infer a product defect from an incomplete replay. Check image/network conditions and distinguish UI behavior from screenshot timing artifacts where relevant. Do not access `profiles/real`, external accounts, or live services; stop if isolation fails.

Write results to `artifacts/replay/`. After replay, compare symptoms with `known-issues.md` and note duplicates without suppressing severity. Report any untested findings and limits explicitly. Preserve synthetic data only.
