#include "../src/longest_subarray_after_deleting.hpp"

#include "check.hpp"

static LongestSubarrayAfterDeleting solution;

TEST(examples) {
    expectEqual(3, solution.longestSubarray({1, 1, 0, 1}));
    expectEqual(5, solution.longestSubarray({0, 1, 1, 1, 0, 1, 1, 0, 1}));
    expectEqual(2, solution.longestSubarray({1, 1, 1}));
}
