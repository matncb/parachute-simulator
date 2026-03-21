from __future__ import annotations

import random
from dataclasses import dataclass

from simulator.models import (
    CandidateReport,
    OptimizationReport,
    ParetoCandidateReport,
    SimulationScenario,
)
from simulator.physics import estimate_cd_sprint1, simulate_opening_load, simulate_trajectory


@dataclass
class _Genome:
    diameter_m: float
    vent_ratio: float
    porosity: float
    line_count: int


@dataclass
class _EvaluatedGenome:
    genome: _Genome
    fitness: float
    feasible: bool
    candidate_report: CandidateReport | None
    pareto_report: ParetoCandidateReport | None


def _random_genome(rng: random.Random) -> _Genome:
    return _Genome(
        diameter_m=rng.uniform(0.8, 3.0),
        vent_ratio=rng.uniform(0.0, 0.35),
        porosity=rng.uniform(0.0, 0.25),
        line_count=rng.randint(6, 32),
    )


def _baseline_genome(scenario: SimulationScenario) -> _Genome:
    return _Genome(
        diameter_m=scenario.parachute.diameter_m,
        vent_ratio=scenario.parachute.vent_ratio,
        porosity=scenario.parachute.porosity,
        line_count=scenario.parachute.line_count,
    )


def _clamp_genome(genome: _Genome) -> _Genome:
    return _Genome(
        diameter_m=min(3.0, max(0.8, genome.diameter_m)),
        vent_ratio=min(0.35, max(0.0, genome.vent_ratio)),
        porosity=min(0.25, max(0.0, genome.porosity)),
        line_count=min(32, max(6, int(round(genome.line_count)))),
    )


def _objective(
    critical_line_load_n: float,
    touchdown_velocity_p95_m_s: float,
    drift_distance_p90_m: float,
    structural_margin_ratio: float,
) -> float:
    return (
        0.40 * critical_line_load_n
        + 280.0 * touchdown_velocity_p95_m_s
        + 1.2 * drift_distance_p90_m
        + 120.0 / max(1e-6, structural_margin_ratio)
    )


def _evaluate_genome(scenario: SimulationScenario, genome: _Genome) -> _EvaluatedGenome:
    trial = scenario.model_copy(deep=True)
    trial.parachute.diameter_m = genome.diameter_m
    trial.parachute.vent_ratio = genome.vent_ratio
    trial.parachute.porosity = genome.porosity
    trial.parachute.line_count = genome.line_count

    cd = estimate_cd_sprint1(trial, model_preference="auto")
    loads = simulate_opening_load(trial, cd)
    traj = simulate_trajectory(trial, cd)

    feasible = (
        loads.critical_line_load_n <= scenario.line_material.line_allowable_load_n
        and loads.structural_margin_ratio >= 1.1
        and traj.touchdown_velocity_p95_m_s <= 13.0
    )

    weighted_score = _objective(
        loads.critical_line_load_n,
        traj.touchdown_velocity_p95_m_s,
        traj.drift_distance_p90_m,
        loads.structural_margin_ratio,
    )

    penalty = 0.0
    if not feasible:
        over_line = max(
            0.0,
            loads.critical_line_load_n - scenario.line_material.line_allowable_load_n,
        )
        low_margin = max(0.0, 1.1 - loads.structural_margin_ratio)
        high_touchdown = max(0.0, traj.touchdown_velocity_p95_m_s - 13.0)
        penalty = 20_000.0 + 15.0 * over_line + 12_000.0 * low_margin + 8_000.0 * high_touchdown

    candidate_report = None
    pareto_report = None
    if feasible:
        candidate_report = CandidateReport(
            diameter_m=trial.parachute.diameter_m,
            vent_ratio=trial.parachute.vent_ratio,
            porosity=trial.parachute.porosity,
            line_count=trial.parachute.line_count,
            objective_score=weighted_score,
        )
        pareto_report = ParetoCandidateReport(
            diameter_m=trial.parachute.diameter_m,
            vent_ratio=trial.parachute.vent_ratio,
            porosity=trial.parachute.porosity,
            line_count=trial.parachute.line_count,
            critical_line_load_n=loads.critical_line_load_n,
            touchdown_velocity_p95_m_s=traj.touchdown_velocity_p95_m_s,
            drift_distance_p90_m=traj.drift_distance_p90_m,
            structural_margin_ratio=loads.structural_margin_ratio,
            weighted_score=weighted_score,
        )

    return _EvaluatedGenome(
        genome=genome,
        fitness=weighted_score + penalty,
        feasible=feasible,
        candidate_report=candidate_report,
        pareto_report=pareto_report,
    )


def _tournament_select(
    ranked_population: list[_EvaluatedGenome],
    rng: random.Random,
    tournament_size: int = 3,
) -> _Genome:
    pool_size = min(len(ranked_population), max(2, tournament_size))
    competitors = rng.sample(ranked_population, k=pool_size)
    winner = min(competitors, key=lambda item: item.fitness)
    return winner.genome


def _crossover(parent_a: _Genome, parent_b: _Genome, rng: random.Random) -> tuple[_Genome, _Genome]:
    alpha = rng.uniform(0.25, 0.75)
    child_a = _Genome(
        diameter_m=alpha * parent_a.diameter_m + (1.0 - alpha) * parent_b.diameter_m,
        vent_ratio=alpha * parent_a.vent_ratio + (1.0 - alpha) * parent_b.vent_ratio,
        porosity=alpha * parent_a.porosity + (1.0 - alpha) * parent_b.porosity,
        line_count=parent_a.line_count if rng.random() < 0.5 else parent_b.line_count,
    )
    child_b = _Genome(
        diameter_m=alpha * parent_b.diameter_m + (1.0 - alpha) * parent_a.diameter_m,
        vent_ratio=alpha * parent_b.vent_ratio + (1.0 - alpha) * parent_a.vent_ratio,
        porosity=alpha * parent_b.porosity + (1.0 - alpha) * parent_a.porosity,
        line_count=parent_b.line_count if rng.random() < 0.5 else parent_a.line_count,
    )
    return _clamp_genome(child_a), _clamp_genome(child_b)


def _mutate(genome: _Genome, rng: random.Random, mutation_rate: float = 0.25) -> _Genome:
    mutated = _Genome(
        diameter_m=genome.diameter_m,
        vent_ratio=genome.vent_ratio,
        porosity=genome.porosity,
        line_count=genome.line_count,
    )
    if rng.random() < mutation_rate:
        mutated.diameter_m += rng.uniform(-0.15, 0.15)
    if rng.random() < mutation_rate:
        mutated.vent_ratio += rng.uniform(-0.03, 0.03)
    if rng.random() < mutation_rate:
        mutated.porosity += rng.uniform(-0.03, 0.03)
    if rng.random() < mutation_rate:
        mutated.line_count += rng.randint(-2, 2)
    return _clamp_genome(mutated)


def _dominates(a: ParetoCandidateReport, b: ParetoCandidateReport) -> bool:
    no_worse = (
        a.critical_line_load_n <= b.critical_line_load_n
        and a.touchdown_velocity_p95_m_s <= b.touchdown_velocity_p95_m_s
        and a.drift_distance_p90_m <= b.drift_distance_p90_m
    )
    strictly_better = (
        a.critical_line_load_n < b.critical_line_load_n
        or a.touchdown_velocity_p95_m_s < b.touchdown_velocity_p95_m_s
        or a.drift_distance_p90_m < b.drift_distance_p90_m
    )
    return no_worse and strictly_better


def _extract_pareto_front(
    candidates: list[ParetoCandidateReport],
) -> list[ParetoCandidateReport]:
    front: list[ParetoCandidateReport] = []
    for candidate in candidates:
        dominated = False
        for other in candidates:
            if other is candidate:
                continue
            if _dominates(other, candidate):
                dominated = True
                break
        if not dominated:
            front.append(candidate)

    front.sort(
        key=lambda item: (
            item.touchdown_velocity_p95_m_s,
            item.critical_line_load_n,
            item.drift_distance_p90_m,
        )
    )

    unique_front: list[ParetoCandidateReport] = []
    seen: set[tuple[float, float, float, float, int]] = set()
    for item in front:
        key = (
            round(item.diameter_m, 6),
            round(item.vent_ratio, 6),
            round(item.porosity, 6),
            round(item.weighted_score, 6),
            item.line_count,
        )
        if key in seen:
            continue
        seen.add(key)
        unique_front.append(item)

    return unique_front[:12]


def _initialize_population(
    scenario: SimulationScenario,
    rng: random.Random,
    population_size: int,
) -> list[_Genome]:
    population: list[_Genome] = [_baseline_genome(scenario)]
    population.extend(_random_genome(rng) for _ in range(population_size - 1))
    return population


def _append_feasible_reports(
    evaluated: list[_EvaluatedGenome],
    candidates: list[CandidateReport],
    pareto_pool: list[ParetoCandidateReport],
) -> None:
    for item in evaluated:
        if item.candidate_report is not None:
            candidates.append(item.candidate_report)
        if item.pareto_report is not None:
            pareto_pool.append(item.pareto_report)


def _breed_next_population(
    evaluated: list[_EvaluatedGenome],
    rng: random.Random,
    population_size: int,
) -> list[_Genome]:
    elite_count = max(2, population_size // 6)
    next_population = [entry.genome for entry in evaluated[:elite_count]]

    while len(next_population) < population_size:
        parent_a = _tournament_select(evaluated, rng)
        parent_b = _tournament_select(evaluated, rng)
        child_a, child_b = _crossover(parent_a, parent_b, rng)
        next_population.append(_mutate(child_a, rng))
        if len(next_population) < population_size:
            next_population.append(_mutate(child_b, rng))

    return next_population


def _fallback_collect_feasible(
    scenario: SimulationScenario,
    rng: random.Random,
    candidates: list[CandidateReport],
    pareto_pool: list[ParetoCandidateReport],
    fallback_trials: int,
) -> None:
    for _ in range(fallback_trials):
        evaluated_item = _evaluate_genome(scenario, _random_genome(rng))
        if evaluated_item.candidate_report is not None:
            candidates.append(evaluated_item.candidate_report)
        if evaluated_item.pareto_report is not None:
            pareto_pool.append(evaluated_item.pareto_report)
        if candidates:
            return


def run_optimization(scenario: SimulationScenario) -> OptimizationReport:
    rng = random.Random(scenario.optimization.seed)
    population_size = max(8, scenario.optimization.population_size)
    generations = max(1, scenario.optimization.generations)

    population = _initialize_population(scenario, rng, population_size)

    candidates: list[CandidateReport] = []
    pareto_pool: list[ParetoCandidateReport] = []

    for _ in range(generations):
        evaluated = [_evaluate_genome(scenario, genome) for genome in population]
        evaluated.sort(key=lambda item: item.fitness)

        _append_feasible_reports(evaluated, candidates, pareto_pool)
        population = _breed_next_population(evaluated, rng, population_size)

    if not candidates:
        fallback_trials = max(64, population_size * generations)
        _fallback_collect_feasible(scenario, rng, candidates, pareto_pool, fallback_trials)

    candidates.sort(key=lambda item: item.objective_score)
    pareto_front = _extract_pareto_front(pareto_pool)
    return OptimizationReport(
        seed=scenario.optimization.seed,
        feasible_candidates=candidates[:10],
        pareto_front=pareto_front,
    )
