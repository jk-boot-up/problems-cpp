#include "../src/longest_palindrome.hpp"

#include <string>

#include "check.hpp"

static LongestPalindrome solution;

static void length(const std::string& s, int expected) { expectEqual(expected, solution.longestPalindrome(s)); }

TEST(lengthTable) {
    length("abccccdd", 7);
    length("a", 1);
    length("Aa", 1);
    length("bb", 2);
    length("ccc", 3);
    length("abc", 1);
    length("aabbccdd", 8);
}
