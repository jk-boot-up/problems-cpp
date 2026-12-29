#include "../src/break_palindrome.hpp"

#include "check.hpp"

static BreakPalindrome solution;

TEST(examples) {
    expectEqual("aaccba", solution.breakPalindrome("abccba"));
    expectEqual("", solution.breakPalindrome("a"));
    expectEqual("ab", solution.breakPalindrome("aa"));
    expectEqual("abb", solution.breakPalindrome("aba"));
}
