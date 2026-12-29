#include "../src/min_swaps_balanced.hpp"

#include <string>

#include "check.hpp"

static MinSwapsBalanced solution;

TEST(examples) {
    expectEqual(1, solution.minSwaps("][]["));
    expectEqual(2, solution.minSwaps("]]][[["));
    expectEqual(0, solution.minSwaps("[]"));
    expectEqual(1, solution.minSwaps(std::string("]]][[[").substr(1, 5 - 1)));
}
