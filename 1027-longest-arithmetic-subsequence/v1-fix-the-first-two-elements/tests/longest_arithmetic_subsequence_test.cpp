#include "../src/longest_arithmetic_subsequence.hpp"

#include "check.hpp"

static LongestArithmeticSubsequence solution;

TEST(examples) {
    expectEqual(4, solution.longestArithSeqLength({3, 6, 9, 12}));
    expectEqual(3, solution.longestArithSeqLength({9, 4, 7, 2, 10}));
    expectEqual(4, solution.longestArithSeqLength({20, 1, 15, 3, 10, 5, 8}));
    expectEqual(3, solution.longestArithSeqLength({5, 5, 5}));
}
