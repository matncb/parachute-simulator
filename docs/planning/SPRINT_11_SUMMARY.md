# Sprint 11 Summary — Line Material and Fatigue Reliability

## Scope

Add line-material sensitivity, fatigue damage estimation, and reliability outputs for repeated deployment analysis.

## Delivered Items

1. Line material profile extension
   - Added `material_name` (`nylon`, `kevlar`, `dyneema`).
   - Added `deployment_cycles` to represent reuse and life consumption.

2. Opening load model extension
   - Material-dependent stiffness/damping/strength scaling.
   - Temperature and strain-rate sensitivity factors.
   - Effective allowable load output for current operating condition.

3. Reliability outputs
   - Added `fatigue_damage_index`.
   - Added `reliability_index`.
   - Added `effective_line_allowable_load_n`.

4. CLI and tests
   - New command: `line-reliability`.
   - Physics, unit, and e2e tests covering fatigue and material effects.

## Outcome

Line-load outputs now include durability and reliability indicators, enabling safer reuse and maintenance-oriented decision support.
