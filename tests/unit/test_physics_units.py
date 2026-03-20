from simulator.physics import canopy_projected_area_m2, compute_density_isa


def test_density_decreases_with_altitude() -> None:
    low = compute_density_isa(0.0)
    high = compute_density_isa(3000.0)
    assert high < low


def test_canopy_area_positive_with_vent() -> None:
    area = canopy_projected_area_m2(1.5, 0.2)
    assert area > 0
