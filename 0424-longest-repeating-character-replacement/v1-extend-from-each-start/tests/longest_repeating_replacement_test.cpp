#include "../src/longest_repeating_replacement.hpp"

#include <string>

#include "check.hpp"

static LongestRepeatingReplacement solution;

static void lengths(const std::string& s, int k, int expected) {
    expectEqual(expected, solution.characterReplacement(s, k));
}

TEST(lengthsTable) {
    lengths("ABAB", 2, 4);
    lengths("AABABBA", 1, 4);
    lengths("A", 0, 1);
    lengths("ABCDE", 1, 2);
}
