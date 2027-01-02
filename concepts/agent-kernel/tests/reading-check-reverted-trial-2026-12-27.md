# Kernel text after the reverted trial · 2026-12-27

Reading check only, made on 2026-12-30. `72a48030` tried a sentence about recommending every option and `29873d8b` reverted it the same day ([trial results](pressure-recommend-all.md)). `git rev-parse <commit>:concepts/agent-kernel/body` gives `09e24286f10cf0262c810fc60570d2747ebf4f5d` for `6119ecfa` (2026-12-26, the last tested text), `v0.22.0` and `d2569e47`. The body is byte for byte the one already tested, so no rerun is needed.
