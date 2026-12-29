#include "../src/vowel_strings_in_ranges.hpp"

#include "check.hpp"

static VowelStringsInRanges solution;

TEST(examples) {
    expectEqual({2, 3, 0}, solution.vowelStrings({"aba", "bcb", "ece", "aa", "e"}, {{0, 2}, {1, 4}, {1, 1}}));
    expectEqual({3, 2, 1}, solution.vowelStrings({"a", "e", "i"}, {{0, 2}, {0, 1}, {2, 2}}));
}
