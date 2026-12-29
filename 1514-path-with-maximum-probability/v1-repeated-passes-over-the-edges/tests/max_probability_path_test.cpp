#include "../src/max_probability_path.hpp"

#include <vector>

#include "check.hpp"

static MaxProbabilityPath solution;

TEST(examples) {
    std::vector<std::vector<int>> e = {{0, 1}, {1, 2}, {0, 2}};
    expectNear(0.25, solution.maxProbability(3, e, {0.5, 0.5, 0.2}, 0, 2), 1e-9);
    expectNear(0.3, solution.maxProbability(3, e, {0.5, 0.5, 0.3}, 0, 2), 1e-9);
    expectNear(0.0, solution.maxProbability(3, {{0, 1}}, {0.5}, 0, 2), 1e-9);
    expectNear(0.72, solution.maxProbability(4, {{0, 1}, {1, 3}, {0, 2}, {2, 3}}, {0.9, 0.8, 0.95, 0.7}, 0, 3), 1e-9);
}
