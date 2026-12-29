#include "../src/largest_palindrome.hpp"

#include "check.hpp"

static LargestPalindrome solution;

TEST(examples) {
    expectEqual("7449447", solution.largestPalindromic("444947137"));
    expectEqual("9", solution.largestPalindromic("00009"));
    expectEqual("0", solution.largestPalindromic("0000"));
    expectEqual("1001", solution.largestPalindromic("0011"));
    expectEqual("0", solution.largestPalindromic("0"));
}
