#include "../src/longest_common_prefix_of_numbers.hpp"

#include "check.hpp"

static LongestCommonPrefixOfNumbers solution;

TEST(examples) {
    expectEqual(3, solution.longestCommonPrefix({1, 10, 100}, {1000}));
    expectEqual(0, solution.longestCommonPrefix({1, 2, 3}, {4, 4, 4}));
    expectEqual(4, solution.longestCommonPrefix({5655359, 13}, {56554, 1}));
}
