#include "../src/minimum_cost_walk.hpp"

#include "check.hpp"

static MinimumCostWalk solution;

TEST(examples) {
    expectEqual({1, -1}, solution.minimumCost(5, {{0, 1, 7}, {1, 3, 7}, {1, 2, 1}}, {{0, 3}, {3, 4}}));
    expectEqual({0}, solution.minimumCost(3, {{0, 2, 7}, {0, 1, 15}, {1, 2, 6}, {1, 2, 1}}, {{1, 2}}));
    expectEqual({-1}, solution.minimumCost(2, {}, {{0, 1}}));
    expectEqual({6, 4}, solution.minimumCost(4, {{0, 1, 6}, {2, 3, 12}, {3, 2, 5}}, {{0, 1}, {2, 3}}));
}
