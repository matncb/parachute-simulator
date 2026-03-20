#include <algorithm>
#include <cmath>
#include <cstdlib>
#include <iostream>

int main(int argc, char** argv) {
    if (argc != 11) {
        std::cerr << "expected 10 numeric args" << std::endl;
        return 2;
    }

    const double density = std::atof(argv[1]);
    const double velocity = std::atof(argv[2]);
    const double area = std::atof(argv[3]);
    const double cd = std::atof(argv[4]);
    const double reefing_ratio = std::atof(argv[5]);
    const double porosity = std::atof(argv[6]);
    const double line_stiffness = std::atof(argv[7]);
    const double line_damping = std::atof(argv[8]);
    const double inflation_scale = std::atof(argv[9]);
    const double line_extension_m = std::atof(argv[10]);

    const double snatch_load = (
        line_stiffness * line_extension_m + line_damping * velocity
    ) * (1.0 + 0.3 * reefing_ratio);

    const double dynamic_pressure = 0.5 * density * velocity * velocity;
    const double inflation_base = 1.65 + 0.35 * (1.0 - reefing_ratio);
    const double inflation_factor = inflation_base * inflation_scale;
    const double inflation_peak = dynamic_pressure * area * cd * inflation_factor * (1.0 + 0.25 * porosity);

    const double peak_total = std::max(snatch_load, inflation_peak);
    std::cout << peak_total << std::endl;
    return 0;
}
