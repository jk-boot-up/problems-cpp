#include "../src/longest_repeated_subarray.hpp"

#include "check.hpp"

static LongestRepeatedSubarray solution;

TEST(examples) {
    expectEqual(3, solution.findLength({1, 2, 3, 2, 1}, {3, 2, 1, 4, 7}));
    expectEqual(5, solution.findLength({0, 0, 0, 0, 0}, {0, 0, 0, 0, 0}));
    expectEqual(0, solution.findLength({1}, {2}));
    expectEqual(2, solution.findLength({0, 1, 1, 1, 1}, {1, 0, 1, 0, 1}));
}
