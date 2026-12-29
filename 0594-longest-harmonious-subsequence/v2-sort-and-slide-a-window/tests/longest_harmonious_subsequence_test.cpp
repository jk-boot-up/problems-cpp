#include "../src/longest_harmonious_subsequence.hpp"

#include "check.hpp"

static LongestHarmoniousSubsequence solution;

TEST(examples) {
    expectEqual(5, solution.findLHS({1, 3, 2, 2, 5, 2, 3, 7}));
    expectEqual(2, solution.findLHS({1, 2, 3, 4}));
    expectEqual(0, solution.findLHS({1, 1, 1, 1}));
}
