# Scenario Reference (What you must specify, and where)

## Where do I specify inputs?

You specify simulation inputs in a YAML file under `scenarios/`.

Default example:

- `scenarios/baseline.yaml`

Typical workflow:

1. copy baseline,
2. edit only the fields you need,
3. pass `--scenario <your-file>.yaml` to CLI commands.

---

## Minimal required blocks

A valid scenario must include:

- `rocket`
- `parachute`
- `environment`
- `deployment`

Optional blocks (auto-defaulted if omitted):

- `line_material`
- `optimization`

---

## Field-by-field guide

## `rocket`

- `dry_mass_kg` (float, > 0)
- `wet_mass_kg` (float, > 0)
- `reference_area_m2` (float, > 0)

## `parachute`

- `canopy_type` (`hemispherical|conical|cruciform|ring_slot|ribbon`)
- `diameter_m` (float, > 0)
- `vent_ratio` (float, 0 to 0.6)
- `porosity` (float, 0 to 0.5)
- `line_count` (int, 3 to 64)

## `environment`

- `altitude_m` (float, >= 0)
- `air_density_kg_m3` (float > 0 or `null` to auto-compute ISA density)
- `wind_speed_m_s` (float, >= 0)
- `wind_gust_std_m_s` (float, >= 0)
- `monte_carlo_samples` (int, 8 to 1024)
- `temperature_k` (float, > 0)

## `deployment`

- `deploy_velocity_m_s` (float, > 0)
- `inflation_time_s` (float, > 0)
- `reefing_ratio` (float, 0 to 0.8)

## `line_material` (optional)

- `material_name` (`nylon|kevlar|dyneema`)
- `line_stiffness_n_per_m` (float, > 0)
- `line_damping_n_s_per_m` (float, > 0)
- `line_allowable_load_n` (float, > 0)
- `load_distribution_skew` (float, 0 to 0.8)
- `deployment_cycles` (int, 1 to 1_000_000)

## `optimization` (optional)

- `seed` (int)
- `population_size` (int, 8 to 512)
- `generations` (int, 1 to 200)

---

## Practical examples

## Example 1: Create a custom scenario

```bash
cp scenarios/baseline.yaml scenarios/my_mission.yaml
```

Edit `scenarios/my_mission.yaml` and then run:

```bash
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/my_mission.yaml
```

## Example 2: Explore optimization knobs

Increase optimization search effort in YAML:

```yaml
optimization:
  seed: 42
  population_size: 48
  generations: 12
```

Then run:

```bash
docker compose run --rm sim-core python -m simulator.cli optimize --scenario scenarios/my_mission.yaml
```

## Example 3: Force specific Cd model

```bash
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/my_mission.yaml --cd-model l2
```

---

## Validation tip

Use built-in CLI help whenever needed:

```bash
python -m simulator.cli help
python -m simulator.cli help run
python -m simulator.cli help campaign
```
