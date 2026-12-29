#include "../src/min_cost_to_equalize.hpp"

#include "check.hpp"

static MinCostToEqualize solution;

TEST(examples) {
    expectEqual(8LL, solution.minCost({1, 3, 5, 2}, {2, 3, 1, 14}));
    expectEqual(0LL, solution.minCost({2, 2, 2, 2, 2}, {4, 2, 8, 1, 3}));
    expectEqual(999999000000LL, solution.minCost({1, 1000000}, {1000000, 1000000}));
}
