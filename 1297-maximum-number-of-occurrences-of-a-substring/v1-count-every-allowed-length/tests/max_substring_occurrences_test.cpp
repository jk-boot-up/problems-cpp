#include "../src/max_substring_occurrences.hpp"

#include "check.hpp"

static MaxSubstringOccurrences solution;

TEST(examples) {
    expectEqual(2, solution.maxFreq("aababcaab", 2, 3, 4));
    expectEqual(2, solution.maxFreq("aaaa", 1, 3, 3));
    expectEqual(3, solution.maxFreq("aabcabcab", 2, 2, 3));
    expectEqual(0, solution.maxFreq("abcde", 2, 3, 3));
}
