# V&V Traceability Matrix Template

Use this table for each active model.

| Model ID | Module Path | Equation Set | Assumptions | Validity Domain | Verification Tests | Validation Reference | Confidence Class | Known Failure Modes |
|---|---|---|---|---|---|---|---|---|
| CD-L0-001 | src/simulator/physics.py::estimate_cd | L0 empirical Knacke-style corrections | Quasi-steady drag, prescribed area convention | 5e4 <= Re <= 2e6 | tests/physics/test_cd_sanity.py | Knacke tables (to be linked per case) | A/B | Out-of-domain Reynolds, non-canonical geometry |
| LOAD-L0-001 | src/simulator/physics.py::simulate_opening_load | Reduced opening factor model | Lumped line distribution | Deployment profile bounds | tests/integration/test_pipeline.py | Knacke opening-shock checkpoints (to be linked) | A/B | High transient mismatch in complex inflation |
