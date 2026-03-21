# Parachute Recovery Simulator

Docker-first parachute recovery simulator for trajectory, opening loads, risk campaign, and optimization.

## 2-minute start (Docker)

Prerequisites:

- Docker + Docker Compose
- GNU Make

Install and first run:

```bash
docker compose build
docker compose run --rm sim-core python -m simulator.cli learn
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/baseline.yaml
```

Generate a detailed Markdown report:

```bash
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/baseline.yaml --report-md reports/run_report.md
```

Use JSON for CI/scripts:

```bash
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/baseline.yaml --format json
```

## What this simulator does (and does not do)

### What Cd calculation is here

- The project uses a **reduced-order empirical multi-fidelity model** for Cd (`L0/L1/L2`).
- It is **not** a full CFD solve inside `run`/`cd` commands.
- L0 uses canopy type + vent ratio + porosity baseline formulas.
- L1 applies canopy-class calibration bias from benchmark cases.
- L2 applies Reynolds-sensitive correction over L1 inside tighter Reynolds bands.

### Is this a full-physics simulation?

- **No**, not in the CFD/FSI sense for `run` and `cd`.
- It is a calibrated reduced-order simulator with uncertainty/confidence reporting.
- For geometry + solver coupling workflows, use `mesh-generate` and `cfd-fsi-export` as handoff artifacts.

### Arbitrary geometry support (important)

- Current Cd model supports parametric families: `hemispherical|conical|cruciform|ring_slot|ribbon`.
- Arbitrary 3D geometry Cd is **not directly solved** by the reduced-order Cd command.
- For arbitrary geometry, current workflow is:
	1) generate/export mesh payload,
	2) run external CFD/FSI pipeline,
	3) update calibration data/model if you want native Cd prediction aligned.

## Where to tune Reynolds calibration

- You can now tune Reynolds calibration directly in scenario YAML under `cd_calibration`.
- File example: `scenarios/baseline.yaml`.
- Parameters:
	- `l0_min_reynolds`, `l0_max_reynolds`
	- `l1_min_reynolds`, `l1_max_reynolds`
	- `l2_min_reynolds`, `l2_max_reynolds`

When to change it:

- Change only when you have validated calibration evidence for your Reynolds regime.
- Keep defaults for normal engineering runs.

## Daily use

```bash
cp scenarios/baseline.yaml scenarios/my_mission.yaml
docker compose run --rm sim-core python -m simulator.cli run --scenario scenarios/my_mission.yaml
docker compose run --rm sim-core python -m simulator.cli campaign --scenario scenarios/my_mission.yaml --seeds 16 --output data/my_campaign.json
docker compose run --rm sim-core python -m simulator.cli optimize --scenario scenarios/my_mission.yaml
```

## Essential commands

- Help: `python -m simulator.cli help`
- Learn: `python -m simulator.cli learn`
- Full simulation: `python -m simulator.cli run --scenario <file.yaml>`
- Mission risk campaign: `python -m simulator.cli campaign --scenario <file.yaml> --seeds 16`
- Optimization: `python -m simulator.cli optimize --scenario <file.yaml>`
- Mesh and CFD/FSI handoff: `python -m simulator.cli cfd-fsi-export --scenario <file.yaml> --mesh-output <mesh.obj> --exchange-output <exchange.json>`

## Key physical parameters (scenario YAML)

File location: `scenarios/*.yaml`

- `environment.altitude_m`: deployment altitude
- `environment.temperature_k`: ambient temperature
- `environment.density_model`:
	- `isa`: density varies with altitude only
	- `isa_temperature_adjusted`: density varies with altitude and temperature
- `environment.air_density_kg_m3`:
	- numeric value: force fixed density
	- `null`: use automatic density model (`density_model`)
- `deployment.deploy_velocity_m_s`: velocity at deployment
- `parachute.diameter_m`, `vent_ratio`, `porosity`: drive drag and stability behavior
- `cd_calibration.*`: Reynolds calibration bands used to activate/warn L0/L1/L2 domains

## Optimization: what is optimized exactly

Decision variables:

- `diameter_m`
- `vent_ratio`
- `porosity`
- `line_count`

Feasibility constraints:

- `critical_line_load_n <= line_allowable_load_n`
- `structural_margin_ratio >= 1.1`
- `touchdown_velocity_p95_m_s <= 13.0`

Objective (minimized, weighted):

- lower critical line load,
- lower touchdown velocity,
- lower drift,
- higher structural margin.

Algorithm:

- genetic algorithm with selection, crossover, mutation, elitism,
- feasible-candidate filtering,
- Pareto front extraction for non-dominated tradeoffs.

## Units in outputs

The CLI output now appends units when available (`N`, `m/s`, `kg/m^3`, `%`, etc.) and marks unitless values with `-`.

## Quality and release (Docker)

```bash
make docker-quality
make docker-sonar-scan
make docker-release-candidate-auto
```
