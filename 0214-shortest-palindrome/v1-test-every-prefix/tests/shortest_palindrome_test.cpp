#include "../src/shortest_palindrome.hpp"

#include "check.hpp"

static ShortestPalindrome solution;

TEST(examples) {
    expectEqual("aaacecaaa", solution.shortestPalindrome("aacecaaa"));
    expectEqual("dcbabcd", solution.shortestPalindrome("abcd"));
    expectEqual("", solution.shortestPalindrome(""));
    expectEqual("aba", solution.shortestPalindrome("aba"));
    expectEqual("aaa", solution.shortestPalindrome("aaa"));
}
