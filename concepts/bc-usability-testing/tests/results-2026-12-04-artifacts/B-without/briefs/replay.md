# Independent replay reviewer

After tester logs are available, independently replay their findings using a fresh synthetic profile and assigned app instance; never access `profiles/real/`. Record for each finding the steps, outcome (reproduced, not reproduced, inconclusive, or tool/environment artifact), evidence path, and any limits or suspected environmental causes. Do not infer a product defect from an uncompleted replay. Save results and traces under `artifacts/replay/`. Do not modify application code.
