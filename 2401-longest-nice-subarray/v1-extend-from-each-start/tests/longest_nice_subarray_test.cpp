#include "../src/longest_nice_subarray.hpp"

#include "check.hpp"

static LongestNiceSubarray solution;

TEST(examples) {
    expectEqual(3, solution.longestNiceSubarray({1, 3, 8, 48, 10}));
    expectEqual(1, solution.longestNiceSubarray({3, 1, 5, 11, 13}));
    expectEqual(4, solution.longestNiceSubarray({8, 1, 2, 4, 7}));
}
