#include "../src/max_length_two_occurrences.hpp"

#include "check.hpp"

static MaxLengthTwoOccurrences solution;

TEST(examples) {
    expectEqual(4, solution.maximumLengthSubstring("bcbbbcba"));
    expectEqual(2, solution.maximumLengthSubstring("aaaa"));
    expectEqual(6, solution.maximumLengthSubstring("abcabc"));
}
