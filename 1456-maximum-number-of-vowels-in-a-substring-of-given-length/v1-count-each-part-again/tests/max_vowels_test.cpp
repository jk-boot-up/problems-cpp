#include "../src/max_vowels.hpp"

#include <string>

#include "check.hpp"

static MaxVowels solution;

static void counts(const std::string& s, int k, int expected) { expectEqual(expected, solution.maxVowels(s, k)); }

TEST(countsTable) {
    counts("abciiidef", 3, 3);
    counts("aeiou", 2, 2);
    counts("leetcode", 3, 2);
    counts("rhythms", 4, 0);
}
