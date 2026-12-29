#include "../src/swaps_for_increasing.hpp"

#include "check.hpp"

static SwapsForIncreasing solution;

TEST(examples) {
    expectEqual(1, solution.minSwap({1, 3, 5, 4}, {1, 2, 3, 7}));
    expectEqual(1, solution.minSwap({0, 3, 5, 8, 9}, {2, 1, 4, 6, 9}));
    expectEqual(0, solution.minSwap({1, 2}, {1, 2}));
}
