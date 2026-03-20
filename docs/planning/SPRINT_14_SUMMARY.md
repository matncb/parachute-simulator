# Sprint 14 Summary — Mission Monte Carlo Campaigns and Risk Aggregation

## Scope

Deliver a mission-envelope campaign runner that executes multiple seeded scenarios,
aggregates operational risk metrics, and exports decision-ready artifacts.

## Delivered Items

1. Mission campaign engine
   - Added `simulator.campaign` with seeded mission runs over perturbations in wind, gust, and deployment velocity.
   - Added typed report contracts for campaign samples and aggregated risk summary.

2. Risk aggregation
   - Added campaign-level metrics: `P50/P95` peak load, `P95` drift, `P95` touchdown velocity.
   - Added probabilities for overload risk and hard-touchdown risk.

3. CLI and artifact export
   - New command: `campaign`.
   - Optional `--output` JSON artifact export for downstream decision workflows.

4. Test rigor expansion
   - Unit, integration, physics, and e2e tests for campaign behavior and invariants.
   - Added monotonic risk regression check for weaker line allowable load.

## Outcome

The simulator now supports mission-level Monte Carlo campaign evaluation with reproducible seeds,
aggregated risk indicators, and exportable summaries suitable for operational trade studies.