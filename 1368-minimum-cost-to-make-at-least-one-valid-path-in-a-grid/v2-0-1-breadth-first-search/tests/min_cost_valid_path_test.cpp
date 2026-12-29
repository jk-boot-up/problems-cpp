#include "../src/min_cost_valid_path.hpp"

#include "check.hpp"

static MinCostValidPath solution;

TEST(examples) {
    expectEqual(3, solution.minCost({{1, 1, 1, 1}, {2, 2, 2, 2}, {1, 1, 1, 1}, {2, 2, 2, 2}}));
    expectEqual(0, solution.minCost({{1, 1, 3}, {3, 2, 2}, {1, 1, 4}}));
    expectEqual(1, solution.minCost({{1, 2}, {4, 3}}));
    expectEqual(0, solution.minCost({{4}}));
}
