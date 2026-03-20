from simulator.native_kernel import run_native_kernel_benchmark


def test_native_kernel_meets_accuracy_target() -> None:
    report = run_native_kernel_benchmark(samples=8)
    assert report.max_relative_error_pct <= report.accuracy_target_relative_error_pct
    assert report.rmse_n >= 0
