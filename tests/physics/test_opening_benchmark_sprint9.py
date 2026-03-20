from simulator.physics import opening_load_benchmark_rmse


def test_calibrated_opening_rmse_not_worse() -> None:
    rmse_uncalibrated = opening_load_benchmark_rmse(calibrated=False)
    rmse_calibrated = opening_load_benchmark_rmse(calibrated=True)
    assert rmse_calibrated <= rmse_uncalibrated
