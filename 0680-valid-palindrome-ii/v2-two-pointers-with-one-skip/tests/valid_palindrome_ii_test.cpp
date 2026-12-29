#include "../src/valid_palindrome_ii.hpp"

#include <string>

#include "check.hpp"

static ValidPalindromeII solution;

static void checks(const std::string& s, bool expected) { expectEqual(expected, solution.validPalindrome(s)); }

TEST(checksTable) {
    checks("aba", true);
    checks("abca", true);
    checks("abc", false);
    checks("deeee", true);
    checks("cbbcc", true);
}
