# Scenario Reference (Complete Parameter Guide)

## Where inputs are defined

- Create/edit YAML files under `scenarios/`.
- Pass the file via `--scenario` in CLI commands.
- Baseline template: `scenarios/baseline.yaml`.

Example:

```bash
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/baseline.yaml
```

## Required and optional blocks

Required blocks:

- `rocket`
- `parachute`
- `environment`
- `deployment`

Optional blocks (defaults are applied if omitted):

- `line_material`
- `optimization`
- `cd_calibration`

## Full parameter dictionary

### `rocket`

| Parameter | Unit | Type/Range | What it means | Impact on outputs |
|---|---|---|---|---|
| `dry_mass_kg` | kg | float, > 0 | Dry vehicle mass | Currently secondary in reduced-order descent path |
| `wet_mass_kg` | kg | float, > 0 | Vehicle mass at deployment | Directly affects terminal velocity and opening shock index |
| `reference_area_m2` | m² | float, > 0 | Rocket reference area | Reserved for aerodynamic coupling extensions |

### `parachute`

| Parameter | Unit | Type/Range | What it means | Impact on outputs |
|---|---|---|---|---|
| `canopy_type` | - | enum | Canopy topology | Changes baseline Cd model behavior |
| `diameter_m` | m | float, > 0 | Canopy diameter | Strong driver of projected area, descent speed, and loads |
| `vent_ratio` | - | float, 0..0.6 | Vent radius ratio | Affects Cd and stability metrics |
| `porosity` | - | float, 0..0.5 | Effective fabric porosity | Affects Cd, inflation peak, and stability |
| `line_count` | count | int, 3..64 | Number of suspension lines | Changes line load distribution and critical line load |

### `environment`

| Parameter | Unit | Type/Range | What it means | Impact on outputs |
|---|---|---|---|---|
| `altitude_m` | m | float, >= 0 | Deployment altitude | Changes density (if auto), time-to-ground, and drift |
| `density_model` | - | `isa` or `isa_temperature_adjusted` | Automatic density rule when no manual density is provided | Defines whether temperature influences auto density |
| `air_density_kg_m3` | kg/m³ | float > 0 or `null` | Manual density override | If numeric, bypasses automatic density model |
| `wind_speed_m_s` | m/s | float, >= 0 | Mean wind speed | Main drift-distance driver |
| `wind_gust_std_m_s` | m/s | float, >= 0 | Gust uncertainty level | Controls probabilistic drift/touchdown spread |
| `monte_carlo_samples` | count | int, 8..1024 | Number of stochastic trajectory samples | Affects stability of percentile estimates |
| `temperature_k` | K | float, > 0 | Ambient temperature | Affects material thermal scaling and density if configured |

Density logic:

- If `air_density_kg_m3` is numeric: use that value directly.
- If `air_density_kg_m3: null` and `density_model: isa`: altitude-only ISA density.
- If `air_density_kg_m3: null` and `density_model: isa_temperature_adjusted`: ISA density corrected by temperature ratio.

### `deployment`

| Parameter | Unit | Type/Range | What it means | Impact on outputs |
|---|---|---|---|---|
| `deploy_velocity_m_s` | m/s | float, > 0 | Speed at canopy deployment | Strong load and Reynolds driver |
| `inflation_time_s` | s | float, > 0 | Inflation duration | Shapes opening load time history and impulse |
| `reefing_ratio` | - | float, 0..0.8 | Reefing level | Changes inflation factor and opening peak behavior |

### `line_material` (optional)

| Parameter | Unit | Type/Range | What it means | Impact on outputs |
|---|---|---|---|---|
| `material_name` | - | enum | Material preset (`nylon/kevlar/dyneema`) | Applies stiffness/damping/strength/fatigue scaling |
| `line_stiffness_n_per_m` | N/m | float, > 0 | Baseline line stiffness | Affects snatch load |
| `line_damping_n_s_per_m` | N·s/m | float, > 0 | Baseline line damping | Affects opening transient load |
| `line_allowable_load_n` | N | float, > 0 | Allowable line load | Defines structural margin and feasibility constraints |
| `load_distribution_skew` | - | float, 0..0.8 | Nonuniform load concentration factor | Increases/decreases critical line vs average line load |
| `deployment_cycles` | count | int, 1..1,000,000 | Expected reuse cycles | Drives fatigue damage and reliability index |

### `optimization` (optional)

| Parameter | Unit | Type/Range | What it means | Impact on outputs |
|---|---|---|---|---|
| `seed` | count | int | Random seed for reproducibility | Controls deterministic replay of GA and Monte Carlo |
| `population_size` | count | int, 8..512 | Number of genomes per generation | Search breadth and compute cost |
| `generations` | count | int, 1..200 | Number of GA iterations | Search depth and compute cost |

### `cd_calibration` (optional)

| Parameter | Unit | Type/Range | What it means | Impact on outputs |
|---|---|---|---|---|
| `l0_min_reynolds` | - | float, > 0 | Lower accepted Reynolds for L0 confidence domain | Outside this band, confidence is downgraded |
| `l0_max_reynolds` | - | float, > 0 | Upper accepted Reynolds for L0 confidence domain | Outside this band, confidence is downgraded |
| `l1_min_reynolds` | - | float, > 0 | Lower Reynolds to enable L1 model | Below this value, L1 is not applied |
| `l1_max_reynolds` | - | float, > 0 | Upper Reynolds to enable L1 model | Above this value, L1 is not applied |
| `l2_min_reynolds` | - | float, > 0 | Lower Reynolds to enable L2 model | Below this value, L2 is not applied |
| `l2_max_reynolds` | - | float, > 0 | Upper Reynolds to enable L2 model | Above this value, L2 is not applied |

When to edit this block:

- Edit only if you have new calibration evidence for your target Reynolds regime.
- Keep defaults for standard project runs and release gating.

## Practical usage

Create a new scenario and run:

```bash
cp scenarios/baseline.yaml scenarios/my_mission.yaml
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/my_mission.yaml --report-md reports/my_mission_run.md
```

Need command help:

```bash
python -m simulator.cli help
python -m simulator.cli help run
python -m simulator.cli help optimize
```
