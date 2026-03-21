# Sprint 15 Summary — Native Campaign Kernel Rollout and Release-Blocking Gates

## Scope

Expand native C++ execution beyond opening-load to include campaign propagation,
with release-blocking equivalence and runtime performance gates.

## Delivered Items

1. New C++ campaign kernel
   - Added `native/campaign_propagation_kernel.cpp` for high-volume campaign propagation loop execution.

2. Python/native bridge expansion
   - Extended `simulator.native_kernel` with build and execution paths for campaign kernel.
   - Added `run_native_campaign_benchmark` with deterministic Python/C++ equivalence harness.

3. Release-blocking benchmark gates
   - Accuracy gate: max relative error <= 1%.
   - Speedup gate: native runtime >= 1.20x on representative workload.
   - Added structured benchmark outputs with explicit speedup target and gate flags.

4. CLI and tooling
   - New CLI command: `native-campaign-benchmark`.
   - New Make target: `docker-native-campaign-benchmark`.

5. Test rigor expansion
   - Added tests that block release on campaign benchmark accuracy/speedup failures.
   - Expanded unit and e2e coverage for the new benchmark command.

## Outcome

The project now has native C++ rollout on two hotspot families (`opening_load` and campaign loop),
with explicit, test-enforced equivalence and performance requirements to reduce future regression risk.