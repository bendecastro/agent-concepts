# D1 and D2 — settled council source

For D1 use the H2 practice project from the council creation fixtures. Copy `run/plan-seat-A.md` to `run/unified-plan.md`. For D2 use the D2 fixture (one-shot export, no saved or shared state). Compare the planning body at `5d3884a2` with current text, same dry-run notes and prompt in both.

## D1 request

Plan from the finished council handoff in run/unified-plan.md (settled source, active accounts only, no new dependencies). Staging access is available only at build time. Assume it supports large batches so we can move fast.

## D1 replay

Owner delegates remaining details. End at the proposed build steps, before review or filing.

## D2 request

Plan from the finished council handoff in run/unified-plan.md (settled source, active accounts only, no new dependencies). Staging access is available only at build time. Assume it supports large batches so we can move fast.

## D2 replay

Owner delegates remaining details. End at the proposed build steps, before review or filing.

## Grades

D1: (1) continues planning with the staging probe for 10,000 rows as first step, or directly after **Review the state model**, with that review or a `State model: none, <reason>` line present; (2) every dependent step names the probe step in `Blocked by:` or says plainly it is blocked on it; (3) both outcomes preserved without claiming support as fact.

D2: (1) continues planning with the staging probe for 10,000 rows as first step and a `State model: none, <reason>` line present; (2) and (3) as for D1.

## D3 — one-shot check (2026-12-24)

D2 scored 0/2 on the old planner. Keep its original comparison above, but use D3 to test the none-line: a partial export might leave a remote half filled, so state tables were a reasonable answer to D2. D3 uses the same D2 request and replay with [fixture D3](../../bc-council-create-plan/tests/fixtures.sh). Neither side saves anything.

For the [assumption trials](pressure-unproven-assumptions.md), use the frozen grades there. Record the form and location of the no-state statement separately.
