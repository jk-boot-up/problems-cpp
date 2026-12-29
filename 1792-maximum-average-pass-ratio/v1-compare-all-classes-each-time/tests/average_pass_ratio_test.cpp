#include "../src/average_pass_ratio.hpp"

#include "check.hpp"

static AveragePassRatio solution;

TEST(examples) {
    expectNear(0.78333, solution.maxAverageRatio({{1, 2}, {3, 5}, {2, 2}}, 2), 1e-5);
    expectNear(0.53485, solution.maxAverageRatio({{2, 4}, {3, 9}, {4, 5}, {2, 10}}, 4), 1e-5);
    expectNear(1.0, solution.maxAverageRatio({{3, 3}}, 5), 1e-5);
}
