from simulator.models import SimulationScenario
from simulator.physics import canopy_projected_area_m2, compute_density_isa, resolve_air_density


def test_density_decreases_with_altitude() -> None:
    low = compute_density_isa(0.0)
    high = compute_density_isa(3000.0)
    assert high < low


def test_canopy_area_positive_with_vent() -> None:
    area = canopy_projected_area_m2(1.5, 0.2)
    assert area > 0


def _base_scenario_for_density() -> SimulationScenario:
    return SimulationScenario.model_validate(
        {
            "rocket": {"dry_mass_kg": 10.0, "wet_mass_kg": 12.0, "reference_area_m2": 0.03},
            "parachute": {
                "canopy_type": "hemispherical",
                "diameter_m": 1.6,
                "vent_ratio": 0.1,
                "porosity": 0.08,
                "line_count": 12,
            },
            "environment": {
                "altitude_m": 1200.0,
                "density_model": "isa",
                "air_density_kg_m3": None,
                "wind_speed_m_s": 2.0,
                "wind_gust_std_m_s": 0.5,
                "monte_carlo_samples": 16,
                "temperature_k": 288.15,
            },
            "deployment": {"deploy_velocity_m_s": 25.0},
        }
    )


def test_density_temperature_adjusted_changes_density() -> None:
    scenario = _base_scenario_for_density()

    scenario.environment.density_model = "isa_temperature_adjusted"
    scenario.environment.temperature_k = 305.0
    hot_density = resolve_air_density(scenario)

    scenario.environment.temperature_k = 270.0
    cold_density = resolve_air_density(scenario)

    assert hot_density < cold_density


def test_manual_density_override_has_priority() -> None:
    scenario = _base_scenario_for_density()
    scenario.environment.density_model = "isa_temperature_adjusted"
    scenario.environment.air_density_kg_m3 = 0.91
    scenario.environment.temperature_k = 330.0

    assert resolve_air_density(scenario) == 0.91
