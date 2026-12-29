#include "../src/max_consecutive_ones_iii.hpp"

#include "check.hpp"

static MaxConsecutiveOnesIII solution;

TEST(examples) {
    expectEqual(6, solution.longestOnes({1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0}, 2));
    expectEqual(10, solution.longestOnes({0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1}, 3));
    expectEqual(0, solution.longestOnes({0, 0}, 0));
}
