#include "../src/longest_subarray_within_limit.hpp"

#include "check.hpp"

static LongestSubarrayWithinLimit solution;

TEST(examples) {
    expectEqual(2, solution.longestSubarray({8, 2, 4, 7}, 4));
    expectEqual(4, solution.longestSubarray({10, 1, 2, 4, 7, 2}, 5));
    expectEqual(3, solution.longestSubarray({4, 2, 2, 2, 4, 4, 2, 2}, 0));
    expectEqual(1, solution.longestSubarray({5}, 0));
}
