#include "../src/maximum_average_subarray.hpp"

#include "check.hpp"

static MaximumAverageSubarray solution;

TEST(examples) {
    expectNear(12.75, solution.findMaxAverage({1, 12, -5, -6, 50, 3}, 4), 1e-9);
    expectNear(5.0, solution.findMaxAverage({5}, 1), 1e-9);
}
