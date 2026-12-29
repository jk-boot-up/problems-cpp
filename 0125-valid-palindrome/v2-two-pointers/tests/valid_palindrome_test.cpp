#include "../src/valid_palindrome.hpp"

#include "check.hpp"

static ValidPalindrome solution;

TEST(sentencePalindrome) { expectTrue(solution.isPalindrome("A man, a plan, a canal: Panama")); }

TEST(notPalindrome) { expectFalse(solution.isPalindrome("race a car")); }

TEST(onlySpaces) { expectTrue(solution.isPalindrome(" ")); }

TEST(digitsMatter) { expectFalse(solution.isPalindrome("0P")); }
