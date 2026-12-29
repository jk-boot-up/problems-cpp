#include "../src/longest_monotonic_subarray.hpp"

#include "check.hpp"

static LongestMonotonicSubarray solution;

TEST(examples) {
    expectEqual(2, solution.longestMonotonicSubarray({1, 4, 3, 3, 2}));
    expectEqual(1, solution.longestMonotonicSubarray({3, 3, 3, 3}));
    expectEqual(3, solution.longestMonotonicSubarray({3, 2, 1}));
    expectEqual(4, solution.longestMonotonicSubarray({5, 1, 2, 3, 9, 4}));
}
