#include "../src/target_sum.hpp"

#include "check.hpp"

static TargetSum solution;

TEST(examples) {
    expectEqual(5, solution.findTargetSumWays({1, 1, 1, 1, 1}, 3));
    expectEqual(1, solution.findTargetSumWays({1}, 1));
}

TEST(zeros) {
    expectEqual(4, solution.findTargetSumWays({0, 0, 1}, 1));
    expectEqual(0, solution.findTargetSumWays({1}, 2));
}
