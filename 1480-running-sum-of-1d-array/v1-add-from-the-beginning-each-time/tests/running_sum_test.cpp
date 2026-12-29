#include "../src/running_sum.hpp"

#include "check.hpp"

static RunningSum solution;

TEST(examples) {
    expectEqual({1, 3, 6, 10}, solution.runningSum({1, 2, 3, 4}));
    expectEqual({3, 4, 6, 16, 17}, solution.runningSum({3, 1, 2, 10, 1}));
}
