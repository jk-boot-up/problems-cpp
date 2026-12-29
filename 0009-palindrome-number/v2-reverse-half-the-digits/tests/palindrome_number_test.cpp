#include "../src/palindrome_number.hpp"

#include "check.hpp"

static PalindromeNumber solution;

static void checks(int x, bool expected) { expectEqual(expected, solution.isPalindrome(x)); }

TEST(checksTable) {
    checks(121, true);
    checks(-121, false);
    checks(10, false);
    checks(0, true);
    checks(1221, true);
    checks(12321, true);
    checks(2147483647, false);
}
