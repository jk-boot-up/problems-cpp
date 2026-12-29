#include "../src/longest_palindromic_substring.hpp"

#include <set>
#include <string>

#include "check.hpp"

static LongestPalindromicSubstring solution;

TEST(odd) { expectTrue(std::set<std::string>{"bab", "aba"}.contains(solution.longestPalindrome("babad"))); }

TEST(even) { expectEqual("bb", solution.longestPalindrome("cbbd")); }

TEST(whole) {
    expectEqual("racecar", solution.longestPalindrome("racecar"));
    expectEqual("a", solution.longestPalindrome("a"));
}
