from simulator.native_kernel import run_native_campaign_benchmark, run_native_kernel_benchmark


def test_native_kernel_meets_accuracy_target() -> None:
    report = run_native_kernel_benchmark(samples=8)
    assert report.max_relative_error_pct <= report.accuracy_target_relative_error_pct
    assert report.rmse_n >= 0


def test_native_campaign_kernel_meets_accuracy_and_speedup_targets() -> None:
    report = run_native_campaign_benchmark(samples=20000)
    assert report.kernel_name == "campaign_propagation_kernel"
    assert report.meets_accuracy_target
    assert report.meets_speedup_target
