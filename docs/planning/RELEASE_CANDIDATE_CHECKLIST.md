# Release Candidate Go/No-Go Checklist

## Mandatory Commands

1. `make docker-quality`
2. `make docker-sonar-scan`
3. `make docker-release-freeze-baseline`
4. `make docker-release-signoff`

Or single consolidated command:

- `make docker-release-candidate`

## Approval Criteria (all required)

- Quality gate passed (`ruff`, `mypy`, `pytest` + coverage XML generated).
- Sonar quality gate passed.
- Branch coverage gate passed for critical modules using calibrated thresholds.
- Physics suite passed:
  - high-fidelity validation,
  - monotonic trend validation,
  - drift audit against frozen release baseline,
  - numerical stability extreme-envelope validation.
- Performance/resource suite passed:
  - CLI runtime budgets,
  - memory budget gate.
- Reproducibility suite passed:
  - deterministic replay gate,
  - environment fingerprint generated.

## Artifacts Required for Release Record

- `data/release_candidate_validation_baseline.json` (frozen baseline)
- `data/release_candidate_signoff.json` (full technical package)
- Sonar scan record linked to commit SHA

## Decision Rule

- **Go**: `all_passed = true` in release sign-off artifact and Sonar gate passed.
- **No-Go**: any checklist item fails or required artifact is missing.
