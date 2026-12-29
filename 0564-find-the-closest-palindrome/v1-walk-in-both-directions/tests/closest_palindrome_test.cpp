#include "../src/closest_palindrome.hpp"

#include "check.hpp"

static ClosestPalindrome solution;

TEST(examples) {
    expectEqual("121", solution.nearestPalindromic("123"));
    expectEqual("0", solution.nearestPalindromic("1"));
    expectEqual("9", solution.nearestPalindromic("10"));
    expectEqual("9", solution.nearestPalindromic("11"));
    expectEqual("101", solution.nearestPalindromic("99"));
    expectEqual("999", solution.nearestPalindromic("1000"));
    expectEqual("1001", solution.nearestPalindromic("999"));
    expectEqual("88", solution.nearestPalindromic("89"));
    expectEqual("12344321", solution.nearestPalindromic("12345678"));
}
