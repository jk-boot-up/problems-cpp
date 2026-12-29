#include "../src/longest_different_path.hpp"

#include "check.hpp"

static LongestDifferentPath solution;

TEST(examples) {
    expectEqual(3, solution.longestPath({-1, 0, 0, 1, 1, 2}, "abacbe"));
    expectEqual(3, solution.longestPath({-1, 0, 0, 0}, "aabc"));
    expectEqual(1, solution.longestPath({-1}, "z"));
    expectEqual(1, solution.longestPath({-1, 0, 1}, "aaa"));
    expectEqual(5, solution.longestPath({-1, 0, 1, 0, 3}, "abcde"));
}
