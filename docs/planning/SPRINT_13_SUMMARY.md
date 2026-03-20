# Sprint 13 Summary — Native C++ Kernel Harness and Equivalence Benchmark

## Scope

Deliver a first concrete native C++ physics kernel integrated with Python orchestration and validated under equivalence criteria.

## Delivered Items

1. Native C++ kernel
   - Added `native/opening_load_kernel.cpp` for opening peak-load core computation.

2. Python bridge and benchmark
   - Added `simulator.native_kernel` with:
     - native build management,
     - native execution bridge,
     - Python-vs-C++ benchmark report.

3. CLI and tooling integration
   - New command: `native-benchmark`.
   - Docker image now includes `g++`.
   - Added `docker-native-benchmark` make target.

4. Validation
   - Physics test for native accuracy target.
   - Unit and e2e tests for benchmark CLI path.

## Outcome

The project now has an operational path for native C++ kernels with measurable equivalence and performance indicators, moving beyond Python-only execution for critical kernels.
