#include "../src/repeated_substring_pattern.hpp"

#include <string>

#include "check.hpp"

static RepeatedSubstringPattern solution;

static void check(const std::string& s, bool expected) { expectEqual(expected, solution.repeatedSubstringPattern(s)); }

TEST(checkTable) {
    check("abab", true);
    check("aba", false);
    check("abcabcabcabc", true);
    check("a", false);
    check("aa", true);
    check("abac", false);
    check("abaababaab", true);
    check("aabaaba", false);
}
