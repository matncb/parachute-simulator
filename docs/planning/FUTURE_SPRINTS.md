# Future Sprints Roadmap

**Status**: roadmap baseline (Sprint 14-21 delivered)
**Last updated**: March 20, 2026

## Sprint 12 — CFD/FSI Loopback Calibration

- Import CFD/FSI result snapshots to recalibrate L2/L3 reduced models.
- Add consistency checks between surrogate outputs and high-fidelity references.
- Add calibration report with traceable error budget deltas.
- Add native C++ kernel candidate list and benchmark harness for hot paths.

## Sprint 14 — Mission Monte Carlo Campaigns

- Batch simulation runner for mission envelopes.
- Aggregate touchdown and load risk metrics across campaign seeds.
- Export decision-ready risk summary artifacts.

Status: completed in Sprint 14 implementation.

## Sprint 15 — Native Kernel Rollout Expansion (C++)

- Implement C++ kernels for identified hotspots (`opening_load`, campaign propagation loop).
- Add Python/C++ equivalence tests with release-blocking 1% relative error budget.
- Enforce runtime speedup threshold on representative workloads.

Status: completed in Sprint 15 implementation.

## Sprint 16 — High-Fidelity Validation Expansion

- Expand validation corpus with additional wind-tunnel/CFD-derived references.
- Tighten uncertainty budgets for P0 outputs (`Cd`, line reliability).
- Add periodic requalification workflow for scientific libraries.

Status: completed in Sprint 16 implementation.

## Sprint 17 — Physics Hardening (Monotonicity + Drift Audit)

- Add release-blocking monotonic trend checks for critical physical responses.
- Add baseline-driven drift audit for benchmark metrics across versions.
- Add CLI + Docker workflow to update baseline and execute drift checks in approval flow.

Status: completed in Sprint 17 implementation.

## Sprint 18 — Branch Coverage + CLI Performance Budgets

- Enforce branch-coverage gate for critical modules.
- Add explicit runtime budgets for core CLI command paths.
- Add Docker workflow to run both gates as release checks.

Status: completed in Sprint 18 implementation.

## Sprint 19 — Memory + Numerical Stability Gates

- Add memory budget checks for representative command paths.
- Add extreme-envelope numerical stability checks (no NaN/inf, bounded outputs).
- Add release-blocking CLI + Docker workflow for memory/stability gates.

Status: completed in Sprint 19 implementation.

## Sprint 20 — Reproducibility and Determinism Hardening

- Add deterministic replay checks for campaign and benchmark flows.
- Add environment fingerprint report (Python, deps, container image) for artifact traceability.
- Enforce deterministic drift tolerance gates in CI.

Status: implemented in Sprint 20; pending Sonar scan execution with SONAR_TOKEN.

## Sprint 21 — Release Candidate Consolidation

- Consolidate all mandatory gates into a single release-candidate pipeline.
- Freeze validation baselines and document go/no-go checklist.
- Produce final technical sign-off package (quality, Sonar, physics, performance, reproducibility).

Status: completed in Sprint 21 implementation.
