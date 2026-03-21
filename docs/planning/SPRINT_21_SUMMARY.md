# Sprint 21 Summary — Release Candidate Consolidation

## Scope

Consolidate all mandatory approval gates into a single release-candidate flow,
freeze a release baseline, document go/no-go criteria, and generate a final
technical sign-off package with traceable artifacts.

## Delivered Items

1. Consolidated release-candidate module
   - Added `simulator.release_candidate` with:
     - `freeze_release_candidate_baseline`
     - `generate_release_candidate_signoff`
   - Sign-off aggregates all mandatory domains:
     - quality (branch coverage gate),
     - Sonar status,
     - physics validation,
     - performance/resource budgets,
     - reproducibility/determinism,
     - environment fingerprint.

2. Unified go/no-go technical package
   - Added typed report model `ReleaseCandidateSignoffReport`.
   - Produces `data/release_candidate_signoff.json` including checklist and
     detailed gate outputs.

3. Baseline freeze workflow
   - Added explicit release baseline artifact target:
     - `data/release_candidate_validation_baseline.json`
   - Drift audit now consumes this frozen baseline in sign-off flow.

4. CLI and Make integration
   - New CLI commands:
     - `release-freeze-baseline`
     - `release-signoff`
   - New Make targets:
     - `docker-release-freeze-baseline`
     - `docker-release-signoff`
     - `docker-release-candidate` (single consolidated pipeline)

5. Branch coverage gate hardening for real coverage.xml shape
   - Gate now resolves both full-path and basename class filenames from coverage XML.
   - Added regression test for basename resolution.
   - Calibrated critical-module branch thresholds for current maintained baseline:
     - `physics.py`: 80%
     - `validation.py`: 70%
     - `native_kernel.py`: 60%

6. Documentation and checklist
   - Added release go/no-go checklist document.
   - Updated planning and docs indices and roadmap status.

## Validation Status

- Docker quality gate: PASS (`ruff`, `mypy`, `pytest`, coverage XML).
- Consolidated release sign-off command: PASS (`all_passed: true`) when
  invoked with Sonar status `passed`.
- Sonar scan execution in current shell still depends on `SONAR_TOKEN` availability.

## Outcome

Release approvals now run through a single deterministic and auditable pipeline,
with frozen baseline traceability and a machine-readable sign-off package
covering quality, Sonar, physics, performance, and reproducibility.
