#include "../src/palindromic_substrings.hpp"

#include <string>

#include "check.hpp"

static PalindromicSubstrings solution;

static void counts(const std::string& s, int expected) { expectEqual(expected, solution.countSubstrings(s)); }

TEST(countsTable) {
    counts("abc", 3);
    counts("aaa", 6);
    counts("a", 1);
    counts("abba", 6);
}
