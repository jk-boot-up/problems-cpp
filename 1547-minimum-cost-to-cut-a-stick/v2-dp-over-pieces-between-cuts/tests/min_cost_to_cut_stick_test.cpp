#include "../src/min_cost_to_cut_stick.hpp"

#include "check.hpp"

static MinCostToCutStick solution;

TEST(examples) {
    expectEqual(16, solution.minCost(7, {1, 3, 4, 5}));
    expectEqual(22, solution.minCost(9, {5, 6, 1, 4, 2}));
    expectEqual(2, solution.minCost(2, {1}));
}
