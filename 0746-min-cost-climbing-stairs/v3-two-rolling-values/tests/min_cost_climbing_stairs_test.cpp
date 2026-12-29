#include "../src/min_cost_climbing_stairs.hpp"

#include "check.hpp"

static MinCostClimbingStairs solution;

TEST(examples) {
    expectEqual(15, solution.minCostClimbingStairs({10, 15, 20}));
    expectEqual(6, solution.minCostClimbingStairs({1, 100, 1, 1, 1, 100, 1, 1, 100, 1}));
}
