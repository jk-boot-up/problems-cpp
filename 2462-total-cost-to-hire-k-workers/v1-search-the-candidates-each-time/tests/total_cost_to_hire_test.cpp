#include "../src/total_cost_to_hire.hpp"

#include "check.hpp"

static TotalCostToHire solution;

TEST(examples) {
    expectEqual(11, solution.totalCost({17, 12, 10, 2, 7, 2, 11, 20, 8}, 3, 4));
    expectEqual(4, solution.totalCost({1, 2, 4, 1}, 3, 3));
}
