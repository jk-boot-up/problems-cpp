#include "../src/palindromic_subsequences.hpp"

#include "check.hpp"

static PalindromicSubsequences solution;

TEST(examples) {
    expectEqual(3, solution.countPalindromicSubsequence("aabca"));
    expectEqual(0, solution.countPalindromicSubsequence("adc"));
    expectEqual(4, solution.countPalindromicSubsequence("bbcbaba"));
    expectEqual(1, solution.countPalindromicSubsequence("aaaa"));
}
