# Sprint 6 Summary — L2 Cd Calibration and CFD/FSI Interface

## Delivered Scope

- Added L2 drag-coefficient calibration path with Reynolds-aware correction layer.
- Extended benchmark metrics to report RMSE for L0, L1, and L2 models.
- Added export pipeline for CFD/FSI coupling package (mesh + dynamic metadata).
- Extended CLI with dedicated `cfd-fsi-export` command.

## Key Technical Changes

1. L2 Cd model extension
   - `CdModelPreference` now supports `l2`.
   - `CdReport.model_level` now includes `L2`.
   - L2 correction uses weighted local Reynolds calibration per canopy type.

2. CFD/FSI coupling interface
   - New module `simulator.coupling` exports an exchange JSON with:
     - rocket/parachute/environment/deployment/line material blocks,
     - reference aerodynamic model (`Cd`, Reynolds, uncertainty),
     - mesh path and quality metadata.

3. CLI expansion
   - New command: `cfd-fsi-export`.
   - Existing command `cd-benchmark` now includes `rmse_l2`.

## Validation Additions

- Physics test to verify L2 RMSE is not worse than L1.
- E2E test for `cfd-fsi-export` command.
- Unit CLI test for `cfd-fsi-export` argument flow.
- E2E benchmark test updated for L2 RMSE output.

## Expected Impact

- Improves Cd predictive fidelity in benchmark operating bands.
- Enables structured handoff to future high-fidelity CFD/FSI workflows.
- Maintains existing CLI and pipeline compatibility while adding L2/coupling capabilities.