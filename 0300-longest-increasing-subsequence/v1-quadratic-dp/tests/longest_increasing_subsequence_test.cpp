#include "../src/longest_increasing_subsequence.hpp"

#include "check.hpp"

static LongestIncreasingSubsequence solution;

TEST(examples) {
    expectEqual(4, solution.lengthOfLIS({10, 9, 2, 5, 3, 7, 101, 18}));
    expectEqual(4, solution.lengthOfLIS({0, 1, 0, 3, 2, 3}));
    expectEqual(1, solution.lengthOfLIS({7, 7, 7, 7}));
}

TEST(decreasing) { expectEqual(1, solution.lengthOfLIS({5, 4, 3, 2, 1})); }
