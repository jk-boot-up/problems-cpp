#include "../src/count_palindromic_subsequences.hpp"

#include "check.hpp"

static CountPalindromicSubsequences solution;

TEST(examples) {
    expectEqual(2, solution.countPalindromes("103301"));
    expectEqual(21, solution.countPalindromes("0000000"));
    expectEqual(2, solution.countPalindromes("9999900000"));
    expectEqual(0, solution.countPalindromes("1234"));
    expectEqual(1, solution.countPalindromes("12321"));
}
