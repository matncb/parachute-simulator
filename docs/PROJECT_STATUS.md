# Project Status and Readiness

## Current Delivery Status

- Sprints implemented: 2 to 21.
- Mandatory gates implemented:
  - branch coverage,
  - Sonar integration,
  - CLI runtime budget,
  - memory budget,
  - numerical stability envelope,
  - deterministic replay,
  - release candidate consolidated sign-off.

## Feature Coverage

- Physics core:
  - `Cd` estimation with multi-fidelity selection,
  - opening-load and line reliability outputs,
  - descent trajectory and drift metrics,
  - stability and attitude hooks.
- Campaign simulation:
  - Monte Carlo mission campaigns with aggregated risk metrics.
- Native acceleration:
  - C++ kernels for opening-load and campaign propagation benchmarks.
- Optimization:
  - constrained optimization with Pareto output and genetic search workflow.

## Optimization Implementation Notes

- Current implementation uses a practical GA stack (tournament selection + crossover + mutation)
  with feasibility constraints and Pareto extraction.
- This is suitable for current problem size and deterministic CLI workflows.
- Strong alternatives for larger search spaces or stricter multiobjective convergence include:
  - NSGA-II/NSGA-III,
  - CMA-ES with constrained repair,
  - Bayesian optimization over calibrated surrogates.
- These alternatives are improvement paths, not blockers for current release functionality.
- Validation stack:
  - high-fidelity checks, monotonic checks, baseline drift audit, library requalification.

## Operational Readiness

### Ready now

- Local installation and execution via Python CLI.
- Docker quality workflow (`make docker-quality`).
- Release candidate artifact generation (`make docker-release-freeze-baseline` and `make docker-release-signoff`).

### External dependency

- Sonar final gate requires `SONAR_TOKEN` in environment.
- With token available, full RC flow runs through:
  - `SONAR_TOKEN=<token> make docker-release-candidate-auto`
  - or `SONAR_TOKEN=<token> ./scripts/run_release_candidate.sh`

## Artifacts produced for release decision

- `data/release_candidate_validation_baseline.json`
- `data/release_candidate_signoff.json`

## What to review to understand the project quickly

1. Root `README.md` for install/use.
2. `docs/planning/SPRINT_21_SUMMARY.md` for final consolidation.
3. `docs/planning/RELEASE_CANDIDATE_CHECKLIST.md` for go/no-go.
4. `src/simulator/cli.py` for operational command surface.
