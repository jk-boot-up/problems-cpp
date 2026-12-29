#include "../src/longest_maximum_and.hpp"

#include "check.hpp"

static LongestMaximumAnd solution;

TEST(examples) {
    expectEqual(2, solution.longestSubarray({1, 2, 3, 3, 2, 2}));
    expectEqual(1, solution.longestSubarray({1, 2, 3, 4}));
    expectEqual(3, solution.longestSubarray({5, 5, 1, 5, 5, 5}));
    expectEqual(1, solution.longestSubarray({2, 2, 2, 3}));
}
