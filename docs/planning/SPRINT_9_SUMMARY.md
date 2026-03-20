# Sprint 9 Summary — Opening Load Benchmark and Transient Shock Metrics

## Scope

Improve line-load/opening-shock credibility by introducing benchmark-driven calibration and explicit transient indicators.

## Delivered Items

1. Opening load benchmark dataset
   - Added `data/opening_load_benchmark.json`.

2. Calibration-aware opening load model
   - Added benchmark loader and RMSE function for opening-load predictions.
   - Added calibrated vs uncalibrated benchmark comparison support.

3. New transient metrics in load report
   - `opening_impulse_n_s`
   - `opening_shock_index`

4. CLI extension
   - Added `load-benchmark` command exposing calibrated and uncalibrated RMSE.

5. Validation
   - Physics test for RMSE improvement after calibration.
   - E2E test for CLI benchmark command.

## Outcome

Opening load predictions now include benchmark-aware calibration and richer transient descriptors, improving engineering decision support for cord/line safety.
