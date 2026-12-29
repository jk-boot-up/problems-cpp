#include "../src/longest_palindromic_subsequence.hpp"

#include <string>

#include "check.hpp"

static LongestPalindromicSubsequence solution;

static void lengths(const std::string& s, int expected) { expectEqual(expected, solution.longestPalindromeSubseq(s)); }

TEST(lengthsTable) {
    lengths("bbbab", 4);
    lengths("cbbd", 2);
    lengths("a", 1);
    lengths("character", 5);
}
