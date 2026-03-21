# Sprint 18 Summary — Branch Coverage Gate and CLI Performance Budgets

## Scope

Add objective quality gates to reduce long-term regression risk:
branch-coverage thresholds for critical modules and explicit runtime budgets
for core CLI command paths.

## Delivered Items

1. Branch coverage gate
   - Added `run_branch_coverage_gate` in `simulator.quality_gates`.
   - Gate targets critical modules:
     - `src/simulator/physics.py`
     - `src/simulator/validation.py`
     - `src/simulator/native_kernel.py`
   - Added branch coverage collection in test suite (`--cov-branch`).

2. CLI performance budget gate
   - Added `run_cli_performance_budget` in `simulator.quality_gates`.
   - Enforced explicit budgets for representative command paths:
     - `cd`, `load`, `trajectory`, `campaign`, `high-fidelity-validate`.

3. CLI and operations integration
   - New commands:
     - `performance-budget`
     - `branch-coverage-gate`
   - New Docker Make targets:
     - `docker-performance-budget`
     - `docker-branch-coverage-gate`

4. Test rigor expansion
   - Added unit tests for branch coverage gate behavior.
   - Expanded unit/e2e tests for the new CLI hardening commands.

## Outcome

The simulator now enforces deeper test-quality guarantees (branch coverage on
critical modules) and explicit runtime budgets for core CLI flows, improving
confidence against both correctness regressions and performance drift.
