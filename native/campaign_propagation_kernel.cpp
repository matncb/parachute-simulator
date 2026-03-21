#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>

namespace {
std::uint64_t lcg_next(std::uint64_t state) {
    constexpr std::uint64_t a = 6364136223846793005ULL;
    constexpr std::uint64_t c = 1442695040888963407ULL;
    return a * state + c;
}

double lcg_unit(std::uint64_t state) {
    constexpr double scale = 1.0 / 18446744073709551616.0;
    return static_cast<double>(state) * scale;
}
}  // namespace

int main(int argc, char** argv) {
    if (argc != 7) {
        std::cerr << "expected 6 numeric args" << std::endl;
        return 2;
    }

    std::uint64_t seed = static_cast<std::uint64_t>(std::strtoull(argv[1], nullptr, 10));
    const int samples = std::atoi(argv[2]);
    const double base_wind = std::atof(argv[3]);
    const double base_gust = std::atof(argv[4]);
    const double base_velocity = std::atof(argv[5]);
    const double descent_time = std::atof(argv[6]);

    if (samples <= 0) {
        std::cout << "0 0 0" << std::endl;
        return 0;
    }

    double peak_drift = 0.0;
    double peak_touchdown = 0.0;
    double accum_velocity = 0.0;

    for (int i = 0; i < samples; ++i) {
        seed = lcg_next(seed);
        const double r1 = lcg_unit(seed);
        seed = lcg_next(seed);
        const double r2 = lcg_unit(seed);
        seed = lcg_next(seed);
        const double r3 = lcg_unit(seed);

        const double wind_factor = 0.88 + 0.27 * r1;
        const double gust_factor = 0.82 + 0.40 * r2;
        const double velocity_factor = 0.91 + 0.20 * r3;

        const double sample_wind = std::fmax(0.0, base_wind * wind_factor + 0.35 * base_gust * gust_factor);
        const double sample_velocity = std::fmax(0.05, base_velocity * velocity_factor);
        const double sample_drift = sample_wind * descent_time;
        const double touchdown = 0.82 * sample_velocity;

        if (sample_drift > peak_drift) {
            peak_drift = sample_drift;
        }
        if (touchdown > peak_touchdown) {
            peak_touchdown = touchdown;
        }

        accum_velocity += sample_velocity;
    }

    const double mean_velocity = accum_velocity / static_cast<double>(samples);
    std::cout << peak_drift << " " << peak_touchdown << " " << mean_velocity << std::endl;
    return 0;
}
