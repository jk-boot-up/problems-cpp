#include "../src/min_cost_in_time.hpp"

#include "check.hpp"

static MinCostInTime solution;

TEST(examples) {
    expectEqual(11, solution.minCost(30, {{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}},
                                     {5, 1, 2, 20, 20, 3}));
    expectEqual(48, solution.minCost(29, {{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}},
                                     {5, 1, 2, 20, 20, 3}));
    expectEqual(-1, solution.minCost(25, {{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}},
                                     {5, 1, 2, 20, 20, 3}));
    expectEqual(7, solution.minCost(5, {{0, 1, 9}, {1, 0, 5}}, {3, 4}));
}
