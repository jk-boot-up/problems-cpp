#include "../src/k_palindrome_strings.hpp"

#include "check.hpp"

static KPalindromeStrings solution;

TEST(examples) {
    expectTrue(solution.canConstruct("annabelle", 2));
    expectFalse(solution.canConstruct("leetcode", 3));
    expectTrue(solution.canConstruct("true", 4));
    expectFalse(solution.canConstruct("aa", 3));
}
