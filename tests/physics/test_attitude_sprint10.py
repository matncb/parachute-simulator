from simulator.physics import estimate_cd_sprint1, simulate_attitude_dynamics, simulate_trajectory
from simulator.scenario import load_scenario


def test_higher_vent_ratio_reduces_swing_angle() -> None:
    scenario = load_scenario("scenarios/baseline.yaml")

    low_vent = scenario.model_copy(deep=True)
    low_vent.parachute.vent_ratio = 0.04
    cd_low = estimate_cd_sprint1(low_vent, model_preference="auto")
    traj_low = simulate_trajectory(low_vent, cd_low)
    att_low = simulate_attitude_dynamics(low_vent, traj_low)

    high_vent = scenario.model_copy(deep=True)
    high_vent.parachute.vent_ratio = 0.24
    cd_high = estimate_cd_sprint1(high_vent, model_preference="auto")
    traj_high = simulate_trajectory(high_vent, cd_high)
    att_high = simulate_attitude_dynamics(high_vent, traj_high)

    assert att_high.damping_ratio > att_low.damping_ratio
    assert att_high.max_swing_angle_deg < att_low.max_swing_angle_deg
