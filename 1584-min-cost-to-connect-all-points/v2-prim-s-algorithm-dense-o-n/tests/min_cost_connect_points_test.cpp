#include "../src/min_cost_connect_points.hpp"

#include "check.hpp"

static MinCostConnectPoints solution;

TEST(examples) {
    expectEqual(20, solution.minCostConnectPoints({{0, 0}, {2, 2}, {3, 10}, {5, 2}, {7, 0}}));
    expectEqual(18, solution.minCostConnectPoints({{3, 12}, {-2, 5}, {-4, 1}}));
    expectEqual(0, solution.minCostConnectPoints({{0, 0}}));
}
