#include "../src/longest_fibonacci_subsequence.hpp"

#include "check.hpp"

static LongestFibonacciSubsequence solution;

TEST(examples) {
    expectEqual(5, solution.lenLongestFibSubseq({1, 2, 3, 4, 5, 6, 7, 8}));
    expectEqual(3, solution.lenLongestFibSubseq({1, 3, 7, 11, 12, 14, 18}));
    expectEqual(0, solution.lenLongestFibSubseq({1, 2, 4}));
}
