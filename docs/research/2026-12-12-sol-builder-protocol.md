# Sol low versus medium through review: frozen protocol

Compare Sol low and Sol medium on six historical Python maintenance tasks. This is the preparation record, not a result or a routing change.

| Order | Task | Scoped first parent | Historical fix | First effort |
| --- | --- | --- | --- | --- |
| 1 | Select the documented all-skills install command | `b726cd5978ef45447aba6d0b4e9f669878065e68` | `74d3d3b08295802bf8df0c040dec219c3181c81c` | Low |
| 2 | Read and order work item numbers past 999 | `607814d73109b6c167ec1ebf9ed991d804e89e40` | `1b91aff40a43e6ca7ff3394b5f56bb8d96d008f3` | Medium |
| 3 | Reject duplicate numeric work item IDs | `a286b1fe165a5d6bb0a35f334171617695b33a0f` | `3fea9d818b0edddcac8a922f2d9cabd259e68956` | Low |
| 4 | Stop a soak promptly on provider failure | `10a190ed5ab289b5186cafaf016f644719f56ec7` | `355584e4a71417b7b963b77013d7a25b210b0cc7` | Medium |
| 5 | Verify corrected archive evidence at the original closeout | `9ad27ecd26003a09a25be544f61fdd0689c4512d` | `ef655f79162a2086302e023d25f9ba78043fef0a` | Low |
| 6 | Read work index history in one Git log | `cb55c1b45c5e84020ba81c6ce65b38f36f2f7b84` | `f41f290e68c1193cfa976f86908d3ce315b985a6` | Medium |

**Controls.** Run each pair serially with identical brief, standard builder packet, first-parent source and visible tests in separately isolated folders. Hide original Git history, other trials, fixes and held-out tests. Freeze scope, briefs, tests and fixture bytes before either arm runs. Grade against actual historical regressions in a separate disposable copy, leaving builder tests intact. The regressions must fail for the intended reason on the parent and pass with only historical production changes applied before they count as an oracle. All six sets met that check, and their visible checks passed on the parent. No builder or reviewer ran during preparation.

**Grades.** Save and grade each first submission: visible/builder test result, held-out result, and independent review of the diff with effort, run order and the other submission masked. Score first-pass approval only if those checks pass and no actionable finding remains. Allow one correction at the same effort if needed, then repeat applicable checks and blind review. An unresolved finding, failed check, or incomplete submission after the correction opportunity is a failure, not a drop from the sample. Record runner failures separately from candidate failures; do not score a broken oracle as a builder defect. Report first-pass and final results side by side for each pair. Sum measured elapsed work and estimated token cost through the final disposition, including review and any correction or re-review. Record wall time as observed and unknown usage or prices as unknown, not zero.

**Limits.** Six selected cases from one repository, each with a single run per effort, do not establish a general model ranking. The fixtures grade bounded offline behavior rather than full integration, and the quota shell is syntax-checked and reviewed rather than run against a live provider. Alternating order reduces but does not remove timing and load effects. The cases have different difficulty and the public history cannot rule out prior model exposure.
