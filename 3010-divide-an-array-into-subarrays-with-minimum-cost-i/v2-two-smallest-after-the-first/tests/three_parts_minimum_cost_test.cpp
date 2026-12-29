#include "../src/three_parts_minimum_cost.hpp"

#include "check.hpp"

static ThreePartsMinimumCost solution;

TEST(examples) {
    expectEqual(6, solution.minimumCost({1, 2, 3, 12}));
    expectEqual(12, solution.minimumCost({5, 4, 3}));
    expectEqual(12, solution.minimumCost({10, 3, 1, 1}));
}
