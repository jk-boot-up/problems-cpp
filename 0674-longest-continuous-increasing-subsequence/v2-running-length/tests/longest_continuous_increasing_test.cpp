#include "../src/longest_continuous_increasing.hpp"

#include "check.hpp"

static LongestContinuousIncreasing solution;

TEST(examples) {
    expectEqual(3, solution.findLengthOfLCIS({1, 3, 5, 4, 7}));
    expectEqual(1, solution.findLengthOfLCIS({2, 2, 2, 2, 2}));
}
